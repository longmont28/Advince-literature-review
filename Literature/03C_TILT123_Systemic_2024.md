# Paper 03C — Jirovec et al. (2024)
J Exp Clin Cancer Res 43:297. [Publisher full text](https://doi.org/10.1186/s13046-024-03219-0) | [PDF](https://d-nb.info/1354320875/34) | PMID 39506856.
Verification: main HTML and PDF text reviewed, all five main figure captions and supplementary captions checked. PDF image rendering and full Table 1 cells inaccessible; supplement contents not independently audited.

## Design and overlap
Pooled first-week analysis of TUNIMO (20), TUNINTIL (17), PROTA (15); 52 treated, 45 with biological samples, 38 with evaluable viral IHC. No concurrent anticancer therapy in initial observation window; subsequent therapies differ. Median age 61, four prior systemic lines. TUNIMO overlaps Papers 03 and 03B entirely at cohort level; do not sum these sample sizes. 
Blood DNA at baseline, 1, 16, 192 h; serum proteins baseline, 16, 192 h; tissue at baseline and day 8. 

## Main table and figures
| Item | Published analysis | Critical reading / RADNET relevance |
|---|---|---|
| Table 1 | Investigator-attributed AE incidence by trial and severity; fever 11/52, lymphopenia 6/52, nausea 5/52; five patients grade >=3, no DLT | Early safety window only; full table cells pending |
| Fig 1 A–C | Sampling schema, availability by trial, biopsies by histology | Explicit modality denominators |
| Fig 2 A–C | Blood DNA detection over time, early dose association and histology stratification | Report observed DNA, not infectivity; small histology groups |
| Fig 2 D–E | Serum protein volcano plots at 16 and 192 h vs baseline by trial | Paired analysis and FDR preferable |
| Fig 2 F | Spearman dose vs post-treatment NPX in TUNIMO/TUNINTIL; only nominal significant results displayed | Post-dose abundance differs from induction; report all tests |
| Fig 3 A–C | Tissue viral IHC by trial/dose, example spleen biopsy, viral RNA counts | Direct tissue evidence distinct from circulating DNA |
| Fig 3 D–E | NanoString differential expression and GO enrichment | Exploratory nominal thresholds; measured gene universe |
| Fig 4 A–D | Immune marker frequencies by trial, serial liver biopsy example, fold changes by IHC status, biopsy site | Group-level increases not consistently significant; blood proteins cannot establish tissue infiltration |
| Fig 5 A–C | Biopsy-site detection and composite transduction indicators | Distinguish direct detection from immune changes |
| Fig 5 D | OS by day-8 direct detection status, 8 positive vs 6 negative | Selection, subsequent treatment confounding and landmark timing |

## Results and statistical details
Early DNA detected in all assessed patients; four detectable at 192 h. Dose associated with 1 h DNA (P=.0003), not at 16 h. IHC positive 7/38 (2/15 TUNIMO, 3/17 TUNINTIL, 2/6 PROTA); tissue qPCR 1/7 TUNIMO. Composite indicator 20/28 (67.86% as printed, but 20/28 calculates 71.43%; verify source denominator before citing). Composite includes immune infiltration, not direct detection. OS 280 vs 190 days, log-rank P=.0405, n=14, cutoff 1 June 2024. No overall pooled median OS/PFS established in this comparison. 
Proteomics: Target 96 Immuno-Oncology NPX (TUNIMO/TUNINTIL), Target 48 Cytokine pg/mL (PROTA); bridging normalization. Early IFNG, CXCL9/10/11 and inflammatory mediators; later CXCL10 and regulatory/adaptive signals. Dose associations with IL2/TNF and IFN-related markers are nominal and post-dose abundance based. Do not equate IL2/TNF with endogenous host response in cytokine-armed product.
Methods: Kruskal–Wallis with Dunn for Fig 2B, Mann–Whitney for proteomics and mIF, t/Mann–Whitney for tissue genes, Spearman, Mantel–Cox log-rank, GO overrepresentation (ClusterProfiler). No comprehensive FDR scheme described in main methods. Baseline NAb text mistakenly gives same threshold inequality for detected and undetected; verify supplement. All but one assessed patient developed NAbs by day 8 as reported.
Supplementary inventory: Tables 1 dose/cohort, 2 mIF antibodies, 3 late TUNIMO protein results, 4 viral transcript targets; Fig S1 liver markers and dose; Fig S2 DNA-dose and NAb trajectories/detection status; XLSX transcriptomic data. Captions reviewed, raw files pending.

## Discussion and limitations
Systemic exposure does not imply tumour-specific delivery; tissue assays depend on sampling, site and sensitivity. Different IHC markers across trials, heterogeneous cancers, available-biopsy selection, small survival subset and later TIL/pembrolizumab/local treatment limit interpretation. Composite immune change cannot prove infection. Sponsor involved in design, analysis and writing. No serial necrosis analysis or quantitative temperature–protein relationship established here.
## RADNET application
Separate blood DNA, circulating protein, CgA, CT morphology and direct tissue evidence; circulating CgA cannot establish lesion CHGA or promoter activity. Evaluate dose vs early DNA and baseline-adjusted immune response, not post-dose NPX alone. Compare early/late immune modules on compatible scales and time windows; 72 h is not equivalent to 192 h. Use patient-aware paired analyses, confidence intervals, FDR, and censoring-aware early biomarker associations. No cross-trial efficacy ranking or claims of validated predictive biomarkers.
