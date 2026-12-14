# From Toy Examples Toward AGI: Evolving Evaluation and Visual Understanding in Computer Vision

Companion resources for the survey

> Xin Zhao, Shiyu Hu, Yin Li, Yipei Wang, Shengcai Liao, Jungong Han, Xu-Cheng Yin, Haibin Ling, Liang Wang.
> **From Toy Examples Toward AGI: Evolving Evaluation and Visual Understanding in Computer Vision.** 2026.

The survey examines computer vision through an evaluation lens: how evolving benchmarks and metrics have shaped
progress in image classification, object detection, semantic segmentation, and single-object tracking, and how
evaluation is changing for multimodal and generative large models. It organizes evaluation into five interconnected
components (**Visual Capability**, **Proxy Task**, **Data Environment**, **Evaluation System**, and **Evaluated
Algorithm**) and closes with an evaluation-design agenda that assigns one requirement to each component. AGI names the
direction of this trajectory: generalizing across open-world, multi-task, multimodal, and temporally extended
environments. Progress in that direction is tracked as a profile over decomposable evaluation dimensions rather than
by a single-task metric.

<p align="center"><img src="figures/png/framework.png" width="640" alt="Five interconnected components of visual evaluation"></p>

## The five-component framework

Fig. 2 of the survey. Left of the dashed line (**modeling**), a Proxy Task operationalizes the targeted Visual
Capability. Right of it (**benchmarking**), the Proxy Task specifies what the Data Environment and the Evaluation System
measure, and data, algorithm, and evaluation form an iterative loop (teal arrows). The wine line marks the feedback
through which gaps diagnosed in Evaluated Algorithms refine the definition of Visual Capability. The cycle applies to
static vision (e.g., classification, detection, segmentation) and dynamic vision (e.g., tracking). Evaluation, rather
than any single algorithm or dataset, is the unit of analysis.

| Component | Role in the framework | Survey | In this repository |
|---|---|---|---|
| **Visual Capability** | The perceptual and cognitive abilities to be assessed; findings on human vision turned into evaluation requirements and five evaluation dimensions | Sec. II; Tables II–III | [papers](papers/README.md#visual-capability-what-should-be-evaluated) · [Table II](benchmarks/README.md#table-ii-from-biological-and-cognitive-findings-to-evaluation-requirements) · [Table III](benchmarks/README.md#table-iii-five-evaluation-dimensions-of-visual-capability) · [checklist §1](checklist/README.md#1-visual-capability-explicit-capability-decomposition) |
| **Proxy Task** | Operationalizes these abilities into measurable testing scenarios (classification, detection, segmentation, tracking), the challenges under which they fail, and how far they cover the five dimensions | Sec. III | [papers](papers/README.md#proxy-task-how-capability-is-exposed) · [checklist §2](checklist/README.md#2-proxy-task-task-families-covering-static-dynamic-interactive-and-generative-scenarios) |
| **Data Environment** | The data conditions governing difficulty and generalization, and what each stage of datasets held fixed | Sec. IV; Table IV; Figs. 5–7 | [papers](papers/README.md#data-environment-where-it-is-tested) · [Table IV and Fig. 7 data](benchmarks/README.md) · [checklist §3](checklist/README.md#3-data-environment-controlled-environment-shifts-and-out-of-distribution-testing) |
| **Evaluation System** | The metrics and protocols for measurement, from the four core tasks to multimodal, generative, open-world, interactive, and process-level evaluation, and their pitfalls | Sec. V; Table V; Figs. 8–9 | [papers](papers/README.md#evaluation-system-how-it-is-measured) · [metrics cheat sheet](metrics/README.md) · [Table V](benchmarks/README.md#table-v-representative-evaluation-protocols-for-multimodal-and-generative-models) · [checklist §4](checklist/README.md#4-evaluation-system-multi-metric-measurement-with-calibration-and-auditable-judging) |
| **Evaluated Algorithm** | The systems under assessment, whose behaviors reveal capability boundaries and limitations, and how models and evaluation co-evolved | Sec. VI; Figs. 10–15 | [papers](papers/README.md#evaluated-algorithm-what-is-being-evaluated) · [leaderboards](leaderboards/README.md) · [checklist §5](checklist/README.md#5-evaluated-algorithm-declared-pre-training-data-failure-modes-sensitivity-and-cost) |

Section VII-C closes the loop with one evaluation requirement per component: (i) explicit capability decomposition
(Visual Capability), (ii) task families covering static, dynamic, interactive, and generative scenarios (Proxy Task),
(iii) controlled environment shifts and out-of-distribution testing (Data Environment), (iv) multi-metric measurement
with calibration and auditable human and automatic judging (Evaluation System), and (v) model-side declaration of
pre-training data, together with failure modes, sensitivity, and cost under the same protocol (Evaluated Algorithm).
The [reporting checklist](checklist/README.md) expands each requirement into concrete items.

**Five evaluation dimensions.** Visual Capability is decomposed into five dimensions, each exposed by particular proxy
tasks, benchmarks, and metrics, with the current status and the evaluation still missing for each in
[Table III](benchmarks/README.md#table-iii-five-evaluation-dimensions-of-visual-capability):

- **Perceptual consistency**: stable recognition and localization across scale, viewpoint, and degradation.
- **Semantic reasoning**: preserving relations and forming coherent scene interpretations.
- **Temporal coherence**: maintaining identity and stable behavior over time.
- **Cross-task transferability**: reusing one representation across tasks and label spaces.
- **Environmental adaptability**: sustaining performance under new sensors, scenes, and distributions.

The first three are motivated by findings on human vision; the last two come from deployment needs. Robustness and
efficiency are not separate dimensions; they are reported within each one.

<!-- STATS:START -->
| Papers | Benchmark tables | Leaderboard entries |
|---|---|---|
| 240 (240 cited in the survey) | 4 tables + 3 files of figure data | 146 |
<!-- STATS:END -->

## What is here

| Folder | Contents |
|---|---|
| [`papers/`](papers/README.md) | All 240 works cited in the survey, organized by framework component and topic, with DOI/arXiv links |
| [`benchmarks/`](benchmarks/README.md) | Machine-readable versions of Tables II–V and the data behind Fig. 7 (sub-competitions of PASCAL VOC, ILSVRC, and VOT/VOTS) |
| [`leaderboards/`](leaderboards/README.md) | The state-of-the-art trajectories behind Figs. 12–15, with source table, venue, extra data, and protocol notes for every point; data through November 2026 ([notes](leaderboards/NOTES.md)) |
| [`metrics/`](metrics/README.md) | Metric and protocol cheat sheet for Section V: definitions, and the protocol differences that change reported numbers |
| [`checklist/`](checklist/README.md) | An evaluation reporting checklist, one block per framework component following Section VII-C, plus the pitfalls of Section V-G |
| [`figures/`](figures/README.md) | Vector versions of the figures drawn by the authors and the scripts that generate them |
| [`data/`](data/README.md) | `papers.yaml` (paper metadata and classification), `references.bib`, and the OpenAlex counts behind Fig. 1 |

## Highlights

<p align="center"><img src="figures/png/papers.png" width="420" alt="Evaluation-related computer vision publications per year and their share"></p>

- **Evaluation is a growing share of the field.** Works whose title or abstract contains both "computer vision" and
  "evaluation" rose from around 9% of computer vision works in the 1990s to 28.5% in 2025 (OpenAlex, Fig. 1).
- **Evaluation coverage is uneven.** Perceptual consistency is approaching saturation on established in-distribution
  benchmarks, whereas the other four dimensions each still lack an established protocol for their defining property
  (Table III).
- **Final-answer scores can hide a lot.** On NExT-GQA, a strong baseline answers 69% of the questions correctly but
  only 16% correctly and with the right moment, whereas humans reach 93% and 82% (Section V-F).
- **Leaderboards come with protocol notes.** On GOT-10k, the highest peer-reviewed AO under the one-shot protocol is
  81.4 (ODONet, ECCV 2026); SAM 2-based trackers are evaluated zero-shot after large-scale video pre-training, are not
  comparable under this protocol, and form a separate series that reaches 82.1. MS-COCO detection models released
  since 2025 report val2017 only.
- **A checklist you can paste into a paper.** See [`checklist/`](checklist/README.md).

## Using and updating the data

Requirements: Python 3.9+ and `pyyaml`; for the figures, `matplotlib`, `numpy`, `fontTools`, a TeX Live installation
that provides TeX Gyre Heros, and `pdftoppm` (poppler) for the PNG previews.

```bash
python scripts/build_readme.py                      # regenerate the papers/, benchmarks/, leaderboards/ pages
python scripts/figures/plot_leaderboards.py         # regenerate Figs. 12-15 into figures/
python scripts/figures/plot_fig1.py                 # regenerate Fig. 1 from data/openalex_cv_evaluation.csv
python scripts/figures/plot_timeline_data.py        # regenerate Fig. 5
python scripts/figures/plot_timeline_method.py      # regenerate Fig. 10
sh scripts/figures/previews.sh                      # regenerate the PNG previews in figures/png/
python scripts/resolve_links.py                     # fill missing DOI/arXiv links by title lookup
python scripts/sync_from_paper.py --tex main.tex --bib main.bib   # re-sync the paper list from the LaTeX source
```

## Contributing

Suggestions for papers, benchmarks, or corrections are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).
New papers go into `data/papers.yaml` with `in_paper: false` and appear under *Community additions*.

## Citation

```bibtex
@misc{zhao2026toy,
  title   = {From Toy Examples Toward {AGI}: Evolving Evaluation and Visual Understanding in Computer Vision},
  author  = {Zhao, Xin and Hu, Shiyu and Li, Yin and Wang, Yipei and Liao, Shengcai and Han, Jungong and
             Yin, Xu-Cheng and Ling, Haibin and Wang, Liang},
  year    = {2026},
  url     = {https://github.com/huuuuusy/From-Toy-Examples-Toward-AGI}
}
```

## License

Code (`scripts/`) is released under the [MIT License](LICENSE). Data, text, and original figures are released under
[CC BY 4.0](LICENSE-DATA). Figures in the survey that reproduce dataset sample images or other photographs are not
included.
