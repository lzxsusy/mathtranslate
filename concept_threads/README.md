# concept_threads

每条 thread 一个目录，结构固定：

- `THREAD.md`：人读；概念卡、证据表、关系图、差异、记号冲突、任务表、验收状态。
- `thread.json`：机读；evidence/relations/tasks/concept_card/ai_reader_eval。
- `tasks.jsonl`：任务样本；全部 candidate，不直接进训练。
- `candidates.jsonl`：候选段池；只做召回，不等于证据。
- `qa.json`：`verify_thread.py` 的机器验收结果。
- `eval/`：AI 读者题、rubric、B0/B2 答案与评分。

规则：先 source_checked，再 concept_checked，再 ai_reader_passed；`No source, no entry`。
