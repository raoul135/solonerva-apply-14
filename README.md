![Amber glass lenses separate a claim from its supporting evidence](assets/cover.jpg)

# SoloNerva Apply 14

**[Advanced demo · When two passages make one answer.](https://raoul.pages.dev/solonerva-apply#advanced)** · [Recorded measurements](measurement.json)

**[Can I claim this tool saved time?](https://raoul.pages.dev/solonerva-apply#experiment)**

“The tool checks 24 orders per week.” That tells me how much work gets done. How long did it take? This standalone Python example checks what a fictional note can support.

<picture>
  <source media="(max-width: 600px)" srcset="assets/example-phone.png">
  <img src="assets/example.png" alt="The running Python example cites Dispatch log version 2, accepts the weekly volume and requests comparable measurements.">
</picture>

## Field test

Complete replies rose from 12/23 to 23/23 on one CV. Both versions withheld all three unsupported claims and found a target in 26/28 search checks.

I linked headings to nearby evidence and checked the project, document revision and approval before assembling an answer. Twenty replies came directly from verified excerpts.

The exercise tries the same sentence under a different heading, document, revision and approval. It uses pre-labelled passages. It does not rerun document extraction or model inference.

Run the focused checks from the repository root with Python 3.12.

```sh
python -m unittest discover -s tests -p test_advanced_case.py -v
```

[Read the checks](tests/test_advanced_case.py) · [Scope and limitations](measurement.json)

## Try a better source

Choose **Code → Download ZIP** on GitHub, extract the folder and open `demo.html` in your browser. The [file on GitHub](demo.html) displays the source.

Choose **Timed batch**. The same 24 orders took 95 minutes before and 60 after. I can now say **“Review took 35 fewer minutes for this batch of 24 orders.”** One batch tells me nothing about next week.

| Fictional note | What the check returns |
| --- | --- |
| Dispatch log · v2 | 24 orders a week, with a citation |
| Timing study · v1 | A measured difference for one batch |
| Release diary | No comparable evidence |
| Trial notes · draft | Withhold the unapproved passage |
| Dispatch log · v1 | Withhold the superseded revision |

### Run the Python example

Python 3.10+ and the standard library are enough. From the repository root, run

```sh
python check.py
python -m unittest discover -s tests -v
python render.py
```

[Read the rules](check.py) · [Change a fictional note](fixtures/notes.json) · [See the rule tests](tests/test_check.py) · [Check the passage tests](tests/test_passages.py)

The checker first verifies the supplied approval and revision fields. It trims outer whitespace on a copy for matching, preserving the original passage and citation. It recognises two sentence patterns and calculates the difference for one batch. The renderer writes those results to a local HTML file. Free-form paraphrases can be missed. No model, index or private application code is included.

## Inside the full application

<picture>
  <source media="(max-width: 600px)" srcset="assets/flow-phone.png">
  <img src="assets/flow.png" alt="Docling extracts text, PostgreSQL records revision approval, Qdrant retrieves passages and local Qwen drafts an answer for citation checks.">
</picture>

I review the extracted wording before approving a revision. Search combines keyword and vector matches. The assistant rechecks source eligibility and quotations before showing the answer. Replacing a file requires a new approval.

**14.1** is the development baseline. **14.2 Lab** runs candidate changes in isolation. The **14.2 Dashboard** is the separate daily application.

## What the Testing Centre found

I turn a weak answer into a reviewed test, replay it against approved documents and inspect missing evidence before accepting a change. The [25 December 2026 Qwen run](https://raoul.pages.dev/lab) illustrates why the choice of documents matters.

| Check group | Recorded outcome |
| --- | --- |
| One familiar CV | 54 passed, including 26 replies and 28 searches |
| 19 fictional documents, tested individually | 27 passed, 34 failed, 34 awaiting review |
| Comparisons across files | 10 failed |
| **All 20 documents** | **81 passed, 44 failed, 34 awaiting review** |

The 54 CV checks are part of the 159. Every cross-file comparison failed in this run, so I held the upgrade. These results belong to the full application. The small Python tests above measure only the published rules.
