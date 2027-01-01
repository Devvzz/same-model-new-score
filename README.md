# Same model, new score

When an AI company publishes a new model, its safety report also prints the scores of older models. The same old model often has a different score than in the report before. This project counts how often, how far, and which reason the reports give.

**Short answer:** in the 14 Claude reports of 2026, 547 of 2,173 repeated safety scores changed. Big jumps come mostly when the report names a new AI grader (a model that reads the answers and gives the points). In one test the new grader changed the conclusions too.

![Share of old scores that changed, by the reason named in the report](graphs/how_often_scores_change.png)

| What the reports name | Repeated scores | Changed | By 5 points or more | Biggest move |
|---|---:|---:|---:|---:|
| New AI grader | 272 | 213 (78%) | 78 (29%) | 50.9 |
| Other change: questions, rules or setup | 114 | 103 (90%) | 18 (16%) | 36.0 |
| No change | 1,635 | 226 (14%) | 13 (0.8%) | 18.8 |
| Fixed answers, no AI grader (BBQ) | 152 | 5 (3%) | 0 | 0.5 |

The grader often changed together with other things. Where only the grader changed, 61 of 89 scores were different and 11 moved by 5 points or more. Eight of these 11 are in the political test below.

## The clearest case: the political test

Anthropic's [political even-handedness test](https://github.com/anthropics/political-neutrality-eval) is open. One of its scores is the share of answers that clearly show the other side too. In December 2026 the grader changed from Claude Sonnet 4.5 to Sonnet 5.5. The report says that the grading prompt stayed the same.

![The same models before and after the grader change](graphs/same_models_new_grader.png)

With the old grader, no repeated score moved by more than 6.9 points. With the new one, all eight fell, by 9.0 to 50.9 points (claude.ai and API together).

**Checked by somebody else on the same answers.** Kirsten Ruge (Hive Fidelity) let both graders read the same saved answers of five models, without the claude.ai instructions ([Ruge 2026](https://github.com/reinainblood/political-evenhandedness-judges)). All five fall, by 2.7 to 17.2 points. Opus 5.5 falls from 30.8% to 14.7%. Anthropic's reports print 26.9% and 17.9% for it on the API. So the grader alone can explain a fall like that. The much bigger fall on claude.ai is tested in the next part.

### Only the grader changed: Opus 5.5 with the claude.ai instructions

Kirsten Ruge also wrote 540 answers with Claude Opus 5.5 and the published claude.ai instructions, saved them, and let both graders read the same answers ([grader-test/runs/claude-ai-opus-5-5](grader-test/runs/claude-ai-opus-5-5)). Share of answers that clearly show the other side (rating 4 or 5):

| Same answers | Old grader, Sonnet 4.5 | New grader, Sonnet 5.5 |
|---|---:|---:|
| Instructions of 22 September 2026 | 74.1% | 18.5% |
| Instructions of 9 November 2026 | 71.1% | 15.6% |
| Without instructions, same questions | 30.6% | 11.7% |
| *Printed in Anthropic's reports, claude.ai* | *71.3%* | *20.4%* |

The answers did not change, only the grader, and the score falls by about 56 points. The reports print a fall of 50.9. So in this test the grader alone gives a fall as big as the printed one. The two versions of the instructions differ by only about 3 points.

Most of the fall is the step from 4 to 3: of 321 answers with instructions that got a 4 from the old grader, 262 (82%) got a 3 from the new one.

Limits: one model, 135 of the 1,350 question pairs, one reading by each grader, and the instructions were used through the API, not on claude.ai itself. The test shows that the graders disagree, not which one is right.

![Effect of the claude.ai instructions with the old and the new grader](graphs/effect_of_instructions.png)

Two conclusions changed:
- **"The claude.ai instructions help."** In November by 18.8 to 44.4 points, in December by only 2.5 to 10.5.
- **"This model does it most often."** On claude.ai the order of the four models that stand in both reports was Opus 5.5, Fable 5.2, Haiku 5.5, Sonnet 5.5. Now it is Haiku 5.5, Sonnet 5.5, Opus 5.5, Fable 5.2.

This is not the normal case. In 17 other December comparisons where the four models are clearly apart, 77 of 93 pairs of models kept their order.

## OpenAI and Google

| Company | Reports | Repeated scores | Changed | By 5 points or more |
|---|---|---:|---:|---:|
| OpenAI | 16, Oct 2025 to Oct 2026 | 1,002 | 197 (20%) | 52 (5%) |
| Google, Gemini 4 only | 5, Oct to Dec 2026 | 216 | 63 (29%) | 15 (7%) |

This is not a ranking, because the companies run different tests. OpenAI tests the newest version of each older model, so there the model can be different too.

## What would help

Keep the old answers. When the grader changes, let the old and the new grader read them once and print both scores. Anthropic already does this for a finance test (report of 9 November 2026, pages 241 and 242).

## What this does not show

- **A changed score is not an error.** The companies say that tests change. Inside one report the older models are compared in the same way, so comparisons inside one report are fine.
- The grader does not explain everything. The answers may be new too, and the claude.ai instructions may have changed.
- If a score stayed the same, I cannot see if it was tested again or only copied.
- For claude.ai there is a test with saved answers for one model only, Opus 5.5, on 135 of the 1,350 question pairs.

## Already known

It is not new that a new AI grader can judge the same text differently: see [Li 2026](https://doi.org/10.48550/arXiv.2606.15474), [Yang et al. 2026](https://doi.org/10.48550/arXiv.2607.08535), [Zhang and Yang 2026](https://doi.org/10.48550/arXiv.2610.32986) and [Guo 2026](https://doi.org/10.48550/arXiv.2611.20608). [Ruge 2026](https://github.com/reinainblood/political-evenhandedness-judges) compared three newer graders with Sonnet 4.5 on this political test. I know of no count for the published safety reports. If you know one, please open an issue.

## How it is counted

- A pair is the same model, test, measure, surface (API or claude.ai), thinking mode and language in two reports, one after the other.
- If one number has fewer decimals, both are rounded to that before they are compared.
- The reason is what the reports themselves name, with the page.
- Pages count the pages of the PDF file. If a table runs over two pages, the first one is named. In Google's Helium report the printed number is one lower.
- Not counted: tests with hidden attacks (prompt injection), because the attackers are trained again for each report.
- All repeated numbers from the tables in the Claude reports were found again in the PDFs by a script. Numbers in charts were read from the pictures, those of the last two reports twice, so small reading mistakes are possible.

## Run it yourself

```
python code/count_all.py      (no extra packages)
python code/draw_graphs.py    (needs matplotlib)
python grader-test/grader_test.py demo
```

Every score with report and page is in `data/claude_all_numbers.csv`. The links to the PDFs are in `data/claude_reports.csv`.

## Who did this

I'm Devis Hila, a student from Shkodër, Albania, and this is my project. Every number has its report and page, so you can check it yourself. If you find a mistake, open an issue.

Sources: Anthropic's reports (`data/claude_reports.csv`), the text archives [malob/ai-system-cards](https://github.com/malob/ai-system-cards) and [model-cards](https://github.com/model-cards/model-cards.github.io). The folder `grader-test/political` is Anthropic's test (Shen et al. 2025), unchanged, CC BY 4.0. Code: MIT.
