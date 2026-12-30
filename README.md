# AdVince clinical literature review

Journal-club knowledge base supporting the RADNET manuscript. Public literature only; no confidential or unpublished patient-level data.

## Meta-database and website
Open [`docs/index.html`](docs/index.html) in a browser (or serve the `docs/` folder with GitHub Pages) to browse every study by patient population, disease target, virus design (backbone, entry targeting, replication control, payload), cycles and schedule, experimental design, sample collection, key findings and blood protein biomarkers, to compare studies side by side, and to read the four biology questions (oncolytic virus, AdVince, disease-derived, patient-baseline-derived).
- Data: [`data/studies.json`](data/studies.json), [`data/biomarkers.json`](data/biomarkers.json), [`data/discussion.json`](data/discussion.json). Literature only.
- Virus design and cycle fields are marked in each record as from a repository note, general knowledge or a search snippet. Treat the unmarked-source ones as leads until checked against the primary paper.
- The Discussion pipeline prompt, manuscript, patient-level analysis and the Discussion checklist are kept in a separate private repository.
- Generated synthesis: [`Discussion/Discussion_Biology_Synthesis.md`](Discussion/Discussion_Biology_Synthesis.md).
- Rebuild after any data change: `python3 scripts/build.py`, then `python3 scripts/check_public.py` before committing.

**This repository is public.** Unpublished AdVince / RADNET results are not stored here. The website has a "Load private AdVince file" button that reads a JSON file from your own computer in the browser; keep that file in `data/private/` (git-ignored) or elsewhere.

## Reading workflow
For each paper extract experimental design, analysis populations, endpoints, reported results, statistical methods, figures/tables, discussion, limitations and manuscript applications. Separate published observations from our research hypotheses.

## Reading index
| Paper | Topic | Status |
|---|---|---|
| [01 — Au et al., ONYX-015 (2007)](Literature/01_ONYX015_Au_2007.md) | Hepatic safety and serial imaging | Initial review |
| [02 — Reid et al., ONYX-015 (2002)](Literature/02_ONYX015_Reid_2002.md) | Clinical, viral and immune endpoints | Full-text reviewed |
| [03 — TILT-123 TUNIMO](Literature/03_TILT123_TUNIMO_2024.md) | Phase I clinical and immune outcomes | Main figures reviewed; PDF audit pending |
| [04 — LOAd703 LOKON001](Literature/04_LOAd703_LOKON001_2024.md) | Antiviral immunity | Main results and captions reviewed; appendix audit pending |
| 05 — ONCOS-102 | Fever and cytokines | Planned |
| 06 — Enadenotucirev EVOLVE | Repeated exposure | Planned |
| 07 — DNX-2401 | Delayed imaging changes | Planned |
| 08 — VCN-01 | Viral DNA and neutralization | Planned |
| 09 — OrienX010 | Imaging versus pathology | Planned |
| 10 — TILT-123 translational studies | Immune correlates | Planned |
| 11 — AdVince preclinical publication | Clinical rationale | Planned |
| 12 — NET and CgA literature | Prognosis and biomarkers | Planned |
| 13 — OV reviews | General context | Planned |

## Paper 01 — key takeaways
Au et al. examined hepatic tolerability in a 17-patient subset of a 35-patient clinical program. Serial pre-infusion liver chemistry and acute post-infusion measurements help distinguish cumulative changes from transient abnormalities. Serial imaging observations motivate a separate analysis of necrosis. These findings do not establish clinical efficacy for another product. Exact statistics and figure mapping remain to be verified against full text.

## Cross-study evidence
[Clinical evidence matrix](Evidence/Clinical_Trial_Comparison.md)

## Manuscript principles
- Report OS and PFS with censoring, confidence intervals and risk sets.
- Separate RECIST response from radiologically reported necrosis. Persistent necrotic appearance does not establish ongoing tumour destruction.
- Separate pre-cycle baseline changes from acute within-cycle responses and changes in response timing.
- Analyze temperature and vital signs alongside clinical adverse events and circulating inflammation.
- Circulating CgA is not a direct measure of lesion-specific CHGA expression or promoter activity.
- Viral DNA detection is not proof of infectious virus or productive replication.
- Distinguish exploratory associations from causal or predictive claims.

## Paper 02 — key takeaways
Full publisher PDF reviewed (7 figures, 2 tables). Reid et al. reported early inflammatory and later regulatory cytokine changes, an unusual severe reversible inflammatory event, and serial CT examples with early swelling and later changes in enhancement and size. Vital signs were monitored, but no cohort-level temperature–cytokine correlation or median OS/PFS was reported. The combination phase and older response criteria limit efficacy comparisons. See the detailed note for denominator discrepancies, figure-by-figure extraction and manuscript applications.

## Paper 03 — key takeaways
TUNIMO links clinical outcomes with blood counts, viral DNA, neutralization, tissue findings and proteomics. Median OS/PFS reported; post-day-78 response grouping requires bias-aware interpretation. Repeated inflammatory responses are precedent for RADNET, not proof of novelty. Direct full-text access blocked; table and supplement audit pending.

## Paper 03B — lymphocyte biomarker follow-up
[Detailed review](Literature/03B_TILT123_Lymphocyte_2025.md). Same 20 TUNIMO patients plus 96 historical ATAP patients with paired counts. Early ALC change associated with OS; tissue findings caution against equating acute blood decline with infiltration. Baseline and post-dose proteomics must be distinguished. Indexed main article reviewed; PDF and supplement audit pending.

## Paper 03C — systemic TILT-123 translational study
[Detailed notes](Literature/03C_TILT123_Systemic_2024.md). Pooled 52 patients (20 TUNIMO, 17 TUNINTIL, 15 PROTA). Direct viral IHC 7/38; composite signs and direct detection are different endpoints. OS association in 14 biopsy-evaluable patients is exploratory. TUNIMO overlaps Papers 03 and 03B. Main text and captions reviewed; table image and supplement audit pending.

## Paper 04 — key takeaways
LOKON001 arm 1 combines LOAd703 and chemotherapy in PDAC. 21 safety/18 activity evaluable; OS 9.3 months activity vs 8.7 months safety set. ELISpot and CD8 memory phenotyping provide cellular evidence, while hexon IgG is a binding assay, not neutralization. Paired Wilcoxon without multiplicity adjustment. Original figures, complete Table 1 and appendix still require audit.

## Paper 04B — LOKON003
[Detailed review](Literature/04B_LOAd703_LOKON003_2026.md). 24 PD-1 refractory melanoma patients; LOAd703 + atezolizumab. OS 19.3 months, PFS 3.4 months (post hoc). Only soluble PD-L1 survived Olink FDR correction; tissue survival-group signals nominal only. Main HTML and captions reviewed; complete table/supplement audit pending. Relevant to RADNET statistics and ELC-201 clinical precedent, not product-specific safety proof.

## Paper 04C — LOKON003 immune remodeling
[Detailed review](Literature/04C_LOAd703_Myeloid_Tcell_2026.md). Same 24 patients as Paper 04B. Tissue DC/T-cell/NK signatures and circulating CD8 effector-memory changes coexist with regulatory/myeloid signals; no multivariable survival association survived. Main HTML and six figure captions verified; PDF figures and supplement audit pending. HMP formula ambiguity and CD8–OS direction inconsistency flagged.

## Paper 04D — LOKON002 pancreatic immune remodeling
[Detailed review](Literature/04D_LOAd703_LOKON002_2026.md). 41 treated, 29 pancreatic cancer, 14 paired pancreatic biopsies. Th1-associated plasma changes, tissue adaptive signatures and exploratory survival/response associations. Separate LOKON002 trial; do not double count with its parent clinical paper. Primary indexed sections reviewed; direct full text, original figures and supplements pending.

### Paper 04D full PDF audit
Seven main figures verified from reader-supplied PDF, including Figures 6–7 response/OS, cross-modal correlations and Cox analyses. Supersedes earlier partial review. Supplements pending. RADNET has NPX and pg/mL per user; verify calibration and QC. Parent clinical article Clin Cancer Res 2026;32:3157–68 is next.

## Paper 04E — LOKON002 clinical trial
[Clinical review](Literature/04E_LOAd703_LOKON002_Clinical_2026.md). Same 41 patients as 04D. Primary abstract verified; full PDF restricted. Fever 76%, chills 39%, fatigue 34%; ORR by dose 0/25/12%. Full survival and figure/table audit pending.

## Paper 05 — ONCOS-102
[Review](Literature/05_ONCOS102_Ranki_2016.md). 12 patients; repeated serum IL6/IL8 pg/mL at 0/6/24 h; fever in all, no formal temperature correlation. OS 8.5 months ITT, PFS 2.9 months. Nine main figure captions and three tables reviewed from HTML/PDF text; original graph image audit pending.

**Paper 05 second audit:** Reopened original 18-page PDF text; verified Figure 1 concentration units and Figure 7 correlation ranges. Original graph screenshots remain inaccessible, so exact IL6/IL8 plot values and marker-specific correlation mapping remain pending.

## Paper 06 — EVOLVE
[Review](Literature/06_Enadenotucirev_EVOLVE_2019.md). 61 treated; acute IFNG/IL6/CCL2/TNF attenuation on repeat exposure, interval-dependent recovery for some proteins; fever 45/61. Five figures and two tables reviewed in text, images and supplements pending. No reported median OS/PFS. Important counterpoint to repeated-response amplification.

## Paper 06B — SPICE
[Review](Literature/06B_Enadenotucirev_SPICE_2023.md). 51 treated, 47 efficacy set; OS 16.0 months, PFS 1.6 months, ORR 2.1%. Supplement S4 acute IL6/MCP1 pg/mL, S5 persistent Th1 increases in two cases. Four main figures, three tables, five supplement figures reviewed from text; screenshot audit pending. Distinct trial from EVOLVE.

## Paper 07 — DNX-2401
[Review](Literature/07_DNX2401_Lang_2018.md). 37 treated; 25 treatment-only, 12 surgical cohort. Three protocol-defined CRs with delayed regression and >3-year PFS; tissue viral staining 6/11. Selected pathology-confirmed necrosis cases. Main PDF text, three figures and two tables reviewed; screenshots and supplement pending.

## Paper 07B — CAPTIVE / KEYNOTE-192
[Review](Literature/07B_DNX2401_Pembrolizumab_Nassiri_2023.md). 49 safety/48 efficacy; ORR 10.4% primary efficacy endpoint not met; OS 12.5 months, 12-month OS 52.7%. Delayed CR at 15–18 months; six-month landmark analysis. Corrected ED Fig 6a in 2025. Main HTML and captions reviewed, PDF/table/supplement audit pending.

## Paper 08 — VCN-01 intravenous phase I
[Review](Literature/08_VCN01_GarciaCarbonero_2022.md). 42 treated, single viral administration; pooled PDAC ORR 50% in 22 evaluable, OS 13.35 mo, PFS 7.22 mo. PH20 pg/mL and distinct early/late immune kinetics. Indexed primary text reviewed; full PDF, plots and supplement pending.

## Paper 08B — VIRAGE randomized phase IIb
[Review](Literature/08B_VCN01_VIRAGE_2026.md). ITT OS HR .69 p=.196; FAS OS HR .57 p=.055 (authors report endpoint met; phase II alpha .10). PFS and DoR improved. Repeat-dose and liver safety observations, postrandomization selection caveats. Full text/figures/SAP audit pending.

## Paper 08C — VCN-01 stromal disruption
[Review](Literature/08C_VCN01_Stroma_BazanPeregrino_2021.md). Eight patients; local lesion control despite distant progression; fatal hemorrhage associated with extensive necrosis; PH20 and elastography. Six main figure descriptions reviewed; screenshot and supplement audit pending.

## Paper 09 — OrienX010 + toripalimab
[Review](Literature/09_OrienX010_Toripalimab_Liu_2024.md). 30 treated, 27 surgery, ORR 11/30, pathological response 21/27, MPR 9/27. Olink paired serum n16 at baseline/week6, IFNG/GZMA/CXCL10/IL12 increased in both groups. All 4 main figures and 3 tables visually audited; supplement inaccessible; multiple denominator discrepancies flagged.

## Paper 09B — OrienX010 monotherapy
[Review](Literature/09B_OrienX010_Monotherapy_Cui_2022.md). 26 patients; ORR19.2%, PFS2.9mo, OS19.2mo; injected/regional/distant lesion responses distinguished; selected GM-CSF ELISA pg/mL cases. Main and supplement PDF text/figure descriptions retrieved; screenshot audit pending.

## Paper 10 — T-VEC OPTiM
[Review](Literature/10_TVEC_OPTiM_Andtbacka_2015.md). Randomized phase III, ITT 436; DRR16.3% vs2.1%, OS23.3 vs18.9mo p=.051. Delayed response, distinct lesion-level 2016 and final 2019 same-cohort reports. Main/appendix PDF text reviewed; visual audit pending.

## Paper 10B — MASTERKEY-265
[Review](Literature/10B_TVEC_MASTERKEY265_Chesney_2023.md). Randomized 692; PFS HR .86 p=.13, OS HR .96 p=.74; both primary endpoints not met, stopped for futility. ORR/DRR descriptive; phase Ib immune activation not proof of added benefit. PDF text and main figure descriptions reviewed; visual and supplement audit pending.

## Paper 10C — Ribas Cell 2017
[Review](Literature/10C_TVEC_Ribas_Cell_2017.md). 21 patients; confirmed ORR62%, virus-only run-in paired biopsy, CD8/IFNG/PD-L1 tissue changes, no blood-response associations after FDR. 2018 correction to Fig2/S3. Accepted manuscript and all figure legends reviewed; images and supplementary table cells pending.

## Paper 10D — Malvehy 2021 T-VEC monotherapy
[Review](Literature/10D_TVEC_Monotherapy_Malvehy_2021.md). 111 treated, noninjected lesion CD8 median2.41-fold increase, no clear clinical association. PD-L1 and checkpoint-positive CTL increase. Distinct trial; 2018 abstract same cohort. HTML/PDF text reviewed, screenshot and supplement unavailable.

## Paper 10E — Kaufman 2010
[Review](Literature/10E_TVEC_Kaufman_2010.md). 11-person substudy of Senzer phase II n50, PBMC n4, matched lesions n2. Selected MART1-specific functional responses; Treg/Ts group comparisons nonsignificant. Six figure captions/text reviewed, visual audit pending.

## Paper 11 — AdVince preclinical evaluation
[Review](Literature/11_AdVince_Preclinical_Yu_2017.md). Product-specific human-derived ex vivo evidence, not clinical trial. Fig6 MSD pg/mL blood-loop assay; full text/images and 73-fold direction pending verification.

## Paper 12 — NET circulating chromogranin A
[Review](Literature/12_NET_Chromogranin_A_Clinical_Biomarkers.md). CASPAR prospective n153, sensitivity34.4%, specificity93.4%; Dam n239 weak correlation; liver burden, tissue IHC and PPI studies. CASPAR PDF text reviewed; other full texts and visual audits pending.


### Paper 13 — SVV / NTX-010 randomized counterevidence
- [Alliance N0923](Literature/13_SVV_NTX010_Alliance_N0923.md): negative randomized phase II; viral persistence associated with worse outcomes in exploratory analyses. Original text reviewed; visual figure/table audit pending. Relevant to v7.1 viral kinetics and negative-evidence audit.


### Paper 14 — SVV phase I
- [Rudin 2011](Literature/14_SVV001_PhaseI_Rudin_2011.md): replication evidence, neutralization and no RECIST objective responses. Full-text narrative reviewed; visual audit pending.


### Paper 15 — SVV + cyclophosphamide
- [Burke 2015](Literature/15_SVV_Cyclophosphamide_Burke_2015.md): no demonstrated suppression of neutralization or delayed clearance; sequential small cohorts. Visual audit pending.


### Paper 16 — NETTER-1 linked reports
- [PRRT, liver burden and final OS](Literature/16_NETTER1_PRRT_Liver_Burden.md). One cohort; disease context, not external control. Partial primary-source audit.


### Paper 17 — PROMID / CLARINET
- [NET natural history and stability](Literature/17_PROMID_CLARINET_NET_Natural_History.md): placebo PFS, liver burden and pretreatment growth; partial source audit.


### Paper 18 — NET liver imaging
- [Five studies of size and enhancement](Literature/18_NET_Liver_Imaging_Necrosis.md): complementary imaging metrics, conflicting survival associations and radiology QC. Partial source audit.


### Paper 19 — Repeat-dose immune kinetics
- [Reovirus and refractory period](Literature/19_Reovirus_Repeat_Dose_Immune_Kinetics.md): 2026 comparative cohort, overlapping 2015 NK study, EVOLVE context. Partial source audit.


### Paper 20 — TILT-123 longitudinal Olink (2026)
- [Longitudinal proteomics and humoral immunity](Literature/20_TILT123_Longitudinal_Olink_2026.md): close RADNET comparator; original indexed excerpts only, full audit pending.


### Paper 21 — OH2 Olink biomarkers
- [Wang 2025](Literature/21_OH2_Olink_Wang_2025.md): baseline inflammation associated with shorter treatment duration; partial source audit.


### Paper 22 — V937 CAPRA
- [Silk 2023](Literature/22_V937_CAPRA_Silk_2023.md): CXCL10/CCL22 changes, viral exposure and response; partial figure audit.


## Papers 23–24 — Pexa-Vec
[Vascular disruption](Literature/23_PexaVec_Vascular_Disruption.md); [PHOCUS/TRAVERSE](Literature/24_PexaVec_PHOCUS_TRAVERSE.md).
Partial original-text audit; visual audit pending.


## Paper 25 — VSV-IFNβ-NIS
[Clinical kinetics](Literature/25_VSV_IFNb_NIS_Clinical_Kinetics.md)
Partial source audit; visual audit pending.


## Paper 26 — Fever and cytokines
[Fever kinetics](Literature/26_OV_Fever_Cytokine_Kinetics.md)
Partial original-text audit; visual audit pending.


## Paper 27 — Adenovirus NAb and repeat dosing
[Repeat dosing](Literature/27_Adenovirus_NAb_Repeat_Dosing.md)
Partial original-text audit; visual audit pending.


## Paper 28 — Olink longitudinal methods
[Methods and estimands](Literature/28_Olink_Longitudinal_Statistical_Methods.md)
Documentation audit; proposed methods not tested on RADNET raw data.


## Paper 29 — Small-sample survival
[REMARK methods](Literature/29_Small_Sample_Survival_REMARK.md)
Original guidance excerpts audited; proposed methods not executed on RADNET data.


## Paper 30 — Integrated audit and v8 addendum
[Audit](Literature/30_Integrated_Evidence_Audit.md) | [v8 supplement](AdVince_Claude_Prompt_v8_Addendum.md)
30 numbered topics indexed; full primary visual verification and raw-data analysis remain pending.


## Paper 31 — DART PNEN Olink (non-OV extension)
[DART notes](Literature/31_DART_PNEN_Olink_Patel_2025.md)
Partial original-text audit; visual audit pending.


## Paper 32 — EXPLAIN SSA (2018)
[Notes](Literature/32_EXPLAIN_SSA_KLK14_2018.md)


## Paper 33 — Grönberg SI-NET Olink 2026
[Notes](Literature/33_Gronberg_SINET_Olink_2026.md)


## Paper 34 — Thiis-Evensen 2022
[Notes](Literature/34_Thiis_Evensen_PanNET_SINET_Olink_2022.md)


## Paper 35 — Kjellman EXPLAIN SI-NET
[Notes](Literature/35_Kjellman_EXPLAIN_SINET_Olink_2020.md)


## Paper 36 — Baseline CgA and CHGA
[Notes](Literature/36_Baseline_CgA_CHGA_Tumour_Burden.md)
Partial original text audit; visual audit pending.


## Paper 37 — CABINET late-line NET OS
[Notes](Literature/37_NET_OS_Benchmark_CABINET.md)


## Paper 38 — Cross-platform OV protein kinetics
[Notes](Literature/38_Cross_Platform_OV_Protein_Kinetics.md)


## Paper 39 — Antiviral vs antitumour immunity
[Notes](Literature/39_Antiviral_vs_Antitumour_Immunity.md)


## Paper 40 — Adenovirus prime-boost hypothesis
[Notes](Literature/40_Adenovirus_Prime_Boost_Comparative_Evidence.md)

## Product profiles and reviews (added 30 Dec 2026)

- `data/products.json`: one profile per virus product (29), with stage reached (preclinical to approved), year range, platform, payload, timeline and linked articles. Every article carries a reading status; items from 2025-2026 searches are snippet, abstract or secondary-source level and marked as such.
- `data/reviews.json`: recent neuroendocrine and oncolytic-virus reviews and the suggested discussion gaps.
- `python3 scripts/build.py` checks that product study ids and article keys exist, and also writes `Evidence/OV_Product_Profiles.md`.
- Run `python3 scripts/check_public.py` before any commit.
