# Contributing

Thank you for helping keep this resource current. The pages under `papers/`, `benchmarks/`, and `leaderboards/`
are generated; please edit the data files instead.

## Suggest a paper

Open an issue with the **Add a paper** template, or edit `data/papers.yaml` directly and open a pull request:

```yaml
- key: smith2026example          # BibTeX-style key, unique
  title: Exact title of the paper
  authors: First Author, Second Author, Third Author et al.
  year: 2026
  venue: Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)
  links: {doi: https://doi.org/..., arxiv: https://arxiv.org/abs/..., code: https://github.com/...}
  topics: [Tracking]             # one of the topics listed in papers/README.md
  in_paper: false
  note: Optional one-line reason it belongs here (what it changes about evaluation)
```

We favor work that changes **how** vision models are evaluated: new benchmarks, metrics, protocols, analyses of
evaluation validity, or models whose results expose a gap in existing evaluation.

## Add or correct a leaderboard point

Edit the CSV in `leaderboards/data/`. Every row needs the source paper, venue, the table where the number appears,
and a link. Mark rows as `sota` only for results that set a new state of the art under the benchmark's standard protocol
(results from unreviewed sources are drawn as unconnected open circles whatever their status); mark the rest `dominated`,
`excluded`, `unverified`, or `val-only`, with a note explaining why.

## Before opening a pull request

```bash
python scripts/build_readme.py
```

CI runs `python scripts/build_readme.py --check` and a link checker.
