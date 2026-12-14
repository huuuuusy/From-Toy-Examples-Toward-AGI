# Evaluation Reporting Checklist

A checklist for vision and multimodal papers, ready to paste into an appendix. It is built on the evaluation-design agenda that closes Section VII-C of *From Toy Examples Toward AGI: Evolving Evaluation and Visual Understanding in Computer Vision*, which assigns one requirement to each component of the evaluation framework, and it turns the pitfalls of Section V-G into checks.

**Usage.** Copy the sections you need. Tick each item, or mark it N/A with a one-line reason. Metric definitions and protocol details are in [`../metrics/README.md`](../metrics/README.md).

The five requirements, as stated in Section VII-C:

> (i) explicit capability decomposition with requirements such as those in Table II (Visual Capability), (ii) task families covering static, dynamic, interactive, and generative scenarios (Proxy Task), (iii) controlled environment shifts and out-of-distribution testing (Data Environment), (iv) multi-metric measurement with calibration and auditable human and automatic judging (Evaluation System), and (v) model-side declaration of pre-training data, together with failure modes, sensitivity, and cost under the same protocol (Evaluated Algorithm).

---

## 1. Visual Capability: explicit capability decomposition

> (i) explicit capability decomposition with requirements such as those in Table II

- [ ] State which of the five evaluation dimensions the claims target: perceptual consistency, semantic reasoning, temporal coherence, cross-task transferability, environmental adaptability ([Table III](../benchmarks/README.md#table-iii-five-evaluation-dimensions-of-visual-capability)).
- [ ] Map each claimed capability to the proxy task, benchmark, and metric that expose it.
- [ ] Where a claim concerns a property listed in [Table II](../benchmarks/README.md#table-ii-from-biological-and-cognitive-findings-to-evaluation-requirements), check it against the stated requirement, e.g., test representations at more than one level, score behavior while the target is invisible and after it reappears, test reliance on global shape rather than local texture, or test whether attributes and relations attach to the right object.
- [ ] Report robustness and efficiency *within* each dimension (e.g., corruption robustness under perceptual consistency, computational cost alongside accuracy), not as separate dimensions.
- [ ] When claiming broad capability, present results as a profile over the dimensions; do not infer general capability from a score on a single benchmark.
- [ ] For process-level claims, decompose the capability into observable steps before labeling or scoring them.

## 2. Proxy Task: task families covering static, dynamic, interactive, and generative scenarios

> (ii) task families covering static, dynamic, interactive, and generative scenarios

- [ ] Cover static, dynamic, interactive, and generative scenarios, or state which are out of scope and why.
- [ ] State what the task's output format leaves out: an image label ignores the other objects in the scene, a box ignores shape, an image mask ignores identity over time, and a first-frame box tells a tracker where the target is but not what it is.
- [ ] For interactive tasks, describe the simulated user or environment that responds to the model; two scores are comparable only if that responder is the same.
- [ ] For generative tasks, judge fidelity, prompt alignment, and diversity; there is no single correct output to match.
- [ ] For multimodal models, report process properties (grounding, hallucination, prompt consistency) next to aggregate accuracy.
- [ ] For video tasks, include items that appearance alone cannot solve, with single-frame (and, where relevant, subtitle-only) controls.

## 3. Data Environment: controlled environment shifts and out-of-distribution testing

> (iii) controlled environment shifts and out-of-distribution testing

- [ ] Name the dataset, version, split, and class protocol exactly (e.g., MS-COCO val2017 vs. test-dev; PASCAL-Context 59 vs. 60 classes).
- [ ] Include at least one controlled distribution shift or out-of-distribution test (e.g., ImageNet-C, natural shifts such as ImageNet-A, ImageNet-R, ImageNet-Sketch, ObjectNet, or deployment shifts as in WILDS) and report the in- vs. out-of-distribution gap; a robustness claim holds only for the shifts that were tested.
- [ ] Where a re-collected test set exists, report results on it.
- [ ] Report sliced results: by object size ($\mathrm{AP}_S$, $\mathrm{AP}_M$, $\mathrm{AP}_L$), rare vs. frequent categories (e.g., LVIS rare), or per attribute or challenge factor.
- [ ] For open-world claims, define "unseen" relative to both the training split and the pre-training data.
- [ ] State which parts of the reference labels are model-generated (e.g., densified by a tracker or annotated with model assistance) or absent by design (e.g., categories labeled exhaustively only on a subset of images), since a correct detection of an unlabeled object is scored as a false positive.

## 4. Evaluation System: multi-metric measurement with calibration and auditable judging

> (iv) multi-metric measurement with calibration and auditable human and automatic judging

- [ ] Report a second measurement beside the first rather than one score (e.g., $\mathrm{AP}_S$ beside AP@[.5:.95], a boundary measure beside mask IoU, an error breakdown beside mAP, precision–recall beside ROC/AUC, measured latency beside FLOPs; AO with SR@0.5 and SR@0.75; PQ with SQ and RQ).
- [ ] Name the exact metric variant: AP interpolation (11-point, all-point, or 101 recall points), IoU threshold set, duplicate-matching rule (VOC or COCO), PQ matching threshold, fixed-pixel or normalized precision.
- [ ] For tracking, name the protocol (OPE, TRE, SRE, OPER, or VOT restart) and, for EAO, the sequence-length range $[N_{lo},N_{hi}]$.
- [ ] Report calibration where scores are used to make decisions: expected calibration error or reliability diagrams; note that AP is unchanged by any monotone rescaling of confidences. For yes/no protocols, report response bias (e.g., the ratio of "yes" answers in POPE).
- [ ] Report uncertainty: means over several random seeds with bootstrap confidence intervals over test items; do not claim gains that fall within these intervals.
- [ ] For generative models, report decoding parameters, the number of samples per item, the aggregation rule, and, for multiple-choice items, whether options were permuted (e.g., circular evaluation); for API models, the model version and evaluation date.
- [ ] For model-based judges, report judge model and version, prompt, and rubric; report agreement with human raters and sensitivity to prompt wording and answer order; re-measure agreement whenever the judge changes or a new family of models is evaluated; disclose any training data shared between judge and evaluated model.
- [ ] For human evaluation, use double annotation and adjudication, and report inter-annotator agreement.
- [ ] Release the evaluation code and its settings.

## 5. Evaluated Algorithm: declared pre-training data, failure modes, sensitivity, and cost

> (v) model-side declaration of pre-training data, together with failure modes, sensitivity, and cost under the same protocol

- [ ] Declare the pre-training data, of the backbone as well as of the model; reading a class-disjoint test as evidence of generalization requires accounting for them.
- [ ] Describe how train–test contamination was checked, or state that it could not be checked.
- [ ] Confirm compliance with the benchmark's training rule (e.g., GOT-10k's one-shot protocol restricts tracking training to its own split) and report non-compliant results, such as zero-shot SAM 2-based trackers, as a separate series.
- [ ] Evaluate the proposed method and all baselines under the same protocol (data, split, input resolution, test-time settings), or mark each difference.
- [ ] Flag per result: test-time augmentation, ensembles, extra training data, and evaluation mode (fine-tuned, frozen-backbone probe, zero-shot).
- [ ] Report failure modes, not only scores: detection error breakdown (localization, confusion, background), tracking failures, hallucination diagnostics, and, for interactive tasks, the step at which an episode began to fail.
- [ ] Report sensitivity to prompt wording and answer order, to initialization (TRE/SRE), and to evaluation thresholds.
- [ ] Report cost under the same protocol: FLOPs, parameters, and measured latency or throughput, with hardware, batch size, numerical precision, and whether pre- and post-processing (e.g., NMS) are timed.

---

## Common pitfalls

The eight issues of Section V-G, in the order of a measurement: whether a metric tracks the intended property, how precise the estimate is, whether the test items are unseen, how far the result transfers, whether confidence can be trusted, how much a repeated run would differ, who or what does the scoring, and whether others can obtain the same number.

### Metric validity

- [ ] **Small objects under IoU.** Report $\mathrm{AP}_S$ separately. *Why:* IoU normalizes overlap by box size, so a few pixels of error cost a small object far more than a large one. Ref: [Lin et al., MS-COCO, ECCV 2014](https://doi.org/10.1007/978-3-319-10602-1_48).
- [ ] **Boundary quality.** Add a boundary-sensitive measure when boundaries matter. *Why:* mask IoU is dominated by interior pixels and barely registers boundary quality. Ref: [Cheng et al., Boundary IoU, CVPR 2021](https://doi.org/10.1109/cvpr46437.2021.01508).
- [ ] **PQ matching threshold.** Report SQ and RQ beside PQ. *Why:* the fixed matching threshold of 0.5 counts a segment just below it as both a false positive and a false negative. Ref: [Kirillov et al., Panoptic segmentation, CVPR 2019](https://doi.org/10.1109/cvpr.2019.00963).
- [ ] **One mAP hides error types.** Add an error breakdown. *Why:* a single mAP conflates localization, confusion, and background errors. Ref: [Hoiem et al., Diagnosing Error in Object Detectors, ECCV 2012](https://doi.org/10.1007/978-3-642-33712-3_25).
- [ ] **ROC/AUC under imbalance.** Add precision–recall analysis. *Why:* under class imbalance ROC/AUC can look favorable where precision–recall analysis exposes the same errors. Ref: [Davis and Goadrich, ICML 2006](https://doi.org/10.1145/1143844.1143874).
- [ ] **FLOPs vs. latency.** Report measured latency next to FLOPs and parameters. *Why:* FLOP counts ignore memory access, parallelism, and operator support and correlate weakly with measured latency; cost indicators can rank the same models in different orders. Ref: [Ma et al., ShuffleNet V2, ECCV 2018](https://doi.org/10.1007/978-3-030-01264-9_8); [Dehghani et al., The Efficiency Misnomer, ICLR 2022](https://arxiv.org/abs/2110.12894).

### Statistical uncertainty

- [ ] **Confidence intervals.** Report means over several seeds with bootstrap confidence intervals over test items. *Why:* many leaderboard gaps are smaller than the sampling error of the test set (about ±2.8 points for 1,000 items at 70% accuracy), and variance from data sampling, initialization, and hyperparameters is of the same order as typical published improvements. Ref: [Bouthillier et al., MLSys 2021](https://arxiv.org/abs/2103.03098).

### Benchmark contamination

- [ ] **Unseen test items.** Check for test items, or near-duplicates, in the training and pre-training data, and run a text-only baseline for multimodal benchmarks (or use filtered sets such as MMStar or MMMU-Pro). *Why:* under web-scale pre-training a train–test split no longer guarantees that test items are unseen, and many multimodal items have appeared in training data or need no image at all. Ref: [Chen et al., Are We on the Right Way for Evaluating Large Vision-Language Models?, NeurIPS 2024](https://doi.org/10.52202/079017-0850).
- [ ] **Reuse vs. contamination.** Distinguish the two. *Why:* re-collected ImageNet and CIFAR-10 test sets lowered accuracy but almost exactly preserved the ranking of models, pointing to harder images rather than overfitting from reuse. Ref: [Recht et al., Do ImageNet Classifiers Generalize to ImageNet?, ICML 2019](https://arxiv.org/abs/1902.10811).
- [ ] **Responses in use.** Prefer withheld test labels, training corpora de-duplicated against public benchmarks, or renewed test items. Ref: [Wiedmann et al., FineVision](https://arxiv.org/abs/2510.17269); [Hu et al., SOTVerse, IJCV 2024](https://doi.org/10.1007/s11263-023-01908-5); [Zhang et al., LMMs-Eval, Findings of NAACL 2025](https://doi.org/10.18653/v1/2025.findings-naacl.51).

### Robustness

- [ ] **Choice of shifts.** Report results under natural and deployment shifts, not only synthetic corruptions. *Why:* on ImageNet-C, relative corruption error changed little from AlexNet to ResNet, so gains in corruption error followed clean accuracy; natural shifts expose larger gaps. Ref: [Hendrycks and Dietterich, ICLR 2019](https://arxiv.org/abs/1903.12261); [Hendrycks et al., CVPR 2021](https://doi.org/10.1109/cvpr46437.2021.01501); [Hendrycks et al., ICCV 2021](https://doi.org/10.1109/iccv48922.2021.00823); [Wang et al., NeurIPS 2019](https://arxiv.org/abs/1905.13549); [Barbu et al., ObjectNet, NeurIPS 2019](https://papers.nips.cc/paper_files/paper/2019/hash/97af07a14cacba681feacf3012730892-Abstract.html); [Koh et al., WILDS, ICML 2021](https://arxiv.org/abs/2012.07421).
- [ ] **Dataset bias and shortcuts.** Test across datasets. *Why:* dataset bias and shortcut features let in-distribution scores rise without gains in robustness. Ref: [Torralba and Efros, Unbiased Look at Dataset Bias, CVPR 2011](https://doi.org/10.1109/cvpr.2011.5995347); [Geirhos et al., Shortcut learning in deep neural networks, Nat. Mach. Intell. 2020](https://doi.org/10.1038/s42256-020-00257-z).

### Calibration

- [ ] **Confidence.** Report calibration once scores are used to make decisions. *Why:* modern deep networks are often overconfident, and AP depends only on the ranking of confidences, so it cannot detect miscalibration; SA-Co therefore scores only predictions with confidence above 0.5. Ref: [Guo et al., On Calibration of Modern Neural Networks, ICML 2017](https://arxiv.org/abs/1706.04599); [Carion et al., SAM 3, ICLR 2026](https://arxiv.org/abs/2511.16719).
- [ ] **Response bias.** Report the answer distribution for yes/no items. *Why:* some models answer "yes" to most presence questions regardless of the image. Ref: [Li et al., POPE, EMNLP 2023](https://doi.org/10.18653/v1/2023.emnlp-main.20).

### Stochastic evaluation

- [ ] **One draw from a distribution.** Report decoding parameters, samples per item, the aggregation rule, and option permutations. *Why:* under MMBench's circular evaluation OpenFlamingo v2 falls from 36.7% to 2.6%, and agent success rates from a single sampled run carry decoding noise. Ref: [Liu et al., MMBench, ECCV 2024](https://doi.org/10.1007/978-3-031-72658-3_13); [Xie et al., OSWorld, NeurIPS Datasets and Benchmarks 2024](https://doi.org/10.52202/079017-1650).

### Evaluator bias

- [ ] **Judge bias.** Measure and report agreement with humans; randomize answer order and avoid self-judging. *Why:* LLM judges are sensitive to answer position, verbosity, and self-preference, and swapping the order of two answers can reverse a verdict. Ref: [Zheng et al., Judging LLM-as-a-Judge, NeurIPS Datasets and Benchmarks 2023](https://doi.org/10.52202/075280-2020); [Wang et al., Large Language Models are not Fair Evaluators, ACL 2024](https://doi.org/10.18653/v1/2024.acl-long.511).
- [ ] **Judge circularity.** Use a judge that does not share training data with the evaluated model, or disclose the overlap. *Why:* with shared training data the judge and the evaluated model are no longer independent. Ref: paper, Section V-G.
- [ ] **Narrow validation.** Re-measure agreement after the judge is updated or when a new family of models is evaluated. *Why:* reported agreement is measured narrowly, e.g., on responses from two models. Ref: [Sun et al., MMHal-Bench, Findings of ACL 2024](https://doi.org/10.18653/v1/2024.findings-acl.775); [Ghosh et al., GenEval, NeurIPS Datasets and Benchmarks 2023](https://doi.org/10.52202/075280-2270).

### Reproducibility

- [ ] **Full report.** State the data version, the evaluation code and its settings, the model version and decoding parameters, and the hardware, precision, and timing protocol. *Why:* data move or disappear, metrics differ under the same name, MLLM toolchains differ in data preparation, answer post-processing, and metric computation, and even pre-processing can move models in opposite directions. Ref: [Zhang et al., LMMs-Eval, Findings of NAACL 2025](https://doi.org/10.18653/v1/2025.findings-naacl.51).
- [ ] **TTA, ensembles, extra data.** Compare only under matched protocols and label every deviation. *Why:* these choices change accuracy independently of the model. Ref: [Shanmugam et al., Better Aggregation in Test-Time Augmentation, ICCV 2021](https://doi.org/10.1109/iccv48922.2021.00125).
- [ ] **FPS comparability.** Re-time baselines on your own hardware, or do not compare FPS across papers. *Why:* FPS depends on the GPU, batch size, numerical precision, and whether pre- and post-processing are timed. Ref: paper, Section V-G.

### Open problems

Section V-G notes that most of these pitfalls already have a known remedy. Two remain open because the remedy needs information the evaluator does not control: contamination cannot be ruled out until pre-training data are declared as part of the protocol, and for the same reason a saturated benchmark stays informative only if its items are renewed. Two more are open because a known remedy is not yet standard practice: automatic judges become auditable only when their agreement with human raters and their sensitivity to prompt wording and answer order are reported, and reported again whenever the judge changes; and uncertainty and per-condition results have to enter the leaderboards themselves.

---

## How to cite

```bibtex
@misc{zhao2026toy,
  title   = {From Toy Examples Toward {AGI}: Evolving Evaluation and Visual Understanding in Computer Vision},
  author  = {Zhao, Xin and Hu, Shiyu and Li, Yin and Wang, Yipei and Liao, Shengcai and Han, Jungong and Yin, Xu-Cheng and Ling, Haibin and Wang, Liang},
  year    = {2026},
  url     = {https://github.com/huuuuusy/From-Toy-Examples-Toward-AGI}
}
```
