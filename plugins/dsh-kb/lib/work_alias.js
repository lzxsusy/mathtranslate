/**
 * 作品别名。
 *
 * 知识单元层（units.jsonl）用出版/工程编号（SY02-33 / SY02-14），
 * 但卡片层长期用读书会代号（glc = geometric Langlands notes，bdh = ...）。
 * 用户两边混着叫；不做别名解析时 kb_outline("glc") 会显示「章 0 · 单元 0」，
 * kb_locate(work="glc") 直接报「库里没有作品」。
 *
 * 这里只做**显式**别名，不猜、不做模糊匹配：
 *   - glc → SY02-33《几何Langlands理论导论（陈麟）_中文译注校订版》
 *   - bdh → SY02-14《Hitchin可积系统的量子化与Hecke特征层》
 * 别名大小写不敏感；SY* 编号原样返回。
 */
export const WORK_ALIASES = Object.freeze({
  glc: "SY02-33",
  bdh: "SY02-14",
});

/** 别名 → 目标作品编号；不是别名返回 null */
export function aliasOf(work) {
  const k = String(work ?? "").trim();
  if (!k) return null;
  return WORK_ALIASES[k.toLowerCase()] ?? null;
}

/** 统一解析：{ requested, work, alias }（alias 为命中的别名，未命中为 null） */
export function resolveWork(work) {
  const requested = String(work ?? "").trim();
  if (!requested) return { requested: "", work: "", alias: null };
  const target = aliasOf(requested);
  return { requested, work: target || requested, alias: target ? requested : null };
}
