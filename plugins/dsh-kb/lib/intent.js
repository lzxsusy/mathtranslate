// lib/intent.js
// 查询意图切分：确定性、零依赖、不调用模型。
//
// 输入一句自然语言（中/英混合），输出：
//   { concepts, properties, question_type, work, markers, unknown, cleaned }
// concepts/properties 里每项是「术语条目」：
//   { zh, en: string[], aliases: string[], forms: string[], kind, basic }
// 其中 forms 是该术语的全部可匹配字面形（中文 + 英文 + 别名），
// 单元扫描时直接用这些字面形做正则/包含判断。
//
// 设计约束（见 01_DESIGN.md §3.2）：
// - 剥套话、去中英停用词（of/the/and/with 必须去掉，旧版就栽在这）；
// - 不写倒排索引，术语表只在查询侧做一次最长匹配；
// - 同义词（完全忠实 → 全忠实）必须能反查，哪怕语料里从未出现「完全忠实」。

// ---------------------------------------------------------------------------
// 内置术语表（兜底）。A 的 terms.json 到位后按 zh 合并（en/aliases 取并集）。
// kind: 'concept' | 'property' | 'both'
// basic: 太泛的词，不参与「缺预备」推导（否则每条结果都会挂一堆定义）。
// ---------------------------------------------------------------------------
export const BUILTIN_TERMS = [
  // 核心术语（任务书点名的 8 条必须在）
  { zh: '全忠实', en: ['fully faithful', 'fully-faithful', 'fully faithful functor'], aliases: ['完全忠实'], kind: 'both' },
  { zh: '凝聚层', en: ['coherent sheaf', 'coherent sheaves'], aliases: [], kind: 'concept' },
  { zh: '导出范畴', en: ['derived category', 'derived categories'], aliases: [], kind: 'concept' },
  { zh: '正合函子', en: ['exact functor', 'exact functors'], aliases: [], kind: 'concept' },
  { zh: '正合', en: ['exact', 'exactness'], aliases: [], kind: 'property' },
  { zh: '积分变换', en: ['integral transform', 'fourier-mukai transform', 'fourier-mukai', 'fourier mukai transform', 'fourier mukai', 'fm transform'], aliases: ['傅里叶-向井变换', '傅里叶–向井变换', 'Fourier–Mukai 变换', 'Fourier-Mukai 变换'], kind: 'concept' },
  { zh: '伴随', en: ['adjoint', 'adjunction', 'adjoint functor', 'left adjoint', 'right adjoint'], aliases: [], kind: 'both' },
  { zh: '等价', en: ['equivalence', 'equivalent'], aliases: [], kind: 'property' },
  { zh: '核', en: ['kernel object', 'kernel'], aliases: ['核对象'], kind: 'both' },

  // 范畴 / 层论
  { zh: '函子', en: ['functor', 'functors'], aliases: [], kind: 'concept', basic: true },
  { zh: '范畴', en: ['category', 'categories'], aliases: [], kind: 'concept', basic: true },
  { zh: '层', en: ['sheaf', 'sheaves'], aliases: [], kind: 'concept', basic: true },
  { zh: '态射', en: ['morphism', 'morphisms'], aliases: [], kind: 'concept', basic: true },
  { zh: '对象', en: ['object', 'objects'], aliases: [], kind: 'concept', basic: true },
  { zh: '三角范畴', en: ['triangulated category'], aliases: [], kind: 'concept' },
  { zh: '三角等价', en: ['triangulated equivalence'], aliases: [], kind: 'concept' },
  { zh: '阿贝尔范畴', en: ['abelian category'], aliases: [], kind: 'concept' },
  { zh: '阿贝尔簇', en: ['abelian variety'], aliases: [], kind: 'concept' },
  { zh: '模范畴', en: ['module category'], aliases: [], kind: 'concept' },
  { zh: '可容许子范畴', en: ['admissible subcategory'], aliases: ['可容许'], kind: 'concept' },
  { zh: '子范畴', en: ['subcategory'], aliases: [], kind: 'concept' },
  { zh: '加性范畴', en: ['additive category'], aliases: [], kind: 'concept' },
  { zh: '三角函子', en: ['triangulated functor'], aliases: [], kind: 'concept' },
  { zh: '自然变换', en: ['natural transformation'], aliases: [], kind: 'concept' },
  { zh: '范畴等价', en: ['categorical equivalence'], aliases: [], kind: 'concept' },
  { zh: '自等价', en: ['autoequivalence', 'auto-equivalence'], aliases: [], kind: 'concept' },
  { zh: '拟逆', en: ['quasi-inverse', 'quasi inverse'], aliases: [], kind: 'concept' },
  { zh: 'Serre 函子', en: ['serre functor'], aliases: ['Serre函子'], kind: 'concept' },

  // 概形 / 簇
  { zh: '概形', en: ['scheme', 'schemes'], aliases: [], kind: 'concept' },
  { zh: '射影簇', en: ['projective variety', 'projective varieties'], aliases: [], kind: 'concept' },
  { zh: '光滑射影簇', en: ['smooth projective variety'], aliases: [], kind: 'concept' },
  { zh: '簇', en: ['variety', 'varieties'], aliases: [], kind: 'concept', basic: true },
  { zh: 'K3 曲面', en: ['k3 surface', 'k3 surfaces'], aliases: ['K3曲面'], kind: 'concept' },
  { zh: '椭圆曲线', en: ['elliptic curve'], aliases: [], kind: 'concept' },
  { zh: '有理曲线', en: ['rational curve'], aliases: [], kind: 'concept' },
  { zh: '模空间', en: ['moduli space'], aliases: [], kind: 'concept' },
  { zh: '线丛', en: ['line bundle', 'line bundles'], aliases: [], kind: 'concept' },
  { zh: '可逆层', en: ['invertible sheaf'], aliases: [], kind: 'concept' },
  { zh: '丰富线丛', en: ['very ample', 'ample line bundle'], aliases: [], kind: 'concept' },

  // 同调代数
  { zh: '谱序列', en: ['spectral sequence', 'spectral sequences'], aliases: [], kind: 'concept' },
  { zh: '上同调', en: ['cohomology'], aliases: [], kind: 'concept' },
  { zh: '同调', en: ['homology'], aliases: [], kind: 'concept' },
  { zh: '复形', en: ['complex', 'complexes'], aliases: [], kind: 'concept' },
  { zh: '消解', en: ['resolution'], aliases: [], kind: 'concept' },
  { zh: '张量积', en: ['tensor product'], aliases: [], kind: 'concept' },
  { zh: '拉回', en: ['pullback', 'pull-back'], aliases: [], kind: 'concept' },
  { zh: '前推', en: ['pushforward', 'push-forward'], aliases: [], kind: 'concept' },
  { zh: '卷积', en: ['convolution'], aliases: [], kind: 'concept' },
  { zh: '同构', en: ['isomorphism', 'isomorphic'], aliases: [], kind: 'property' },
  { zh: '同态', en: ['homomorphism'], aliases: [], kind: 'concept' },
  { zh: '嵌入', en: ['embedding', 'embedded'], aliases: [], kind: 'concept' },
  { zh: '双射', en: ['bijection', 'bijective'], aliases: [], kind: 'both' },
  { zh: '群', en: ['group', 'groups'], aliases: [], kind: 'concept', basic: true },
  { zh: '环', en: ['ring', 'rings'], aliases: [], kind: 'concept', basic: true },
  { zh: '模', en: ['module', 'modules'], aliases: [], kind: 'concept', basic: true },
  { zh: '代数', en: ['algebra'], aliases: [], kind: 'concept', basic: true },
  { zh: '理想', en: ['ideal'], aliases: [], kind: 'concept' },
  { zh: '局部化', en: ['localization', 'localisation'], aliases: [], kind: 'concept' },
  { zh: '生成元', en: ['generator'], aliases: [], kind: 'concept' },
  { zh: '格', en: ['lattice'], aliases: [], kind: 'concept' },
  { zh: '霍奇', en: ['hodge'], aliases: [], kind: 'concept' },
  { zh: '等距', en: ['isometry', 'isometric'], aliases: [], kind: 'concept' },
  { zh: '超平面', en: ['hyperplane'], aliases: [], kind: 'concept' },
  { zh: '爆破', en: ['blow-up', 'blowup'], aliases: [], kind: 'concept' },
  { zh: 'flop', en: ['flop'], aliases: ['弗洛普'], kind: 'concept' },
  { zh: 'Postnikov 系统', en: ['postnikov system', 'postnikov diagram'], aliases: ['Postnikov系统'], kind: 'concept' },
  { zh: '形变', en: ['deformation'], aliases: [], kind: 'concept' },
  { zh: '稳定', en: ['stable'], aliases: [], kind: 'property' },
  { zh: '半稳定', en: ['semistable', 'semi-stable'], aliases: [], kind: 'property' },
  { zh: '有界', en: ['bounded'], aliases: [], kind: 'property' },
  { zh: '有限维', en: ['finite dimensional', 'finite-dimensional'], aliases: [], kind: 'property' },
  { zh: '有限', en: ['finite'], aliases: [], kind: 'property', basic: true },
  { zh: '诺特', en: ['noetherian'], aliases: [], kind: 'property' },
  { zh: '紧合', en: ['proper'], aliases: [], kind: 'property' },
  { zh: '平坦', en: ['flat'], aliases: [], kind: 'property' },
  { zh: '完备', en: ['complete', 'complete'], aliases: [], kind: 'property' },
  { zh: '唯一', en: ['unique', 'uniqueness', 'uniquely'], aliases: [], kind: 'property' },
  { zh: '存在', en: ['exist', 'exists', 'existence'], aliases: [], kind: 'property', basic: true },
  { zh: '光滑', en: ['smooth'], aliases: [], kind: 'property' },
  { zh: '射影', en: ['projective'], aliases: [], kind: 'property' },
  { zh: '加性', en: ['additive'], aliases: [], kind: 'property' },
  { zh: '线性', en: ['linear'], aliases: [], kind: 'property', basic: true },
  { zh: '正交', en: ['orthogonal'], aliases: [], kind: 'property' },
  { zh: '满射', en: ['surjective'], aliases: [], kind: 'property' },
  { zh: '单射', en: ['injective'], aliases: [], kind: 'property' },
  { zh: '分次', en: ['graded'], aliases: [], kind: 'property' },
  { zh: '局部自由', en: ['locally free'], aliases: [], kind: 'property' },
  { zh: '交换', en: ['commutative'], aliases: [], kind: 'property', basic: true },
  { zh: '交换环', en: ['commutative ring'], aliases: [], kind: 'concept' },
  { zh: '特征零', en: ['characteristic zero', 'characteristic 0'], aliases: ['特征 0'], kind: 'property' },
  { zh: '代数闭域', en: ['algebraically closed field'], aliases: [], kind: 'concept' },
  { zh: '等价类', en: ['equivalence class'], aliases: [], kind: 'concept' },
  { zh: '同构类', en: ['isomorphism class'], aliases: [], kind: 'concept' },
];

// 术语表里视为「性质/困惑点」的中文词（A 的 terms.json 没有 kind 字段，靠这张表补）
const PROPERTY_ZH = new Set([
  '全忠实', '正合', '伴随', '等价', '同构', '唯一', '存在', '有界', '有限', '有限维',
  '光滑', '射影', '紧合', '平坦', '完备', '双射', '加性', '线性', '正交', '满射',
  '单射', '稳定', '半稳定', '分次', '局部自由', '交换', '特征零', '诺特',
]);

// 问句记号：决定 question_type，不参与术语表打分（否则「什么时候」永远无法覆盖）
export const MARKERS = [
  '什么时候', '何时', '什么条件', '充要条件', '充要', '判据', '是否', '能否', '可否',
  '为什么', '为何', '怎么分类', '如何分类', '分类', '怎么构造', '如何构造', '构造',
  '什么是', '何为', '何谓', '什么', '怎么样', '怎样', '怎么', '如何', '哪些', '哪个',
  '定义', '证明', '例子', '举例', '示例', '关系', '区别', '联系', '应用', '性质', '意义',
  'when', 'what', 'why', 'how', 'which', 'whether', 'classify', 'classification',
  'construct', 'is there', 'are there', 'does', 'do ',
];

// 中文停用词 / 疑问词 / 句法碎片：切意图时剥掉，避免变成「未知概念」
const STOPWORDS_ZH = [
  '请问', '请帮我', '帮我', '麻烦', '我想知道', '我想问', '想问一下', '想问', '想知道', '问一下',
  '告诉我', '解释一下', '请解释', '说一下', '查一下', '找一下', '搜一下', '看一下',
  '是什么意思', '什么意思', '是什么', '什么样', '是什么样', '的', '地', '得', '之', '之间',
  '起什么作用', '有什么作用', '有什么用', '起什么', '干什么用', '做什么用', '干什么的', '做什么的', '用来干什么',
  '里面', '里头', '里', '中', '内', '外', '上', '下', '前', '后',
  '以及', '并且', '而且', '但是', '因此', '所以', '如果', '那么', '这时', '此时', '其中',
  '上述', '下面', '上面', '如下', '一般', '通常', '具体', '主要', '一些', '一个', '一种', '这个',
  '那个', '这些', '那些', '任何', '所有', '某个', '关于', '通过', '利用', '对于', '关于',
  '我们', '他们', '你们', '我', '你', '他', '它', '自己',
  '与', '和', '及', '或', '在', '于', '对', '从', '到', '向', '把', '被', '让', '给', '用',
  '是', '有', '会', '能', '要', '就', '也', '都', '还', '又', '很', '更', '最', '不', '没',
  '吗', '呢', '吧', '啊', '呀', '么', '嘛', '哦', '的话', '到底', '究竟', '其实', '基本',
  '问题', '内容', '结论', '方法', '定理', '定义', '命题', '引理', '推论', '证明', '例子',
  '东西', '结果', '原因', '条件', '情况', '地方', '方面', '时候', '数学', '书', '章节', '部分',
  '可以', '需要', '应该', '必须', '已知', '假设', '设', '若', '则', '称', '为', '其', '此', '该',
  '数学上', '理论上', '一般来说', '严格', '具体来说', '也就是说', '即', '就是', '等于', '属于',
  '包含', '满足', '得到', '成立', '不成立', '对不对', '有没有', '是否',
];
const STOPWORDS_EN = [
  'a', 'an', 'the', 'of', 'and', 'or', 'with', 'without', 'for', 'from', 'to', 'in', 'on',
  'at', 'by', 'as', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'do', 'does', 'did',
  'can', 'could', 'should', 'would', 'will', 'shall', 'may', 'might', 'must', 'it', 'its',
  'this', 'that', 'these', 'those', 'there', 'here', 'we', 'you', 'they', 'i', 'he', 'she',
  'what', 'when', 'why', 'how', 'which', 'whether', 'if', 'then', 'than', 'so', 'such',
  'one', 'some', 'any', 'all', 'no', 'not', 'about', 'into', 'over', 'under', 'between',
  'mean', 'means', 'meaning', 'define', 'defined', 'definition', 'theorem', 'prove',
];

const GENERIC_RUNS = new Set([
  '性质', '内容', '结论', '方法', '关系', '联系', '区别', '作用', '意义', '应用', '情况',
  '问题', '定理', '定义', '命题', '引理', '推论', '证明', '例子', '条件', '判据', '分类',
  '构造', '时候', '结果', '原因', '东西', '数学', '讲义', '章节', '部分', '一般', '具体',
  '主要', '通常', '上面', '下面', '这里', '那里', '什么', '怎么', '如何', '为什么', '哪些',
  '完整', '陈述', '情形', '表元', '含义', '意思', '作用', '起什',
  '可以', '需要', '应该', '必须', '已知', '假设', '理论', '实际',
]);

// ---------------------------------------------------------------------------
// 基础工具
// ---------------------------------------------------------------------------
const DASH_RE = /[\u2010-\u2015\u2212]/g; // ‐-–—―− 统一成 '-'
const ZERO_RE = /[\u200b-\u200f\u2060\ufeff]/g;

export function normalizeText(s) {
  return String(s == null ? '' : s)
    .replace(ZERO_RE, '')
    .replace(DASH_RE, '-')
    .replace(/-{2,}/g, '-')   // Fourier--Mukai 这种双连字符也算同一个词
    .toLowerCase()
    .replace(/\s+/g, ' ')
    .replace(/(?<=[\u4e00-\u9fff])\s+|\s+(?=[\u4e00-\u9fff])/g, '')
    .trim();
}

function isAscii(s) {
  return /^[\x20-\x7e]+$/.test(s);
}

function toArr(v) {
  if (v == null) return [];
  if (Array.isArray(v)) return v.map(String).map((x) => x.trim()).filter(Boolean);
  return String(v).split(/[,;，；]/).map((x) => x.trim()).filter(Boolean);
}

function escapeRe(s) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function buildAlternation(words) {
  const list = [...new Set(words.map((w) => normalizeText(w)).filter(Boolean))]
    .sort((a, b) => b.length - a.length || (a < b ? -1 : 1));
  if (!list.length) return null;
  return new RegExp(list.map(escapeRe).join('|'), 'g');
}

const BOILER_RE = buildAlternation([
  '请问', '请帮我', '帮我', '麻烦', '我想知道', '我想问', '想问一下', '想问', '想知道',
  '告诉我', '解释一下', '请解释', '说一下', '查一下', '找一下', '搜一下', '看一下',
  '是什么意思', '什么意思', '是什么', '什么样', '是什么样的', '是什么样', '定义是什么',
]);
const STOP_ZH_RE = buildAlternation(STOPWORDS_ZH);
const STOP_EN_RE = (() => {
  const list = [...STOPWORDS_EN].sort((a, b) => b.length - a.length);
  return new RegExp('(?<![a-z])(?:' + list.map(escapeRe).join('|') + ')(?![a-z])', 'g');
})();

// ---------------------------------------------------------------------------
// 术语表
// ---------------------------------------------------------------------------
function normalizeTerm(t) {
  const zh = String(t.zh || '').trim();
  return {
    zh,
    en: toArr(t.en),
    aliases: toArr(t.aliases),
    kind: t.kind || 'concept',
    basic: !!t.basic,
    forms: [],
  };
}

/**
 * 合并内置术语表与外部 terms.json（A 的产物）。
 * 同 zh 合并：en / aliases 取并集；没有 kind 的条目按内置性质词表补。
 */
export function buildLexicon(extraTerms = []) {
  // 允许把 lexiconFor() 的产物再传回来（调用方图省事时），别当成条目数组遍历。
  if (extraTerms && !Array.isArray(extraTerms) && Array.isArray(extraTerms.terms)) return extraTerms;
  const byZh = new Map();
  const formOwner = new Map();
  const own = (term, raw) => {
    for (const v of formVariants(raw)) {
      if (!formOwner.has(v)) formOwner.set(v, term);
      if (!term.forms.includes(v)) term.forms.push(v);
    }
  };

  for (const t of BUILTIN_TERMS) {
    const n = normalizeTerm(t);
    if (!n.zh) continue;
    byZh.set(n.zh, n);
    own(n, [n.zh, ...n.aliases, ...n.en]);
  }

  for (const raw of extraTerms || []) {
    const zh = String((raw && raw.zh) || '').trim();
    if (!zh) continue;
    const en = toArr(raw.en);
    const aliases = toArr(raw.aliases);
    let cur = byZh.get(zh);
    if (!cur) {
      // A 的 terms.json 可能给同一个概念起另一条中文名（如「Fourier--Mukai 变换」），
      // 只要英文形已经属于某条目，就并进那条，别在词表里另立门户——
      // 否则同一个概念会分成两个组，跨语言的 refEquation 桥就断了。
      for (const f of formVariants([...en, ...aliases])) {
        const owner = formOwner.get(f);
        if (owner) { cur = owner; break; }
      }
    }
    if (cur) {
      for (const e of en) if (!cur.en.includes(e)) cur.en.push(e);
      for (const a of aliases) if (!cur.aliases.includes(a)) cur.aliases.push(a);
      if (cur.zh !== zh && !cur.aliases.includes(zh)) cur.aliases.push(zh);
      if (cur.kind === 'concept' && PROPERTY_ZH.has(zh)) cur.kind = 'both';
      if (raw.basic) cur.basic = true;
      own(cur, [zh, ...en, ...aliases]);
      continue;
    }
    const kind = raw.kind === 'property' || raw.kind === 'both'
      ? raw.kind
      : PROPERTY_ZH.has(zh) ? 'both' : 'concept';
    const term = { zh, en, aliases, kind, basic: !!raw.basic, forms: [] };
    byZh.set(zh, term);
    own(term, [zh, ...en, ...aliases]);
  }

  const forms = [];
  const seen = new Set();
  const terms = [...byZh.values()].sort((a, b) => (a.zh < b.zh ? -1 : 1));
  for (const t of terms) {
    const list = [t.zh, ...t.aliases, ...t.en];
    for (const v of formVariants(list)) {
      if (!v || seen.has(v)) continue;
      seen.add(v);
      forms.push({ form: v, term: t, via: isAscii(v) ? 'en' : 'zh', ascii: isAscii(v) });
      if (!t.forms.includes(v)) t.forms.push(v);
    }
  }
  forms.sort((a, b) => b.form.length - a.form.length || (a.form < b.form ? -1 : 1));
  return { terms, forms, byZh };
}

/** 一个字面形的所有归一化变体（含连字符/空格互换），用于匹配与合并 */
function formVariants(list) {
  const out = new Set();
  for (const rawForm of list) {
    const f = normalizeText(rawForm);
    if (!f) continue;
    out.add(f);
    if (f.includes('-')) out.add(f.replace(/-/g, ' '));
    if (f.includes(' ')) out.add(f.replace(/ /g, '-'));
  }
  return out;
}

const LEX_CACHE = new WeakMap();

export function lexiconFor(terms) {
  if (!terms) {
    if (!LEX_CACHE.has(BUILTIN_TERMS)) LEX_CACHE.set(BUILTIN_TERMS, buildLexicon([]));
    return LEX_CACHE.get(BUILTIN_TERMS);
  }
  let lex = LEX_CACHE.get(terms);
  if (!lex) {
    lex = buildLexicon(terms);
    LEX_CACHE.set(terms, lex);
  }
  return lex;
}

// ---------------------------------------------------------------------------
// 问句类型 / 作品识别
// ---------------------------------------------------------------------------
const QT_RULES = [
  ['proof', /(?:\bprove\b|\bproof\b|证明|求证|怎么证明|如何证明)/],
  ['definition', /(?:什么是|何为|何谓|什么叫|是什么|的定义|的定义是|什么意思|\bwhat is\b|\bwhat are\b|\bdefine\b)/],
  ['example', /(?:例子|举例|示例|举个例|\bexample\b)/],
  ['theorem', /(?:什么时候|何时|什么条件|充要|判据|是否|能否|可否|\bwhen\b|\bwhether\b|\bif and only if\b)/],
  ['theorem', /(?:怎么分类|如何分类|分类|归类|\bclassif\w*\b|\bcharacteri[sz]\w*\b)/],
  ['theorem', /(?:怎么构造|如何构造|构造|\bconstruct\w*\b)/],
  ['theorem', /(?:为什么|为何|\bwhy\b)/],
];

export function detectQuestionType(qn) {
  for (const [type, re] of QT_RULES) if (re.test(qn)) return type;
  return 'general';
}

export function detectWork(rawQuestion, qn, works) {
  if (!Array.isArray(works) || !works.length) return null;
  // 调用方可能直接传原始问句当 qn，这里自己归一一次，别依赖外部预处理。
  qn = normalizeText(qn || rawQuestion);
  // 1) 显式作品编号
  const m = qn.match(/(?:^|[^a-z0-9])([a-z]{2}\d{2}-\d{2})(?![0-9])/);
  if (m) {
    const id = m[1].toUpperCase();
    const hit = works.find((w) => String(w.work).toUpperCase() === id);
    if (hit) return hit.work;
  }
  // 2) 《标题》
  const book = String(rawQuestion || '').match(/《([^》]{1,40})》/);
  if (book) {
    const t = normalizeText(book[1]).replace(/\s+/g, '');
    const hit = works.find((w) => normalizeText(w.title).replace(/\s+/g, '') === t)
      || works.find((w) => {
        const wt = normalizeText(w.title).replace(/\s+/g, '');
        return wt.length >= 3 && (wt.includes(t) || t.includes(wt));
      });
    if (hit) return hit.work;
  }
  // 3) 书名的「明确指称」形式：书名 full title 必须带指示词，避免把
  //    「凝聚层的导出范畴里…」这种主题短语误判成点名作品（会把阈值打穿）。
  const flat = qn.replace(/\s+/g, '');
  let best = null;
  for (const w of works) {
    const names = [w.title, ...(w.aliases || [])].map((x) => normalizeText(x).replace(/\s+/g, '')).filter(Boolean);
    for (const n of names) {
      if (n.length < 6) continue;
      if (flat.includes(`这本书${n}`) || flat.includes(`该书${n}`) || flat.includes(`${n}这本书`) || flat.includes(`${n}一书`)) {
        if (!best || n.length > best.len) best = { work: w.work, len: n.length };
      }
    }
  }
  return best ? best.work : null;
}

// ---------------------------------------------------------------------------
// 术语匹配
// ---------------------------------------------------------------------------
function boundaryOk(qn, start, end, ascii) {
  if (!ascii) return true;
  const before = start > 0 ? qn[start - 1] : '';
  const after = end < qn.length ? qn[end] : '';
  if (before && /[a-z]/.test(before)) return false;
  if (after && /[a-z]/.test(after)) return false;
  return true;
}

function matchTerms(qn, lex) {
  // 从左到右扫：每个位置优先匹配最长的词，匹配上就跳过这一段。
  // 必须「先位置、后长度」：否则「全忠实」会被更长的「忠实函子」抢先吃掉，
  // 「什么是全忠实函子？」就只剩「忠实函子」这个概念（A3 的根因）。
  if (!lex._byFirst) {
    const m = new Map();
    for (const item of lex.forms) {
      const c = item.form[0];
      let arr = m.get(c);
      if (!arr) { arr = []; m.set(c, arr); }
      arr.push(item);
    }
    for (const arr of m.values()) {
      arr.sort((a, b) => b.form.length - a.form.length || (a.form < b.form ? -1 : 1));
    }
    lex._byFirst = m;
  }
  const mask = new Uint8Array(qn.length);
  const hits = [];
  for (let i = 0; i < qn.length; i++) {
    if (mask[i]) continue;
    const bucket = lex._byFirst.get(qn[i]);
    if (!bucket) continue;
    for (const item of bucket) {
      const f = item.form;
      if (f.length > qn.length - i) continue;
      if (!qn.startsWith(f, i)) continue;
      const j = i + f.length;
      let free = true;
      for (let k = i; k < j; k++) if (mask[k]) { free = false; break; }
      if (!free || !boundaryOk(qn, i, j, item.ascii)) continue;
      mask.fill(1, i, j);
      hits.push({ term: item.term, via: item.via, surface: qn.slice(i, j), start: i, end: j });
      i = j - 1;
      break;
    }
  }
  hits.sort((a, b) => a.start - b.start || b.end - a.end);
  return { mask, hits };
}

function groupHits(hits, want) {
  const map = new Map();
  for (const h of hits) {
    const t = h.term;
    const isConcept = t.kind === 'concept' || t.kind === 'both';
    const isProperty = t.kind === 'property' || t.kind === 'both';
    if (want === 'concept' && !isConcept) continue;
    if (want === 'property' && !isProperty) continue;
    let g = map.get(t.zh);
    if (!g) {
      g = {
        zh: t.zh, en: t.en.slice(), aliases: t.aliases.slice(), forms: t.forms.slice(),
        kind: t.kind, basic: t.basic, surfaces: [], viaZh: false, viaEn: false,
      };
      map.set(t.zh, g);
    }
    if (!g.surfaces.includes(h.surface)) g.surfaces.push(h.surface);
    if (h.via === 'zh') g.viaZh = true; else g.viaEn = true;
  }
  return [...map.values()].sort((a, b) => (a.zh < b.zh ? -1 : 1));
}

// ---------------------------------------------------------------------------
// 未知概念：剥掉已匹配术语 / 套话 / 停用词后剩下的中文块
// ---------------------------------------------------------------------------
function extractUnknown(qn, mask, raw, hits, aliases) {
  let masked = '';
  for (let i = 0; i < qn.length; i++) masked += mask[i] ? '\u0001' : qn[i];
  // 已经作为术语命中的字面（含英文名），不要再当成未知词
  const hitForms = new Set();
  for (const h of hits || []) for (const f of h.term.forms || []) hitForms.add(f);
  const hitFormList = [...hitForms];

  // 别名/音译名（中山、塞尔…）先认出来：它们含有单字停用词（「中」），
  // 先被 STOP_ZH 切碎就再也捞不回来了。只认「不是已知术语」的音译名，
  // 否则「导出范畴（derived category）」这种括号对会被当成专名再打一次分。
  const aliasHits = [];
  if (aliases && aliases.en2zh) {
    for (const [, rec] of aliases.en2zh) {
      if (!rec || !rec.proper) continue;
      const zh = rec.zh;
      if (!zh || zh.length < 2 || zh.length > 10) continue;
      if (!qn.includes(zh)) continue;
      if (hitForms.has(zh) || GENERIC_RUNS.has(zh)) continue;
      // 「积分」「变换」是已命中术语「积分变换」的一部分：它们不是独立的音译名
      if (hitFormList.some((f) => f !== zh && f.includes(zh))) continue;
      if (aliasHits.some((x) => x.zh === zh)) continue;
      aliasHits.push({ zh, en: '' });
      masked = masked.split(zh).join('\u0002');
    }
  }
  masked = masked.replace(BOILER_RE, '\u0002').replace(STOP_ZH_RE, '\u0002').replace(STOP_EN_RE, '\u0002');

  const names = []; // 拉丁专名（Orlov / Bondal–Orlov / Nakayama）
  const NAMED_RE = /[A-Z][A-Za-z0-9'’]*(?:\s*[–\-‐‑]\s*[A-Z][A-Za-z0-9'’]*)*/g;
  for (const m of String(raw || '').matchAll(NAMED_RE)) {
    const disp = m[0].replace(/\u2013|\u2014|\u2212/g, '-').replace(/\s*-\s*/g, '-');
    if (disp.length < 3) continue;
    const low = normalizeText(disp);
    if (hitForms.has(low)) continue;
    if (!names.some((x) => x.low === low)) names.push({ disp, low });
  }

  const out = []; // { zh, en[], aliases[], must }
  for (const r of masked.match(/[\u4e00-\u9fff]{2,8}/g) || []) {
    if (r.length < 2) continue;
    if (GENERIC_RUNS.has(r)) continue;
    if (out.some((x) => x.zh === r)) continue;
    const en = (aliases && aliases.zh2en && aliases.zh2en.get(r)) || '';
    out.push({ zh: r, en: en ? [en] : [], aliases: [], must: false });
  }
  for (const nm of names) {
    if (out.length >= 4) break;
    out.push({ zh: nm.disp, en: [nm.low], aliases: [], must: true });
  }
  for (const h of aliasHits) {
    if (out.length >= 4) break;
    if (out.some((x) => x.zh === h.zh)) continue;
    out.push({ zh: h.zh, en: [h.en], aliases: [], must: false });
  }
  return out;
}


// ---------------------------------------------------------------------------
// 入口
// ---------------------------------------------------------------------------
/**
 * @param {string} question
 * @param {{works?: Array, terms?: Array, aliases?: {en2zh?: Map, zh2en?: Map}}} opts
 */
export function analyze(question, opts = {}) {
  const raw = String(question == null ? '' : question);
  const qn = normalizeText(raw);
  const lex = lexiconFor(opts.terms);
  const question_type = detectQuestionType(qn);
  const work = detectWork(raw, qn, opts.works);

  if (!qn) {
    return {
      question: raw, cleaned: '', concepts: [], properties: [], question_type, work,
      markers: [], unknown: [], via: { zh: false, en: false },
      groups: { concepts: [], properties: [], unknown: [] }, mask: new Uint8Array(0),
    };
  }

  const { mask, hits } = matchTerms(qn, lex);
  const concepts = groupHits(hits, 'concept');
  const properties = groupHits(hits, 'property');
  const alias = opts.aliases || null;
  const knownZh = new Set([...concepts.map((g) => g.zh), ...properties.map((g) => g.zh)]);
  const unknownRaw = extractUnknown(qn, mask, raw, hits, alias).filter((x) => !knownZh.has(x.zh));
  const unknownGroups = unknownRaw.map((x) => {
    const forms = new Set();
    const aliases = new Set();
    const add = (v, isAlias) => {
      const n = normalizeText(v);
      if (!n || n.length < 2) return;
      if (!forms.has(n)) { forms.add(n); if (isAlias) aliases.add(v); }
    };
    if (x.must) {
      add(x.zh, false);
      for (const e of x.en) {
        add(e, false);
        const head = e.split(/[\s-]+/)[0];
        if (alias && alias.en2zh) {
          const rec = alias.en2zh.get(e) || alias.en2zh.get(head);
          if (rec && rec.zh) add(rec.zh, true);
        }
      }
    } else {
      add(x.zh, false);
      for (const e of x.en) add(e, true);
      if (alias && alias.zh2en) {
        const en = alias.zh2en.get(x.zh);
        if (en) add(en, true);
      }
    }
    return {
      zh: x.zh, en: x.en.slice(), aliases: [...aliases], forms: [...forms],
      surfaces: [x.zh], kind: 'concept', basic: false, must: x.must,
      viaZh: true, viaEn: x.en.length > 0,
    };
  });
  const unknown = unknownRaw.map((x) => x.zh);
  const markers = MARKERS.filter((m) => {
    const mm = normalizeText(m);
    return mm && qn.includes(mm);
  });

  // 清理后的查询（仅用于调试/展示）
  let cleaned = '';
  for (let i = 0; i < qn.length; i++) cleaned += mask[i] ? ' ' : qn[i];
  cleaned = cleaned.replace(BOILER_RE, ' ').replace(STOP_ZH_RE, ' ').replace(STOP_EN_RE, ' ').replace(/\s+/g, ' ').trim();

  return {
    question: raw,
    cleaned,
    concepts: concepts.map((g) => g.zh),
    properties: properties.map((g) => g.zh),
    question_type,
    work,
    markers,
    unknown,
    via: {
      zh: concepts.some((g) => g.viaZh) || properties.some((g) => g.viaZh),
      en: concepts.some((g) => g.viaEn) || properties.some((g) => g.viaEn),
    },
    groups: {
      concepts,
      properties,
      unknown: unknownGroups,
    },
    mask,
  };
}

/** 供测试/调试：给出某句话切出来的全部字面形 */
export function debugIntent(question, opts) {
  const a = analyze(question, opts);
  return {
    question_type: a.question_type,
    work: a.work,
    concepts: a.groups.concepts.map((g) => ({ zh: g.zh, surface: g.surfaces, en: g.en })),
    properties: a.groups.properties.map((g) => ({ zh: g.zh, surface: g.surfaces })),
    unknown: a.unknown,
    cleaned: a.cleaned,
  };
}
