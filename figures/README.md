# Figures

Figures from the survey that were drawn by the authors, as vector PDFs with PNG previews in [`png/`](png/).
Figs. 3, 4, and 6, which show images and frames from third-party datasets, are not included.

| File | Figure in the survey | Source |
|---|---|---|
| `papers.pdf` | Fig. 1: growth of evaluation-related computer vision publications (1985–2025) | `scripts/figures/plot_fig1.py` + `data/openalex_cv_evaluation.csv` |
| `framework.pdf` | Fig. 2: five interconnected components of visual evaluation | drawn by the authors |
| `timeline-data.pdf` | Fig. 5: roadmap of computer vision datasets | `scripts/figures/plot_timeline_data.py` |
| `challenges-timeline.pdf` | Fig. 7: sub-competitions of PASCAL VOC, ILSVRC, and VOT/VOTS | drawn by the authors; data in [`benchmarks/`](../benchmarks/README.md) |
| `mechanisms.pdf` | Fig. 8: representative evaluation mechanisms for object tracking in OTB (OPE and OPER) | drawn by the authors |
| `emerging.pdf` | Fig. 9: emerging evaluation settings read through the five components | drawn by the authors |
| `timeline-method.pdf` | Fig. 10: roadmap of computer vision algorithms across three eras | `scripts/figures/plot_timeline_method.py` |
| `coevolution.pdf` | Fig. 11: co-evolution of evaluation and models | drawn by the authors |
| `cls-result.pdf` | Fig. 12: image classification on CIFAR-100 (left) and ImageNet (right) | `scripts/figures/plot_leaderboards.py` |
| `det-result.pdf` | Fig. 13: object detection on PASCAL VOC 2007 (left) and MS-COCO test-dev (right) | `scripts/figures/plot_leaderboards.py` |
| `seg-result.pdf` | Fig. 14: segmentation on PASCAL-Context (left) and MS-COCO panoptic (right) | `scripts/figures/plot_leaderboards.py` |
| `sot-result.pdf` | Fig. 15: visual object tracking on LaSOT (left) and GOT-10k (right) | `scripts/figures/plot_leaderboards.py` |

In Figs. 12–15 the line joins state-of-the-art results from peer-reviewed papers; filled gray points are other
models; unconnected open circles are results from unreviewed sources. Fig. 14 (left) adds the PASCAL-Context
60-class series (purple dashed line, open triangles), Fig. 14 (right) the MS-COCO val2017 series (slate dashed line, open squares), and Fig. 15 (right) the zero-shot SAM 2-based trackers on
GOT-10k (ochre dashed line, diamonds). The data and conventions are in [`leaderboards/`](../leaderboards/README.md).

Regenerate the PNG previews with `sh scripts/figures/previews.sh`. Figure numbers refer to the current manuscript and
may change in the published version.
