# Data

| File | Contents |
|---|---|
| `papers.yaml` | One record per paper: title, authors, year, venue, links, where it is discussed in the survey (`placements`: framework component and topic), and `in_paper`. The paper list in [`papers/README.md`](../papers/README.md) is generated from this file. |
| `references.bib` | BibTeX entries for the 240 works cited in the survey, in citation order. |
| `openalex_cv_evaluation.csv` | Yearly counts behind Fig. 1, retrieved from OpenAlex on 2026-10-15: works whose title or abstract contains "computer vision" and "evaluation", and all works containing "computer vision". The 2026 row is partial and is not plotted. |

`papers.yaml` and `references.bib` are generated from the LaTeX source with `scripts/sync_from_paper.py`. A paper's
topic follows the section and subsection of the survey that cite it, or the table that lists it (Tables I–V).
