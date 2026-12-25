/**
 * 全库统一归一化（卡片 / 原文 / 译文三层共用）
 *
 * 之前三层各写一套：卡片层做了 NFKC + 破折号统一，译文层和原文层只 toLowerCase()。
 * 结果同一个词「Gromov-Witten」在卡片层查得到、在译文层 0 命中——用户输入的是
 * 标准 ASCII 连字符，而语料里是 Gromov–Witten / Gromov--Witten。
 */
const DASH = /[\u2010-\u2015\u2212\u2043\uFE58\uFE63\uFF0D]/g;
const ZERO_WIDTH = /[\u200b-\u200f\u2060\ufeff]/g;

/** NFKC（全角→半角）+ 去零宽字符 + 破折号统一成 "-" + 连续连字符压成一个 */
export function normText(s) {
  return String(s ?? "")
    .normalize("NFKC")
    .replace(ZERO_WIDTH, "")
    .replace(DASH, "-")
    .replace(/-{2,}/g, "-");
}

/** 检索用的最终形态：再小写 */
export const lowerText = (s) => normText(s).toLowerCase();
