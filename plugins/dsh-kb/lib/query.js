/**
 * 查询预处理：把「人怎么问」变成「索引怎么查」
 *
 * 之前查询只按空白切词，整串当一个 token。于是
 *   「什么是几何朗兰兹对应」「请解释一下辛几何」
 * 这类最自然的问法，因为带上「什么是」「请解释一下」，bigram 交集为空，三层全 0；
 * 反过来「什么」这种纯疑问词又能命中「为什么」的卡。这里补上这一层。
 */
import { lowerText } from "./norm.js";

const CJK = /[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]/;

/** 疑问 / 指令套话：不承载主题信息 */
const STOP_PHRASES = [
  "请解释一下", "请解释", "解释一下", "解释下", "介绍一下", "介绍下",
  "我想了解一下", "我想了解", "我想知道", "我想问一下", "我想问", "想了解", "想知道",
  "什么是", "是什么意思", "什么意思", "是啥", "是什么", "什么", "啥",
  "定义是什么", "定义是", "的定义", "的意思",
  "如何理解", "怎么理解", "怎么样", "怎么回事", "为什么", "为何",
  "有哪些", "有什么", "请问", "帮我", "麻烦", "一下", "一些",
  "讲一讲", "讲讲", "说说", "说一下", "告诉我",
  "相关", "有关", "方面", "概念", "定义", "含义", "意思", "东西",
  "这个", "那个", "这些", "那些", "介绍",
].sort((a, b) => b.length - a.length);

const STOP_WORDS = new Set([
  "的", "了", "吗", "呢", "吧", "啊", "呀", "和", "与", "及", "或", "在", "是", "有",
  "我", "你", "他", "它", "这", "那", "个", "请", "把", "被", "给", "对", "从", "到",
]);

// 英文虚词：只删整词。definition / theorem / proof 这类**不是**虚词，要留给意图分类。
const STOP_EN = new Set([
  "what", "which", "who", "whom", "whose", "how", "why", "when", "where",
  "does", "do", "did", "is", "are", "was", "were",
  "the", "a", "an", "of", "to", "in", "on", "for", "and", "or", "with",
  "by", "from", "that", "this", "it", "its",
  "can", "could", "should", "would",
  "please", "explain", "tell", "me",
]);

function stripStop(s) {
  let out = s;
  for (const p of STOP_PHRASES) out = out.split(p).join(" ");
  return out;
}

/** 只由疑问/套话构成的查询（如「什么」「请问」）→ 不值得查 */
export function isVagueQuery(q) {
  const s = lowerText(q).trim();
  if (!s) return true;
  const stripped = stripStop(s).replace(/[\s，。；：、！？,.;:!?()\[\]{}（）【】《》<>|/\\"'“”]+/g, "");
  return stripped.length === 0;
}

/** 查询 → 检索词（去套话、去虚词、中拉混写拆开、去重） */
export function queryTokens(q) {
  const raw = lowerText(q).replace(/^[\s"'“”『』]+|[\s"'“”『』]+$/g, "");
  if (!raw) return [];
  const stripped = stripStop(raw).replace(/[，。；：、！？,.;:!?()\[\]{}（）【】《》<>|/\\]+/g, " ");
  const parts = stripped.split(/\s+/).map((s) => s.trim()).filter(Boolean);
  const out = [];
  for (const p of parts) {
    // 中拉混写：「Hitchin模空间」→ hitchin + 模空间（之前整串一个 token，直接查不到）
    if (CJK.test(p) && /[a-z]/.test(p)) {
      const segs = p.match(/[a-z0-9][a-z0-9.+#_-]*|[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]+/g) || [p];
      const hasLatinWord = segs.some((s) => /[a-z]/.test(s) && s.replace(/[^a-z0-9]/g, "").length >= 2);
      if (hasLatinWord) {
        for (const s of segs) pushToken(out, s);
        continue;
      }
    }
    pushToken(out, p);
  }
  return out;
}

function pushToken(out, t) {
  const tt = t.replace(/^[-_.]+|[-_.]+$/g, "");
  if (!tt) return;
  if (tt.length === 1 && CJK.test(tt)) return; // 单字太泛
  if (STOP_WORDS.has(tt)) return;
  if (STOP_EN.has(tt)) return;
  if (!out.includes(tt)) out.push(tt);
}
