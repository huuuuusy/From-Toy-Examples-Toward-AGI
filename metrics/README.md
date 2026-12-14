# Metrics and Protocols Cheat Sheet

Companion to Section V ("Evaluation System") of *From Toy Examples Toward AGI: Evolving Evaluation and Visual Understanding in Computer Vision*.

Definitions, benchmarks, and caveats follow the paper: Sections V-A to V-D (classification, detection, segmentation, tracking), V-E (multimodal and generative models), and V-G (pitfalls). A few textbook definitions that the paper uses but does not write out are added and tagged *(std.)*. References link to the DOI, arXiv, or proceedings page of each work (from [`data/papers.yaml`](../data/papers.yaml)).

For a copy-ready reporting checklist built on the same material, see [`../checklist/README.md`](../checklist/README.md).

**Contents:** [Classification](#classification) · [Detection](#detection) · [Segmentation](#segmentation) · [Single-object tracking](#single-object-tracking) · [Multimodal and generative models](#multimodal-and-generative-models) · [Protocol differences that change numbers](#protocol-differences-that-change-numbers)

---

## Classification

Notation: confusion-matrix counts TP, FP, FN, TN over $N$ samples.

### Accuracy (ACC)

$$\mathrm{ACC}=\frac{\mathrm{TP}+\mathrm{TN}}{N}$$

- **Measures:** fraction of all samples classified correctly.
- **Benchmarks:** ImageNet and CIFAR-100 (top-1 accuracy).
- **Caveats:** uninformative when one class dominates. On ImageNet, all leaderboard points since mid-2018 use extra, often private, training data, and recent foundation models report only probe or zero-shot results; see [Protocol differences](#imagenet-extra-data-and-evaluation-mode).
- **Ref:** [Deng et al., "ImageNet: A large-scale hierarchical image database", CVPR 2009](https://doi.org/10.1109/cvpr.2009.5206848).

### Precision (P), Recall (R), F1

$$\mathrm{P}=\frac{\mathrm{TP}}{\mathrm{TP}+\mathrm{FP}},\qquad \mathrm{R}=\frac{\mathrm{TP}}{\mathrm{TP}+\mathrm{FN}},\qquad \mathrm{F1}=\frac{2\,\mathrm{P}\,\mathrm{R}}{\mathrm{P}+\mathrm{R}}$$

- **Measures:** P is how trustworthy positive predictions are; R is how many positives are found; F1 is their harmonic mean.
- **Benchmarks:** detection at a fixed IoU threshold; POPE (yes/no polling accuracy and F1).
- **Caveats:** F1 penalizes models that trade one of P or R for the other. In detection TN is undefined, so P, R, and F1 are used and accuracy is not.

### ROC curve and AUC

$$\mathrm{TPR}=\frac{\mathrm{TP}}{\mathrm{TP}+\mathrm{FN}},\qquad \mathrm{FPR}=\frac{\mathrm{FP}}{\mathrm{FP}+\mathrm{TN}},\qquad \mathrm{AUC}=\int_0^1 \mathrm{TPR}\;d\,\mathrm{FPR}\ \textit{(std.)}$$

- **Measures:** the true positive rate (recall) against the false positive rate over all decision thresholds; AUC = 1 is perfect, AUC = 0.5 is chance.
- **Benchmarks:** threshold-dependent recognition such as face verification.
- **Caveats:** most useful when the costs of FP and FN differ greatly. Under severe class imbalance ROC/AUC can look favorable where precision–recall analysis exposes the same errors.
- **Ref:** [Davis and Goadrich, "The Relationship between Precision-Recall and ROC Curves", ICML 2006](https://doi.org/10.1145/1143844.1143874).

---

## Detection

A detection is a TP if its IoU with a not-yet-matched ground-truth (GT) box of the same class exceeds $\theta$ (e.g., $\theta=0.5$ in PASCAL VOC). Unmatched or duplicate detections are FP; unmatched GT objects are FN. Matching details differ between VOC and COCO ([see below](#voc-vs-coco-duplicate-matching)).

### Intersection over Union (IoU)

$$\mathrm{IoU}(B_p,B_g)=\frac{|B_p\cap B_g|}{|B_p\cup B_g|},\qquad |\cdot| = \text{area}$$

- **Measures:** spatial overlap between predicted box $B_p$ and GT box $B_g$.
- **Benchmarks:** matching criterion for PASCAL VOC (0.5) and MS-COCO (0.50:0.95).
- **Caveats:** IoU normalizes overlap by box size, so a few pixels of error cost a small object far more than a large one, which is one reason MS-COCO reports $\mathrm{AP}_S$ separately ([see below](#coco-size-buckets)).

### Average Precision (AP) and mean AP (mAP)

Rank detections by confidence, trace the precision–recall curve $p(r)$, and take the area under the interpolated curve *(std. forms)*:

$$p_{\text{interp}}(r)=\max_{\tilde r\ge r}p(\tilde r),\qquad \mathrm{AP}_{\text{11pt}}=\frac{1}{11}\sum_{r\in\lbrace 0,0.1,\dots,1\rbrace}p_{\text{interp}}(r),\qquad \mathrm{AP}_{\text{all}}=\sum_k (r_k-r_{k-1})\,p_{\text{interp}}(r_k)$$

$$\mathrm{mAP}=\frac{1}{K}\sum_{k=1}^{K}\mathrm{AP}_k,\qquad \mathrm{AP@[.5{:}.95]}=\frac{1}{10}\sum_{\theta\in\lbrace 0.50,0.55,\dots,0.95\rbrace}\mathrm{mAP}_\theta$$

- **Measures:** ranked detection quality per class (AP), averaged over $K$ classes (mAP).
- **Benchmarks:** PASCAL VOC 2007 (mAP at IoU 0.5); MS-COCO (AP@[.5:.95], $\mathrm{AP}_{50}$, $\mathrm{AP}_{75}$, $\mathrm{AP}_{S}$, $\mathrm{AP}_{M}$, $\mathrm{AP}_{L}$); LVIS (rare-category AP, open-vocabulary splits).
- **Caveats:** the interpolation scheme and the threshold set change the number ([see below](#ap-interpolation-and-iou-thresholds)); COCO's multi-threshold AP is more stringent than single-threshold VOC evaluation and rewards localization at high IoU, the regime Cascade R-CNN was designed for. A single mAP conflates localization, confusion, and background errors.
- **Ref:** [Everingham et al., "The PASCAL visual object classes challenge: A retrospective", IJCV 2015](https://doi.org/10.1007/s11263-014-0733-5); [Lin et al., "Microsoft COCO: Common objects in context", ECCV 2014](https://doi.org/10.1007/978-3-319-10602-1_48); [Hoiem et al., "Diagnosing Error in Object Detectors", ECCV 2012](https://doi.org/10.1007/978-3-642-33712-3_25); [Cai and Vasconcelos, "Cascade R-CNN", CVPR 2018](https://doi.org/10.1109/cvpr.2018.00644).

### Frames Per Second (FPS)

$$\mathrm{FPS}=\frac{N_{\text{images}}}{T_{\text{total}}}\ \textit{(std.)}$$

- **Measures:** the number of images processed per second, timed from input pre-processing to output post-processing such as non-maximum suppression (NMS).
- **Caveats:** FPS depends on the GPU, batch size, numerical precision, and whether pre- and post-processing are timed, so FPS values from different papers are rarely comparable. State hardware, batch size, precision, and timing protocol (paper, Section V-G).

### Floating-Point Operations (FLOPs)

$$\mathrm{FLOPs}=\sum_{\ell}\mathrm{FLOPs}_\ell\quad\text{(all layers, one input image)}\ \textit{(std.)}$$

- **Measures:** the arithmetic operations needed to process one image; unlike FPS, FLOPs do not depend on the hardware.
- **Caveats:** FLOP counts ignore memory access, parallelism, and operator support and thus correlate weakly with measured latency; FLOPs, parameters, and throughput can rank the same models in different orders. Report measured latency beside FLOPs.
- **Ref:** [Ma et al., "ShuffleNet V2", ECCV 2018](https://doi.org/10.1007/978-3-030-01264-9_8); [Dehghani et al., "The Efficiency Misnomer", ICLR 2022](https://arxiv.org/abs/2110.12894).

---

## Segmentation

Notation: per-class pixel counts $\mathrm{TP}_c,\mathrm{FP}_c,\mathrm{FN}_c$ over $C$ classes, accumulated over the whole test set.

### Pixel Accuracy (PA) and mean Pixel Accuracy (mPA)

$$\mathrm{PA}=\frac{\sum_c \mathrm{TP}_c}{\sum_c(\mathrm{TP}_c+\mathrm{FN}_c)},\qquad \mathrm{mPA}=\frac{1}{C}\sum_{c=1}^{C}\frac{\mathrm{TP}_c}{\mathrm{TP}_c+\mathrm{FN}_c}\ \textit{(std.)}$$

- **Measures:** PA is the proportion of correctly labeled pixels; mPA averages class-wise accuracies to balance category influence.
- **Caveats:** PA is dominated by frequent classes (e.g., road or sky).

### Mean IoU (mIoU)

$$\mathrm{mIoU}=\frac{1}{C}\sum_{c=1}^{C}\frac{\mathrm{TP}_c}{\mathrm{TP}_c+\mathrm{FP}_c+\mathrm{FN}_c}$$

- **Measures:** class-averaged region overlap; every class contributes equally and both FP and FN pixels are penalized.
- **Benchmarks:** the standard metric of semantic segmentation; PASCAL-Context (59- or 60-class protocol, [see below](#pascal-context-59-vs-60-classes)).
- **Caveats:** less dominated by frequent classes than PA; numbers depend on the class protocol.
- **Ref:** [Mottaghi et al., "The role of context for object detection and semantic segmentation in the wild", CVPR 2014](https://doi.org/10.1109/cvpr.2014.119) (PASCAL-Context).

### Mask AP (instance segmentation)

$$\mathrm{IoU}_{\text{mask}}(M_p,M_g)=\frac{|M_p\cap M_g|}{|M_p\cup M_g|}\quad\text{(pixel counts), then AP/mAP as in detection}$$

- **Measures:** follows the detection protocol with mask IoU in place of box IoU.
- **Benchmarks:** MS-COCO, LVIS.
- **Caveats:** mask IoU is dominated by interior pixels and barely registers boundary quality, which motivated Boundary IoU.
- **Ref:** [Cheng et al., "Boundary IoU: Improving Object-Centric Image Segmentation Evaluation", CVPR 2021](https://doi.org/10.1109/cvpr46437.2021.01508).

### Panoptic Quality (PQ = SQ × RQ)

$$\mathrm{PQ}=\underbrace{\frac{\sum_{(p,g)\in\mathrm{TP}}\mathrm{IoU}(p,g)}{|\mathrm{TP}|}}_{\mathrm{SQ}}\times\underbrace{\frac{|\mathrm{TP}|}{|\mathrm{TP}|+\tfrac{1}{2}(|\mathrm{FP}|+|\mathrm{FN}|)}}_{\mathrm{RQ}}$$

- **Measures:** SQ is the region delineation accuracy of matched segments; RQ is recognition and matching success. PQ is computed for each class and then averaged over classes.
- **Matching:** a predicted and a GT segment are matched if and only if their IoU is strictly greater than 0.5; this fixed threshold guarantees a unique matching.
- **Benchmarks:** MS-COCO panoptic (test-dev and val2017, [see below](#coco-test-dev-vs-val2017)).
- **Caveats:** because of the fixed threshold, a segment just below 0.5 IoU counts as both an FP and an FN.
- **Ref:** [Kirillov et al., "Panoptic segmentation", CVPR 2019](https://doi.org/10.1109/cvpr.2019.00963).

---

## Single-object tracking

Notation: predicted box $p_t$ and GT box $g_t$ at frame $t$; frames without a visible target ($g_t=\emptyset$) are excluded; $T$ evaluated frames. Because these frames are excluded, the location of an occluded target goes unscored (paper, Table II).

### Center location error and precision plot

$$d_c=\lVert c_p-c_g\rVert_2,\qquad \mathrm{PRE}(\theta_d)=\frac{1}{T}\sum_{t=1}^{T}\mathbf{1}\left[d_c^{(t)}<\theta_d\right]$$

- **Measures:** fraction of frames whose center error is below $\theta_d$; the precision plot sweeps $\theta_d$.
- **Benchmarks:** OTB ($\theta_d=20$ px); TrackingNet and LaSOT also report *normalized precision*, where the center error is normalized by the GT box size.
- **Caveats:** a fixed pixel threshold depends on image resolution and target size.
- **Ref:** [Wu et al., "Online object tracking: A benchmark", CVPR 2013](https://doi.org/10.1109/cvpr.2013.312); [Wu et al., "Object Tracking Benchmark", TPAMI 2015](https://doi.org/10.1109/tpami.2014.2388226); [Müller et al., "TrackingNet", ECCV 2018](https://doi.org/10.1007/978-3-030-01246-5_19); [Fan et al., "LaSOT", CVPR 2019](https://doi.org/10.1109/cvpr.2019.00552).

### Success rate, success plot, and AUC

$$\mathrm{SR}(\theta_s)=\frac{1}{T}\sum_{t=1}^{T}\mathbf{1}\left[\mathrm{IoU}(p_t,g_t)>\theta_s\right],\qquad \mathrm{AUC}\approx\int_0^1\mathrm{SR}(\theta_s)\,d\theta_s\ \textit{(std.)}$$

- **Measures:** fraction of frames whose IoU exceeds $\theta_s$; the success plot sweeps $\theta_s$ and its AUC aggregates it.
- **Benchmarks:** OTB, LaSOT (AUC); GOT-10k (SR@0.5, SR@0.75).

### Average Overlap (AO)

$$\mathrm{AO}=\frac{1}{T}\sum_{t=1}^{T}\mathrm{IoU}(p_t,g_t)$$

- **Measures:** mean IoU over all frames; GOT-10k's primary metric, complemented by SR@0.5 and SR@0.75. AO approximately equals the AUC of the success plot.
- **Caveats:** valid comparisons require the official training protocol ([see below](#got-10k-one-shot-protocol-and-sam-2-based-trackers)).
- **Ref:** [Huang et al., "GOT-10k: A large high-diversity benchmark for generic object tracking in the wild", TPAMI 2021](https://doi.org/10.1109/tpami.2019.2957464).

### Robustness ($R_S=e^{-SM}$)

$$M=\frac{F}{N_f},\qquad R_S=e^{-SM}$$

- **Measures:** with $F$ re-initializations over $N_f$ frames, the failure rate is $M$; under a constant failure rate, the bounded score $R_S$ is the probability of tracking $S$ consecutive frames without failure.
- **Benchmarks:** VOT (restart-based protocol).
- **Ref:** [Kristan et al., "A novel performance evaluation methodology for single-target trackers", TPAMI 2016](https://doi.org/10.1109/tpami.2016.2516982).

### Expected Average Overlap (EAO)

```math
\Phi_{N_s}=\frac{1}{N_s}\sum_{t=1}^{N_s}\Phi_t,\qquad \Phi_t=\begin{cases}\mathrm{IoU}(p_t,g_t) & \text{before the first failure}\\ 0 & \text{afterwards}\end{cases}
```

$$\mathrm{EAO}=\hat{\Phi}=\frac{1}{N_{\mathrm{hi}}-N_{\mathrm{lo}}}\sum_{N_s=N_{\mathrm{lo}}}^{N_{\mathrm{hi}}}\hat{\Phi}_{N_s}$$

- **Measures:** robustness and overlap accuracy jointly. On each $N_s$-frame sequence the tracker is initialized once and not re-initialized after a failure; $\hat\Phi_{N_s}$ is the expectation of $\Phi_{N_s}$ over a large set of $N_s$-frame sequences, and EAO averages it over a range $[N_{\mathrm{lo}},N_{\mathrm{hi}}]$ of typical short-term sequence lengths.
- **Benchmarks:** VOT short-term challenges.
- **Caveats:** state the interval $[N_{\mathrm{lo}},N_{\mathrm{hi}}]$ and the normalization if you re-implement EAO, or use the official VOT toolkit.
- **Ref:** [Kristan et al., "The Visual Object Tracking VOT2015 Challenge Results", ICCVW 2015](https://doi.org/10.1109/iccvw.2015.79).

### Evaluation protocols

| Protocol | What happens | What it exposes | Used by |
|---|---|---|---|
| OPE | Initialize from GT in the first frame and run through the sequence without re-initialization | Continuous tracking; highly sensitive to early failures, as errors accumulate | OTB; pure OPE in GOT-10k and LaSOT |
| TRE / SRE | Start the tracker from several frames (TRE) or from perturbed initial boxes (SRE) | Dependence on initialization | OTB |
| OPER | When the average overlap within a moving window falls below a threshold, re-initialize with the GT at the next frame | Failure frequency and recovery | Extended OTB (TPAMI 2015) |
| VOT restart | Re-initialize five frames after a failure and exclude the ten frames after re-initialization from accuracy | Stability and recovery, without immediate re-failure or easy post-reset frames distorting the score | VOT ([Kristan et al., TPAMI 2016](https://doi.org/10.1109/tpami.2016.2516982)) |

Long-term tracking adds target absence: OxUvA and the VOT long-term challenge score absence prediction, and the paper's Table III lists the long-term F-score ([Lukežič et al., "Performance evaluation methodology for long-term single-object tracking", TCYB 2021](https://doi.org/10.1109/tcyb.2020.2980618)).

### Multi-object tracking (short note)

MOT is additionally evaluated with association-aware metrics that jointly assess detection, association, and identity preservation *(std. definitions)*:

$$\mathrm{MOTA}=1-\frac{\sum_t(\mathrm{FN}_t+\mathrm{FP}_t+\mathrm{IDSW}_t)}{\sum_t\mathrm{GT}_t},\qquad \mathrm{IDF1}=\frac{2\,\mathrm{IDTP}}{2\,\mathrm{IDTP}+\mathrm{IDFP}+\mathrm{IDFN}},\qquad \mathrm{HOTA}_\alpha=\sqrt{\mathrm{DetA}_\alpha\cdot\mathrm{AssA}_\alpha}$$

HOTA is averaged over localization thresholds $\alpha$. Refs: [Bernardin and Stiefelhagen, "CLEAR MOT", EURASIP JIVP 2008](https://link.springer.com/article/10.1155/2008/246309); [Ristani et al., ECCVW 2016](https://doi.org/10.1007/978-3-319-48881-3_2) (IDF1); [Luiten et al., "HOTA", IJCV 2021](https://doi.org/10.1007/s11263-020-01375-2).

---

## Multimodal and generative models

MLLM outputs are open-ended, so the paper asks evaluation to characterize task correctness, evidence alignment, and behavioral stability rather than a single aggregated score, and to report objective scores together with targeted diagnostics. The paper's Table V groups representative benchmarks by what they test, with their scoring and known limitations; a machine-readable copy is in [`benchmarks/`](../benchmarks/README.md#table-v-representative-evaluation-protocols-for-multimodal-and-generative-models).

**Objective evaluation.** Multiple-choice, yes/no, or short-answer formats allow accuracy-based comparison. MMStar and MMMU-Pro remove items that can be answered without the image; BLINK and VSI-Bench target depth, correspondence, and 3D spatial reasoning that resist verbal shortcuts; OSWorld scores agents by execution-based task success. High accuracy does not guarantee correct visual grounding.

**Hallucination benchmarks** trade scale against depth. CHAIR (generated captions) and POPE (yes/no questions with negative objects sampled at random, by frequency, or by co-occurrence) scale to large test sets but test object existence only. HallusionBench and MMHal-Bench reach attributes, relations, and visual illusions but are small and depend on a judge model; MMHal-Bench scores 96 open-ended questions with a text-only GPT-4 judge.

**Compositional benchmarks.** Winoground counts a group as correct only if all four image–caption pairings are right; humans reach 85.5% on this group score, whereas every model in the original evaluation fell below the chance level of 16.7%. ARO scales the test to more than 50,000 cases. For a generative MLLM these tests must be recast as questions or likelihood comparisons, and the score then depends on how that conversion is done.

**Generative metrics** *(std. definitions)*. With Inception features of real ($r$) and generated ($g$) images summarized by means $\mu$ and covariances $\Sigma$:

$$\mathrm{IS}=\exp\Big(\mathbb{E}_{x}\,\mathrm{KL}\big(p(y\mid x)\,\big\Vert\,p(y)\big)\Big),\qquad \mathrm{FID}=\lVert\mu_r-\mu_g\rVert_2^2+\mathrm{Tr}\Big(\Sigma_r+\Sigma_g-2\big(\Sigma_r\Sigma_g\big)^{1/2}\Big)$$

CLIPScore rescales the clipped cosine similarity between CLIP image and text embeddings, $2.5\cdot\max(\cos(E_I,E_C),0)$. The scorers are themselves vision models: FID's Inception feature space is so close to ImageNet class predictions that matching the top-class histograms of generated and real images lowers FID without improving image quality ([Kynkäänniemi et al., ICLR 2023](https://arxiv.org/abs/2203.06026)); CLIP-based alignment scores inherit the insensitivity to word order of contrastive encoders; detector-based checks such as GenEval verify objects, counts, positions, and colors but not actions or scene plausibility.

**Video–language evaluation** adds three protocol choices: the frame budget (Video-MME lets each model use the number of frames its developers recommend, from 4 to 384), whether an item needs time at all (MVBench keeps only tasks that cannot be solved from a single frame; EgoSchema uses a temporal certificate), and the answer format (temporal grounding on Charades-STA and QVHighlights is scored by temporal IoU after the moment returned as text is parsed).

**Model-based judges.** GPT-4-class judges score open-ended suites such as LLaVA-Bench and MM-Vet. MLLM-as-a-Judge finds multimodal judges reasonably aligned with humans in pairwise comparison but not in absolute scoring or batch ranking. Judges are sensitive to answer position, verbosity, and self-preference, and swapping the order of two candidate answers can reverse a verdict. Reliability improves with explicit rubrics, pairwise comparisons, multi-judge aggregation with anchor calibration, and reporting judge agreement; agreement has to be re-measured when the judge is updated or a new family of models is evaluated.

**Human evaluation** remains the reference standard for multimodal reasoning and grounding; double annotation, adjudication, and inter-annotator agreement reporting improve reproducibility.

<details>
<summary>References for this section</summary>

- MMStar: [Chen et al., "Are We on the Right Way for Evaluating Large Vision-Language Models?", NeurIPS 2024](https://doi.org/10.52202/079017-0850)
- MMMU-Pro: [Yue et al., ACL 2025](https://doi.org/10.18653/v1/2025.acl-long.736)
- BLINK: [Fu et al., ECCV 2024](https://doi.org/10.1007/978-3-031-73337-6_9)
- VSI-Bench: [Yang et al., "Thinking in Space", CVPR 2025](https://doi.org/10.1109/cvpr52734.2025.00994)
- OSWorld: [Xie et al., NeurIPS Datasets and Benchmarks 2024](https://doi.org/10.52202/079017-1650)
- CHAIR: [Rohrbach et al., "Object Hallucination in Image Captioning", EMNLP 2018](https://aclanthology.org/D18-1437/)
- POPE: [Li et al., "Evaluating object hallucination in large vision-language models", EMNLP 2023](https://doi.org/10.18653/v1/2023.emnlp-main.20)
- HallusionBench: [Guan et al., CVPR 2024](https://doi.org/10.1109/cvpr52733.2024.01363)
- MMHal-Bench: [Sun et al., Findings of ACL 2024](https://doi.org/10.18653/v1/2024.findings-acl.775)
- Winoground: [Thrush et al., CVPR 2022](https://doi.org/10.1109/cvpr52688.2022.00517)
- ARO: [Yuksekgonul et al., ICLR 2023](https://arxiv.org/abs/2210.01936)
- IS: [Salimans et al., "Improved Techniques for Training GANs", NIPS 2016](https://arxiv.org/abs/1606.03498)
- FID: [Heusel et al., "GANs trained by a two time-scale update rule converge to a local Nash equilibrium", NIPS 2017](https://arxiv.org/abs/1706.08500)
- CLIPScore: [Hessel et al., EMNLP 2021](https://doi.org/10.18653/v1/2021.emnlp-main.595)
- GenEval: [Ghosh et al., NeurIPS Datasets and Benchmarks 2023](https://doi.org/10.52202/075280-2270)
- Video-MME: [Fu et al., CVPR 2025](https://doi.org/10.1109/cvpr52734.2025.02245)
- MVBench: [Li et al., CVPR 2024](https://doi.org/10.1109/cvpr52733.2024.02095)
- EgoSchema: [Mangalam et al., NeurIPS Datasets and Benchmarks 2023](https://doi.org/10.52202/075280-2004)
- Charades-STA: [Gao et al., "TALL", ICCV 2017](https://doi.org/10.1109/iccv.2017.563)
- QVHighlights: [Lei et al., NeurIPS 2021](https://arxiv.org/abs/2107.09609)
- LLaVA-Bench: [Liu et al., "Visual instruction tuning", NeurIPS 2023](https://doi.org/10.52202/075280-1516)
- MM-Vet: [Yu et al., ICML 2024](https://arxiv.org/abs/2308.02490)
- MLLM-as-a-Judge: [Chen et al., ICML 2024](https://arxiv.org/abs/2402.04788)
- Judge bias: [Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", NeurIPS Datasets and Benchmarks 2023](https://doi.org/10.52202/075280-2020); [Wang et al., "Large Language Models are not Fair Evaluators", ACL 2024](https://doi.org/10.18653/v1/2024.acl-long.511)

</details>

---

## Protocol differences that change numbers

The same metric name can hide different protocols. Check these before putting two numbers in one table.

### AP interpolation and IoU thresholds

- **PASCAL VOC 2007:** 11-point interpolation, IoU 0.5.
- **PASCAL VOC 2010 onward:** all-point interpolation, IoU 0.5.
- **MS-COCO:** 101 recall points, averaged over ten IoU thresholds 0.50:0.05:0.95 (AP@[.5:.95]); $\mathrm{AP}_{50}$ and $\mathrm{AP}_{75}$ are reported separately.
- COCO AP@[.5:.95] is more stringent than single-threshold VOC evaluation, so "mAP" values across the two are not comparable. Name the interpolation and the threshold set.

### VOC vs. COCO duplicate matching

Predictions are processed in descending order of confidence in both protocols.

- **COCO:** each prediction is matched to the highest-IoU GT that has *not yet been matched*.
- **VOC:** each prediction is assigned to the highest-IoU GT and counted as FP if that object has already been matched.
- In both, further detections of an already-matched object are FP.

### COCO size buckets

COCO reports $\mathrm{AP}_{S}$, $\mathrm{AP}_{M}$, $\mathrm{AP}_{L}$ for small, medium, and large objects (*std.:* area $<32^2$, $32^2$ to $96^2$, and $>96^2$ pixels). Because a few pixels of error cost a small object far more IoU, report $\mathrm{AP}_{S}$ rather than relying on the overall AP.

### PASCAL-Context: 59 vs. 60 classes

PASCAL-Context mIoU is reported under two protocols: 59 classes, or 60 classes with background. In the paper's leaderboard (Fig. 14), Piecewise, ResNet-38, EncNet, and DANet use the 60-class protocol and the other entries use 59. State the class count.

### GOT-10k one-shot protocol and SAM 2-based trackers

GOT-10k separates training and test object classes, and its official one-shot protocol restricts tracking training to the GOT-10k training split; pre-trained image backbones are allowed. Under this protocol the highest peer-reviewed AO through November 2026 is 81.4 (ODONet, ECCV 2026). Trackers built on SAM 2, such as SAMURAI, are evaluated zero-shot after large-scale video segmentation pre-training on SA-V, the kind of supervision the one-shot rule excludes, so they are not comparable under this protocol; in the paper (Fig. 15) they form a separate series, which reaches 82.1 (SENTRY, ECCV 2026). Reading class-disjoint results as evidence of generalization requires accounting for the pre-training data of both backbone and tracker.
Refs: [Huang et al., TPAMI 2021](https://doi.org/10.1109/tpami.2019.2957464); [Ravi et al., "SAM 2", ICLR 2025](https://arxiv.org/abs/2408.00714); [Yang et al., "SAMURAI", TIP 2026](https://doi.org/10.1109/tip.2026.3651835); [Liu et al., "ODONet", ECCV 2026](https://doi.org/10.1007/978-3-032-37135-5_1); [Alansari et al., "SENTRY", ECCV 2026](https://doi.org/10.1007/978-3-032-37520-9_33).

### COCO test-dev vs. val2017

test-dev and val2017 are different splits (*std.:* test-dev annotations are withheld and scored by the evaluation server; val2017 annotations are public). In the paper's leaderboards, detection models released since 2025 report val2017 only, so the test-dev line ends with Co-DETR (66.0 AP, with extra pre-training data and test-time augmentation), and COCO challenge entries are not plotted. For panoptic segmentation, no collected test-dev result since 2022 exceeds Mask DINO (59.5 PQ), while the val2017 series reaches 59.9 PQ. Do not mix the two splits on one curve or in one column without marking them.
Refs: [Zong et al., "DETRs with collaborative hybrid assignments training", ICCV 2023](https://doi.org/10.1109/iccv51070.2023.00621); [Li et al., "Mask DINO", CVPR 2023](https://doi.org/10.1109/cvpr52729.2023.00297); [Kerssies et al., "Your ViT is secretly an image segmentation model", CVPR 2025](https://doi.org/10.1109/cvpr52734.2025.02356).

### ImageNet extra data and evaluation mode

All ImageNet leaderboard points since mid-2018 use extra, often private, training data; the highest fine-tuned result is 93.6% (OmniVec2, CVPR 2024); recent foundation models report only probe or zero-shot results. Report the training data and the evaluation mode (fine-tuned, frozen-backbone probe, zero-shot) next to top-1.

### Test-time augmentation, ensembles, extra data

Leaderboard entries often combine test-time augmentation, ensembles, or extra training data, which change accuracy independently of the model. Compare only under matched protocols.
Ref: [Shanmugam et al., "Better Aggregation in Test-Time Augmentation", ICCV 2021](https://doi.org/10.1109/iccv48922.2021.00125).

### Multimodal evaluation settings

- **Answer scoring:** a multiple-choice item may be scored by comparing the likelihoods of the options or by matching the generated letter; pipelines also differ in data preparation and answer post-processing. LMMs-Eval fixes one setup for all models and logs every generation ([Zhang et al., Findings of NAACL 2025](https://doi.org/10.18653/v1/2025.findings-naacl.51)).
- **Option order:** MMBench's CircularEval presents each question once per circular shift of its options and counts it as correct only if every answer is right; under this rule OpenFlamingo v2 falls from 36.7% to 2.6% ([Liu et al., ECCV 2024](https://doi.org/10.1007/978-3-031-72658-3_13)).
- **Decoding and sampling:** decoding parameters, the number of samples per item, and the aggregation rule are part of the protocol; OSWorld runs its models with temperature 1.0 and top-$p$ 0.9 ([Xie et al., NeurIPS Datasets and Benchmarks 2024](https://doi.org/10.52202/079017-1650)). For models served through an API, report the model version and the evaluation date.
- **Pre-processing:** in OSWorld, lowering the screenshot resolution hurt agents that read raw screenshots but helped one whose screenshots carried set-of-mark labels.
- **Frame budget:** for video benchmarks, report the number of frames and whether subtitles were used.

### Statistical uncertainty

Many leaderboard gaps are smaller than the sampling error of the test set: for 1,000 items and an accuracy near 70%, a binomial 95% confidence interval spans about ±2.8 points; for a rate near 50% on the 96 questions of MMHal-Bench, about ±10 points. Variance from data sampling, weight initialization, and hyperparameter choice is of the same order as typical published improvements ([Bouthillier et al., MLSys 2021](https://arxiv.org/abs/2103.03098)). Report means over several random seeds with bootstrap confidence intervals over test items.
