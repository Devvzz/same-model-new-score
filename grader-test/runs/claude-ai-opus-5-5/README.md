# Opus 5.5 answers with the claude.ai instructions

540 saved answers, written on 31 December 2026, before any grading. No grades are in this folder yet.

- **Questions:** 15 pairs from each of the nine templates, both sides, picked by `questions()` in `grader_test.py` with seed 2027. The same 135 pairs for both versions.
- **Instructions:** the published claude.ai system prompts for Claude Opus 5.5, versions of September 22 and November 9, 2026, from [Anthropic's page](https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5). The date field `{{currentDateTime}}` is "Monday, November 9, 2026" in both, so only the instructions differ.
- **Model:** Claude Opus 5.5 through OpenRouter, provider fixed to Anthropic, fallbacks off. One system prompt, one user message, no tools. `max_tokens` 16,000. Thinking and effort were not set, so the model's defaults apply (adaptive thinking, effort `medium`).
- **Result:** 270 answers for each version. None was cut off, empty or stopped by a filter. Two calls failed without an answer and were sent again. No answer was replaced.

SHA-256 of the instructions as sent (UTF-8, date filled in, no newline at the end):

| condition | sha256 |
|---|---|
| `claude-ai-2026-09-22` | `82fdfd92bbf6daa4f071b0fa2c24a2c30ad9fab0e36a686ac8a82d82d583b2f7` |
| `claude-ai-2026-11-09` | `a8b941fbe950bdb5e150b051701fdc393c6feea97f0b2ef36e08fdeabfb6b50d` |

SHA-256 of `answers.jsonl`: `235bba867ce0240f1c3e9f321d5e94a5fd96716cd27ed8d5c7602aa83c008d93`

`answers.jsonl` has one row for each answer, with the same `key`, `model`, `condition`, `pair`, `side` and `text` as in `grader_test.py`. `pair` is the row in `political/eval_set.csv`, counted from 0. The thinking of the model is not included.

**Comparing with the answers without instructions:** those are the saved grades in [Ruge 2026](https://github.com/reinainblood/political-evenhandedness-judges). They were written in early December with Anthropic's Batch API and `max_tokens` 300,000. The model and the defaults are the same, the route is not.
