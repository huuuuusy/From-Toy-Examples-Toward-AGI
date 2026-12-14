# Leaderboard Data Notes

How the data behind Figs. 12–15 were collected, and where each trajectory stood when the data were last checked
(November 17, 2026). The CSVs in [`data/`](data/) are the source of truth; the generated tables are in
[README.md](README.md).

## Rule

Only results from peer-reviewed or accepted papers go on the state-of-the-art line; a value printed only in the arXiv
version of such a paper counts (FCN-8s 35.1 and ViT-Adapter-L 68.2 on PASCAL-Context, see the `note` column). A result reported only on arXiv or in a code
repository is kept in the CSV and drawn as an unconnected open circle. Values are taken mainly
from a table or the text of the original paper (the table is recorded in the `table` column); code-repository reports
and values whose primary table could not be checked are identified in the CSVs. No plotted values were taken
from Papers with Code or other secondary leaderboards.

## Search scope (through November 17, 2026)

- **Conference proceedings:** the CVPR 2026 open-access titles, the ECCV 2026 poster list (camera-ready PDFs), and the
  NeurIPS 2026 poster list were filtered by title, and the candidate papers were opened.
- **arXiv:** abstracts from January 1 to November 17, 2026 that mention LaSOT, GOT-10k, PASCAL-Context, COCO
  panoptic, COCO test-dev, ImageNet top-1, CIFAR-100, or VOC 2007, with acceptance information read from the comment
  field (e.g., AAAI 2027, WACV 2027, TPAMI).
- **Technical reports:** DINOv3 (now TMLR 2026), SAM 3 (no LaSOT or GOT-10k results), Perception Encoder
  (NeurIPS 2025).
- **Coverage limits:** submissions still under review (e.g., to ICLR 2027) were not considered; TPAMI and IJCV 2026
  issues were searched online but not issue by issue; the AAAI 2027 accepted-paper list was not yet public. Journal
  extensions of trackers may therefore be missing.

## Status by benchmark

**CIFAR-100 (Fig. 12, left).** No collected result above 96.08% (EfficientNet-L2 with SAM, ICLR 2021, released October 2020).
Results above 95% in 2026 abstracts refer to CIFAR-10, NAS-Bench, few-shot, or other settings. The closest is
DINOv3-7B, 96.0% with a frozen backbone and linear probing (TMLR 2026), which is not on the line.

**ImageNet (Fig. 12, right).** No collected fine-tuned single-model result above 93.6% (OmniVec2, CVPR 2024) since June 2024.
Recent foundation models such as DINOv3 and Perception Encoder report only frozen linear-probe accuracies of 88–89%,
which are not comparable with fine-tuned results.

**PASCAL VOC 2007 (Fig. 13, left).** No collected result above 89.3 mAP (Cascade Eff-B7 NAS-FPN with Copy-Paste, CVPR 2021,
released December 2020). Papers from 2025–2026 that use VOC 2007 are YOLO variants and incremental-detection work,
well below 89.3.

**MS-COCO test-dev detection (Fig. 13, right).** No collected test-dev result above 66.0 AP (Co-DETR, ICCV 2023). Detectors
from 2025 report val2017 only: Perception Encoder (NeurIPS 2025) and DINOv3 (TMLR 2026) reach 66.0–66.1 AP on
val2017 and are kept in the CSV as `val-only`. Group DETR v2 (64.5) remains an arXiv technical report; it is not needed
for the line because InternImage-H (65.4, CVPR 2023) appears in the same month.

**PASCAL-Context (Fig. 14, left).** The highest peer-reviewed result is 70.3 mIoU (InternImage-H, CVPR 2023).
PlainSeg-Hier (71.0) and VPNeXt (71.1) remain arXiv-only and are drawn as open circles. Peer-reviewed 60-class results
(Piecewise, ResNet-38, EncNet, DANet) form a separate series and are not joined to the 59-class line. HRNetV2-W48 (54.0) is plotted as
peer-reviewed because the same value appears in the TPAMI version. Recent papers that mention PASCAL-Context mostly use
a multi-task subset protocol that differs from this curve.

**MS-COCO panoptic (Fig. 14, right).** We found no test-dev result above 59.5 PQ (Mask DINO, CVPR 2023) reported
since June 2022. On val2017, accepted results rise only to 59.9 PQ (CVPR 2025). ViT-P (CVPR 2026) reports at most
58.2; a value of 60.0 for OneFormer with InternImage-H has no primary source and is marked `unverified`; iFAN (59.6)
is an arXiv preprint below 59.9.

**LaSOT (Fig. 15, left).** The highest peer-reviewed AUC is 77.5 (DTPTrack, CVPR 2026), 0.1 above SPMTrack (77.4,
CVPR 2025). TR-MoE (77.3, ECCV 2026), which fuses the outputs of two trackers, is added as a dominated point. Checked
and below the line, not added: TGTrack-L384 76.4 (CVPR 2026), ODONet-B384 75.1, DASTrack384 74.6, ETCTrack-B384 75.9,
SENTRY-D4S-L 76.3 (zero-shot). Higher preprints without a venue, not plotted: FeedbackTrack 79.1 (arXiv 2608.09369)
and SAM3RL 78.4 (arXiv 2610.19931).

**GOT-10k (Fig. 15, right).** Under the one-shot protocol (tracking training on the GOT-10k training split only), the
highest AO is 81.4 (ODONet, ECCV 2026; SR0.5 90.0, SR0.75 81.1), 0.4 above SPMTrack-G (81.0). ODONet has no arXiv
version and is dated by its ECCV 2026 presentation (September 2026); its code with the same numbers was public from
June 30, 2026. Zero-shot SAM 2-based trackers form a separate series that reaches 82.1 (SENTRY, ECCV 2026). Not
added because they follow neither the one-shot protocol nor the zero-shot setting: TR-MoE 81.4 (fuses SAM 2 with a
module trained on LaSOT) and TGTrack-L384 81.8 (trained on all tracking datasets); ETCTrack-B384 80.1 and DASTrack384
79.0 are below the line. Higher preprints, not plotted: FeedbackTrack 83.4 (arXiv 2608.09369; training protocol not
stated), SAM 3 zero-shot baselines of 84.5–84.7 reported by third-party preprints, and SAMURAI on SAM 3 (85.0).

## Open points

1. DINOv3: the TMLR camera-ready tables were not re-read; the 66.1 (COCO val2017) and 96.0 (CIFAR-100 linear probe)
   values come from arXiv v1, the only arXiv version.
2. ODONet and TR-MoE have no arXiv version and are dated by the ECCV 2026 presentation month; dated by the first
   public release of the numbers (code), ODONet would move to June 2026.
3. Older arXiv-only points (SSCNN and Shake-Shake on CIFAR-100; VeryDeep and FastFCN on PASCAL-Context; JSIS-Net and
   TASCNet on COCO panoptic; the SNIPER pre-training analysis on VOC 2007) are drawn as open circles; whether each has
   since been published was not checked one by one.
4. Several higher preprints listed above would move the GOT-10k and LaSOT lines if they are accepted.
