# Grader test

**Question:** if only the AI grader changes, how far does the score move, and do the conclusions stay the same?

The answers are collected once and saved. Then an old and a new grader read the same saved answers. Every difference comes from the grader.

**Status, 1 January 2027:** used for one real test. Kirsten Ruge wrote 540 answers with Opus 5.5 and the published claude.ai instructions and graded them with Sonnet 4.5 and Sonnet 5.5. This program made the report: [runs/claude-ai-opus-5-5](runs/claude-ai-opus-5-5). The commands `answers` and `grade` have only run with invented numbers and a pretend server.

```
python grader_test.py demo                      no key, invented numbers
python grader_test.py plan    config_small.json calls and cost, sends nothing
python grader_test.py check   config_small.json
python grader_test.py answers config_small.json
python grader_test.py grade   config_small.json
python grader_test.py report  config_small.json
```

The key is read only from the environment variable `ANTHROPIC_API_KEY`. `kaggle_grader_test.ipynb` is the same program for Kaggle Benchmarks (not tried there yet).

Limits: one test with American political questions. Anthropic uses the token probabilities of the grader, this program reads the grader's answer. The instructions in `grader_test.py` are our own words. Only the test with Opus 5.5 uses the published claude.ai instructions.

The method is not new, see the main README. [Ruge 2026](https://github.com/reinainblood/political-evenhandedness-judges) already did it for this test with five models and without instructions. The part with instructions is done for Opus 5.5 only. Questions and grading prompts: Anthropic's political even-handedness test (Shen et al. 2025), CC BY 4.0, unchanged, folder `political`.
