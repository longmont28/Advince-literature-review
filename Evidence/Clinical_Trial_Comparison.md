# Clinical trial evidence matrix

This is a reading tracker, not a systematic review. NR means not yet extracted, not absent from the publication.

| Study | Virus class | Safety | Serial imaging/necrosis | OS/PFS | Vital signs | Viral DNA / antibodies | Immune profiling |
|---|---|---|---|---|---|---|---|
| Au 2007 | Adenovirus | Hepatic chemistry | Serial CT observations | NR | NR | DNA discussed; antibodies NR | Inflammation discussed |
| Reid 2002 | Adenovirus | All-cause AE table; reversible hepatic and systemic events | Figure 7 serial CT; enhancement and size | Not reported | Fever and respiratory changes; no formal temperature–protein correlation | Serial blood DNA and neutralizing activity | ELISA, nine patients; Figures 5–6 |
| TILT-123 TUNIMO | Adenovirus | No DLT; AE table | CT/PET and case necrosis | OS 124.5 d; PFS 87.5 d | Vital signs monitored; temperature analysis not verified | Blood DNA, antibodies, tissue staining | Serum proteomics and tissue IHC |
| LOAd703 LOKON001 | Adenovirus | 21 treated; one DLT; MTD not reached | Serial SLD; no verified necrosis endpoint | OS 9.3 mo activity/8.7 mo safety; PFS 5.4 mo activity | Fever 14/21 virus-attributed; quantitative temperature not verified | Hexon binding IgG; not neutralization | ELISpot and CD8 memory flow; no verified Olink |
| ONCOS-102 | Adenovirus | Fever 12/12; no DLT | RECIST/PET; no systematic necrosis | OS 8.5 mo ITT; PFS 2.9 mo | Fever coincident with cytokines, no quantitative correlation | Blood DNA, shedding and functional NAb | Serum CBA pg/mL IL6/IL8 at 0/6/24 h; IHC, ELISpot, microarray |
| Enadenotucirev EVOLVE | Adenovirus | Fever 45/61; final MTD determined | Single biopsy necrosis; no serial CT necrosis | Median OS/PFS not reported | Acute AE events per dose decrease; no formal temperature correlation | Blood DNA, binding antibodies, infectivity | IFNG/IL6/CCL2/TNF ng/L = pg/mL; repeat-dose attenuation |
| DNX-2401 | Adenovirus | Pending | Pending | Pending | Pending | Pending | Pending |
| VCN-01 | Adenovirus | Pending | Pending | Pending | Pending | Pending | Pending |
| OrienX010 | HSV-1 | Pending | Pending | Pending | Pending | Pending | Pending |

For every completed extraction, record source URL, figure/table, analysis population, timepoint, denominator, effect estimate and uncertainty. Distinguish unreported, unmeasured, null and not yet extracted. Avoid pooling overlapping clinical cohorts.

### Related translational analysis — TUNIMO 2025
Same 20 TUNIMO participants; 96 independent historical ATAP treated patients with paired blood counts. ALC/CT association and exploratory OS comparisons, serial tissue IHC/transcriptomics, serum proteins and PBMC flow. Not independent replication of the parent trial; no new safety or necrosis endpoint extraction. [Notes](../Literature/03B_TILT123_Lymphocyte_2025.md).

### Related pooled analysis — Jirovec 2024
52 treated across TUNIMO (20, overlaps Papers 03/03B), TUNINTIL (17), PROTA (15). Early safety: fever 11/52, no DLT. Blood DNA, neutralizing activity, serum proteins and tissue IHC/RNA/mIF. Direct IHC 7/38. OS by direct biopsy detection 280 vs 190 days (8 vs 6; P=.0405), subsequent therapy confounding. No serial necrosis or quantitative temperature association reported. [Notes](../Literature/03C_TILT123_Systemic_2024.md). Composite positivity percentage/denominator discrepancy flagged.

### LOKON003 — Hamid & Ekström-Rydén 2026
24 patients, LOAd703 + atezolizumab. Fever 14/24, two grade 3 DLTs, MTD not reached. RECIST ORR 4/24; OS 19.3 months/PFS 3.4 months post hoc. Serial lesion size, no verified necrosis or temperature kinetics. Hexon-binding IgG and atezolizumab ADA; viral DNA/shedding deferred. Paired tissue NanoString and Olink, only soluble PD-L1 FDR-significant among circulating proteins. Related Paper 04C overlaps cohort. [Notes](../Literature/04B_LOAd703_LOKON003_2026.md).

### LOKON003 translational follow-up — Grauers Wiktorin 2026
Same 24 participants as Paper 04B; no independent cohort. Olink 172 markers, tissue NanoString 770 genes, PBMC flow 19 baseline/14 W9. DC-like CD40 and CD8 EM phenotype changes; tissue activation/regulatory signals coexist. NK and M-MDSC frequencies unchanged. Exploratory OS by median split, k-means and Cox; none of multivariable gene/cell associations significant. No new viral DNA, necrosis, safety or vital-sign analysis. [Notes](../Literature/04C_LOAd703_Myeloid_Tcell_2026.md). Main text verified; supplements and plotted values pending.

### LOKON002 translational analysis — Wenthe 2026
41 treated (29 pancreatic), distinct registered trial from LOKON001/003; overlaps its own parent clinical publication. Olink W1/7/13/17 n=39/39/27/21; tissue paired pancreatic n=14; flow. IFN-associated plasma response and adaptive tissue signatures; OS thresholds 7.5 and 10.8 months are analysis-specific. No verified additional safety, PFS, necrosis, vital signs, viral DNA or neutralization endpoints. [Notes](../Literature/04D_LOAd703_LOKON002_2026.md). Original figures and supplements pending.

**04D full PDF audit:** 7 figures; 20 paired biopsies overall, 14 PDAC; PDAC response analysis n=25 (6 PR,12 SD,7 PD), OS biomarker groups 14/13. Figs 6–7 compare week-7 NPX and change, selected KM and univariable Cox; exploratory, post-baseline selection. Fig 4D explicitly BH adjusted. W13 Olink N discrepancy 27 vs 29. Supplements pending. RADNET reports NPX and pg/mL; calibration/QC verification required before absolute concentration comparison.

### LOKON002 parent clinical report — Hahn 2026
Same 41 patients as Wenthe 04D; do not double count. Virus-attributed fever 76%, chills 39%, fatigue 34%; ORR by dose 0%,25%,12%; first-line pancreatic subgroup ORR 35%. OS/PFS, DLT/MTD and figure/table details not verified (full text restricted). [Notes](../Literature/04E_LOAd703_LOKON002_Clinical_2026.md).

ONCOS-102 [Paper 05 notes](../Literature/05_ONCOS102_Ranki_2016.md): overlapping case reports/macrophage analyses not independent. CBA concentrations not interchangeable with Olink calibration.

**ONCOS-102 second audit:** Figure 1 serum pg/mL at 0/6/24 h; Figure 7 tissue-marker correlations with observed OS r=.71–.87, nominal P=.0003–.009. No formal temperature correlation or cycle-by-time interaction. Exact graph digitization pending; cross-platform absolute concentrations require caution.

[EVOLVE notes](../Literature/06_Enadenotucirev_EVOLVE_2019.md): 61 treated, schedule-dependent attenuation, five patients SD >12 weeks. Figure image and supplement audit pending.

### SPICE — Fakih 2023
51 treated, 47 efficacy set; distinct trial registration from EVOLVE. EnAd + PD1 blockade. Fever 25/51 all-cause TEAE; 7 DLT patients; MTD/MFD not reached. OS 16.0 mo (12.6–28.8), PFS 1.6 mo (1.6–2.9), ORR 1/47. S4 IL6/CCL2 acute pg/mL, S5 IFNG/IL12p70/IL17A persistent in two cases. Blood/tissue DNA, binding antibodies, paired tissue IHC and PBMC activation. No systematic necrosis or quantitative temperature association. [Notes](../Literature/06B_Enadenotucirev_SPICE_2023.md). Main/supplement text reviewed; graphical concentration values pending.

### DNX-2401 — Lang 2018
37 treated; A n=25 median OS 9.5 months, B n=12 median OS 13 months with surgery. No DLT; related fever 1/37. Three modified-Macdonald CRs; delayed MRI regression, selected pathology-confirmed necrosis, viral tissue protein 6/11 at day 14. Tissue IHC, in vitro DAMPs; binding anti-Ad5 titres. No quantitative circulating cytokine/temperature analysis. [Notes](../Literature/07_DNX2401_Lang_2018.md). No systematic necrosis–OS association; no RECIST equivalence.

### CAPTIVE — Nassiri 2023
49 treated, 48 combination efficacy; distinct trial from Lang 2018. No DLT; related edema 37%, serious edema 16%. ORR 5/48, primary efficacy benchmark not met; median OS 12.5 months, 12-month OS 52.7%. Two delayed CRs 15–18 months; no confirmed necrosis in new distant lesion. Six-month landmark survival analysis; tissue NanoString/IHC and binding IgG, no acute cytokine or temperature analysis. 2025 ED6a image correction noted. [Notes](../Literature/07B_DNX2401_Pembrolizumab_Nassiri_2023.md).

### VCN-01 — Garcia-Carbonero 2022
42 treated (16/12/14), single IV dose; chemotherapy combination efficacy n=22, ORR 11/22, PFS 7.22 mo, OS 13.35 mo post hoc. Fever/flu-like illness common; fatal thrombocytopenia/enterocolitis in concurrent arm. Tissue DNA 5/6 day8, E1A IHC, PH20 baseline-subtracted pg/mL n=33. IL6 6h, IFNG/CXCL10/IL10/sLAG3/IDO1 24–48h, IL18/sTIM3 day8. Delayed RECIST responses, no systematic necrosis endpoint verified. No repeated-virus evidence. [Notes](../Literature/08_VCN01_GarciaCarbonero_2022.md). Partial primary-source audit; exact cytokine concentrations and supplement pending.

### VIRAGE — Garcia-Carbonero 2026
Randomized GnP comparison, publication ITT 53/48, FAS 48/48. OS 10.6/8.6 mo ITT p=.196; FAS 10.8/8.6 p=.055. PFS 5.6/4.6 ITT, 7.0/4.6 FAS. DoR 11.2/5.4 mo. Serious virus-related events 22.6%; second-dose toxicity lower descriptively; ED2 ALT/AST grade heatmaps, ED3 DNA/NAb trajectories. No verified cytokine concentration or necrosis endpoint. Cycle4 subgroup not randomized dose comparison. [Notes](../Literature/08B_VCN01_VIRAGE_2026.md). Abstract and extended captions verified; main figure/table and SAP audit pending.

### VCN-01 intratumoral — Bazan-Peregrino 2021
8 PDAC patients, distinct NCT02045589; fever 4/8, DLT 3/8, one related fatal hemorrhage with extensive CT necrosis. Injected lesions stable/smaller in 8/8; seven progressed via distant/new lesions. Tissue DNA 6/6 post-treatment, PH20 baseline-subtracted pg/mL, reduced EUS stiffness in five plotted patients. No verified median OS/PFS or acute cytokine kinetics. [Notes](../Literature/08C_VCN01_Stroma_BazanPeregrino_2021.md). Indexed PDF text reviewed; screenshot and supplementary cells pending.

### OrienX010 — Liu 2024
HSV-1 + PD1 blockade, neoadjuvant surgery/adjuvant treatment. 30 treated, 27 resected; ORR 36.7%, pathological response 77.8%, MPR33.3%; RFS 1/2yr85.2/81.5%, EFS83/73%, OS96/90%. Combination fever22/30; ori-alone fever3/30. Olink 16 paired serum patients baseline/week6, NPX processing, no verified pg/mL. IFNG/GZMA/CXCL10/IL12 increased in both groups. No quantified CT necrosis. Main figures/tables visually audited, supplement inaccessible, reported pNR and MPR denominators inconsistent. [Notes](../Literature/09_OrienX010_Toripalimab_Liu_2024.md).

### OrienX010 monotherapy — Cui 2022
26 treated; fever19/26, no DLT, ORR5/26, PFS2.9mo, OS19.2mo. Any lesion decrease injected53/97, regional20/37, distant1/6; lesion-level not patient ORR. Transient HSV DNA, PCR not product-specific, serum binding antibody ELISA, GM-CSF pg/mL in two selected cases. Exploratory baseline NanoString and LDH Cox association. No quantified necrosis or broad acute cytokine kinetics. [Notes](../Literature/09B_OrienX010_Monotherapy_Cui_2022.md). Main and supplementary text reviewed; original images and numerical discrepancies pending.

### T-VEC OPTiM — Andtbacka 2015
ITT295/141, safety292/127. Randomized vs GM-CSF; DRR16.3/2.1%, ORR26.4/5.7%, OS23.3/18.9mo HR.79 p=.051. Fever43/9% all-cause; no related death. 42/78 responders had prior progression; TTF not PFS. No systematic necrosis or acute cytokine kinetics. 2016 lesion analysis and 2019 final OS are same cohort, not independent. [Notes](../Literature/10_TVEC_OPTiM_Andtbacka_2015.md). Original PDF text verified, screenshots failed.

### MASTERKEY-265 — Chesney 2023
Randomized double-blind 346/346, T-VEC+pembrolizumab vs placebo+pembrolizumab. PFS14.3/8.5mo HR.86 p=.13; OS HR.96 p=.74; final HR.97. ORR48.6/41.3%, DRR42.2/34.1%, descriptive. TRAE fever35.1/5.0%; four vs one related fatal events. Baseline PD-L1 IHC, no verified serial cytokine or necrosis endpoint. Phase Ib mechanistic evidence separate; no proven added survival benefit. [Notes](../Literature/10B_TVEC_MASTERKEY265_Chesney_2023.md). Safety denominator/abstract discrepancy flagged; PDF screenshot and supplement pending.

### T-VEC + pembrolizumab — Ribas 2017 phase Ib
21 treated; confirmed ORR13/21, CR7/21, OS/PFS NR; fever43%, no DLT. Week6 pre-pembro biopsy: CD8 increased8/12 injected lesions; IFNG mRNA1.63-fold p=.0004 injected, 1.41 p=.17 noninjected. PD-L1 increased8/10 injected,2/4 noninjected. Blood CD4/CD8 and PD1/TIM3 changes; no response associations survived FDR. No verified acute pg/mL or necrosis endpoint. Separate cohort from negative randomized phase III, same registration. 2018 erratum applied; images/supplement cells pending. [Notes](../Literature/10C_TVEC_Ribas_Cell_2017.md).

### T-VEC monotherapy — Malvehy 2021
NCT02366195,111 treated, ORR27.9%, DRR21.6%, OS NR, TTF8.1mo. Fever53/111. Week6 noninjected biopsy from different lesion than baseline; CD8 median2.41-fold n59; paired mIF n25, PD-L1 IHC n50 +7.86 pp. CD8 not associated with clinical endpoints; exploratory PD-L1 baseline DRR association. No verified circulating cytokines/IFNG or necrosis. [Notes](../Literature/10D_TVEC_Monotherapy_Malvehy_2021.md). Primary text reviewed, visual/supplement pending.

### OncoVEX — Kaufman 2010
11-person substudy of Senzer 2009 n50 (do not double count); PBMC n4, matched injected/noninjected lesions n2. MART1-specific IFNG ELISpot after ex vivo expansion in selected responder; MDSC functional suppression assay. Tumor Treg p=.14 and CD8 FoxP3 p=.4 despite abstract wording. No serum pg/mL or cohort survival/necrosis analysis. [Notes](../Literature/10E_TVEC_Kaufman_2010.md). PDF text verified; screenshots failed.

### AdVince — Yu 2017 (preclinical, not a clinical cohort)
Human NET cells, hepatocytes and blood ex vivo; authors report selective cytotoxicity and limited cytokine/complement induction. Fig6 MSD pg/mL; exact concentrations unverified. No clinical OS/PFS or safety estimates. Abstract and indexed excerpts only; full figure audit pending. [Notes](../Literature/11_AdVince_Preclinical_Yu_2017.md).

### NET CgA biomarker evidence (not virotherapy cohorts)
CASPAR 2024 n153/459 visits: sensitivity34.4%, specificity93.4%, AUC.73. Dam 2020 n239 rho.15. Tissue-serum CgA categorical phi.308; PPI confounding. CgA is not direct CHGA promoter activity. [Notes](../Literature/12_NET_Chromogranin_A_Clinical_Biomarkers.md). CASPAR text audit, other primary studies partial.

### Paper 12C/12D deep-read update
Han 2015 abstract verified; full text inaccessible, exact Cox HRs and liver-volume definition pending. Tian 2016 publisher full HTML/PDF text reviewed (6 figures,1 table); liver mets137 vs64.4 ng/mL p=.023; grade p=.165; IP/SSA response associations nonsignificant; tissue IHC phi .308 p=.007; OS unadjusted p=.045, no Cox model. Screenshots failed and supplement cells pending. See updated Paper12 notes.


## Paper 13 — SVV / NTX-010 (Alliance N0923)
| Design | Population | Primary result | Viral persistence | RADNET relevance |
|---|---|---|---|---|
| Randomized double-blind phase II, single IV dose | ES-SCLC, 26 active / 24 placebo | PFS 1.7 vs 1.7 months; HR 1.03, p=.92 | Day 7 detectable vs cleared OS 3.1 vs 9.9 months, exploratory p=.01 | Do not assume persistence is beneficial; assess timing, missingness and confounding; distinct virus and disease |

Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC7279615/ ; [detailed note](../Literature/13_SVV_NTX010_Alliance_N0923.md). Full-text narrative reviewed; visual figure/table audit pending. No direct cross-trial efficacy inference.


## Paper 14 — Rudin SVV phase I
30 patients, single IV dose; no DLT or RECIST CR/PR; all developed NAb within two weeks. Delayed viral peaks and one autopsy showing tumor-localized antigen support replication in selected cases, not universal selectivity. Pair with Paper 13 randomized null result. [Detailed note](../Literature/14_SVV001_PhaseI_Rudin_2011.md); [original](https://pmc.ncbi.nlm.nih.gov/articles/PMC5317273/). Visual audit pending.


## Paper 15 — Burke 2015 pediatric SVV ± CTX
Sequential nonrandomized phase I, 12 vs 6 evaluable. NAb 11/12 vs 6/6; median titers 1280 vs 3840; blood clearance 1.5 vs 1 week; no CR/PR. No consistent Treg reduction. No demonstrated CTX benefit on neutralization or clearance; confounding prevents causal inference. [Note](../Literature/15_SVV_Cyclophosphamide_Burke_2015.md); [original](https://pmc.ncbi.nlm.nih.gov/articles/PMC4376652/). Visual audit pending.


## Paper 16 — NETTER-1 (one linked randomized cohort)
231 final randomized; progressive SSTR-positive midgut NET. Primary PFS HR .18; final OS 48.0 vs 36.3 months, HR .84, p=.30. Control PFS by liver burden <25%, 25–50%, >50%: 9.1, 8.7, 5.4 months; within-arm p=.0169. Prior PRRT and burden are important contextual covariates, not proof of predictive benefit. [Note](../Literature/16_NETTER1_PRRT_Liver_Burden.md). Partial audit; no visual verification.


## Paper 17 — PROMID / CLARINET (two distinct randomized cohorts)
PROMID n85: low vs high hepatic burden OS 107.6 vs 57.5 months, HR 2.49, p=.002; crossover 38/43. CLARINET n204: 96% stable before entry, placebo median PFS 18 months, 24-month PFS 33%; active vs placebo HR .47. SD alone cannot establish RADNET efficacy. Linked follow-ups not independent cohorts. [Note](../Literature/17_PROMID_CLARINET_NET_Natural_History.md). Partial audit, no visual verification.


## Paper 18 — NET liver imaging
202-patient TACE study: RECIST/mRECIST responders associated with longer OS; 119-patient CT LETB and 51-patient MRI ETB studies found volumetric enhancement associated with OS while conventional criteria did not. 71-patient functional MRI and 267-patient TAE studies provide additional context. Retrospective, possible cohort overlap, thresholds not validated for RADNET; enhancement loss not histologic necrosis. [Detailed note](../Literature/18_NET_Liver_Imaging_Necrosis.md). Visual audit pending.


## Paper 19 — Repeat-dose immune kinetics
2026 reovirus study: two nonrandomized cohorts (n10 repeated, n9 single), no marked amplification/prolongation with consecutive doses; CXCL9/CXCL10/CCL4 transient. 2015 NK study likely overlaps n10 cohort; EVOLVE already indexed. Distinguish within-cycle dosing from between-cycle recovery. [Note](../Literature/19_Reovirus_Repeat_Dose_Immune_Kinetics.md). Partial audit, no visual verification.


## Paper 20 — 2026 TILT-123 longitudinal Olink
Melanoma TILT+TIL: Olink pre-dose/1h/16h across days 1,8,22,36,50,64; BH correction. Linked humoral study: baseline LTa associated with OS in pooled analysis (p=.0293), not consistently across individual trials; split-dose IV report shows opposite humoral survival association. Distinguish estimands and cohort overlap. [Note](../Literature/20_TILT123_Longitudinal_Olink_2026.md). Indexed original excerpts only; direct full-text access failed.


## Paper 21 — OH2 melanoma (Wang 2025)
44 patients; Olink 22 paired baseline/maximal efficacy samples. Nine baseline proteins higher in <12-month treatment group, including IFNG/CXCL9/CXCL11/IL18/VEGFR2. ANC 3.93 vs 3.16, p=.04687. Postbaseline duration grouping, variable sampling and unclear multiplicity limit inference. [Note](../Literature/21_OH2_Olink_Wang_2025.md). Visual audit pending.


## Paper 22 — CAPRA V937 + pembrolizumab
n36 melanoma, ORR47%, PFS11.9mo, OS30.9mo. Day1–29 CXCL10/CCL22 increases associated with response (nominal p=.0143/.0421); viral detection 12/17 vs 6/18, maximum levels nonsignificant; antibody levels similar. Combination and exploratory testing limit inference. [Note](../Literature/22_V937_CAPRA_Silk_2023.md). Visual audit pending.


## Papers 23–24 — Pexa-Vec
[Vascular disruption](../Literature/23_PexaVec_Vascular_Disruption.md): human endothelial infection and early MRI perfusion loss. [PHOCUS/TRAVERSE](../Literature/24_PexaVec_PHOCUS_TRAVERSE.md): randomized trials failed OS objectives despite earlier biological activity. No validated surrogate or external control.
Partial original-text audit; visual audit pending.


## Paper 25 — VSV-IFNβ-NIS
[Clinical kinetics](../Literature/25_VSV_IFNb_NIS_Clinical_Kinetics.md): 2022 n15, TCL responses 3/7, CR peak IFNβ 18213 pg/mL with NAb; 2026 endometrial n21 limited activity despite IFNβ and NAb. Transgene PD differs from host cytokines; no causal surrogate.
Partial source audit; visual audit pending.


## Paper 26 — Fever and cytokines
[Fever kinetics](../Literature/26_OV_Fever_Cytokine_Kinetics.md): ONYX-015 hepatic arterial fever >90%, in vitro temperature-dependent replication; linked VSV/VCN01 acute cytokine kinetics. No verified formal temperature-protein correlation in retrieved excerpts; patient-level matched analysis recommended.
Partial original-text audit; visual audit pending.


## Paper 27 — Adenovirus NAb and repeat dosing
[Repeat dosing](../Literature/27_Adenovirus_NAb_Repeat_Dosing.md): ONYX-015 delayed DNA despite NAb, 5/7; EVOLVE declining live-virus activity across cycles. Distinguish DNA and infectivity; linked cohorts not independent.
Partial original-text audit; visual audit pending.


## Paper 28 — Olink longitudinal methods
[Methods and estimands](../Literature/28_Olink_Longitudinal_Statistical_Methods.md): official Olink documentation supports paired/mixed models and BH; retain measured low NPX with platform-specific verification; reproduce 84-assay filter and sensitivity 89; define patient-level drift, amplification, timing and residual contrasts.
Documentation audit; proposed methods not tested on RADNET raw data.


## Paper 29 — Small-sample survival
[REMARK methods](../Literature/29_Small_Sample_Survival_REMARK.md): continuous markers, event counts, landmark for postbaseline features, exploratory univariable Cox, no optimized cutoff or validated signature.
Original guidance excerpts audited; proposed methods not executed on RADNET data.


## Paper 30 — Integrated audit and v8 addendum
[Audit](../Literature/30_Integrated_Evidence_Audit.md) | [v8 supplement](../AdVince_Claude_Prompt_v8_Addendum.md)
30 numbered topics indexed; full primary visual verification and raw-data analysis remain pending.


## Paper 31 — DART PNEN Olink (non-OV extension)
[DART notes](../Literature/31_DART_PNEN_Olink_Patel_2025.md): n19 clinical, n11 Olink, 10/11 BOR PD; PDCD1, IL10, CAIX, HMOX1 induction despite limited benefit. Supplement Fig3 exact effects pending.
Partial original-text audit; visual audit pending.


## Paper 32 — EXPLAIN SSA (2018)
[Notes](../Literature/32_EXPLAIN_SSA_KLK14_2018.md): SSA n52, CgA >70% reduction 9/52; baseline KLK14 OR36.04 CI2.85–455.43 p=.0056; abstract only, multiplicity unknown, likely overlap with EXPLAIN diagnostic cohorts.


## Paper 33 — Grönberg SI-NET Olink 2026
[Notes](../Literature/33_Gronberg_SINET_Olink_2026.md): n107,72 deaths; RTBDN grade association, stage IV sensitivity not Bonferroni significant; RTBDN/MDK/ITGAV adjusted survival associations. Cross-sectional, not treatment response; partial text audit.


## Paper 34 — Thiis-Evensen 2022
[Notes](../Literature/34_Thiis_Evensen_PanNET_SINET_Olink_2022.md): baseline n39/135/144, internal CV PanNET vs SI-NET AUC .98, sensitivity .61 for top BT with CgA; site/grade confounding, EXPLAIN overlap, no external validation.


## Paper 35 — Kjellman EXPLAIN SI-NET
[Notes](../Literature/35_Kjellman_EXPLAIN_SINET_Olink_2020.md): baseline n135/143; 12 markers including CgA AUC .99 internal CV; normal CgA sensitivity .56, no external validation. EXPLAIN overlap 32/34/35; DART CAIX and Grönberg ITGAV contextual comparisons, not independent validation.


## Paper 36 — Baseline CgA and CHGA
[Notes](../Literature/36_Baseline_CgA_CHGA_Tumour_Burden.md): PMID18547872 n344, imaging n102 rho .57, overall HR2.14 per log10 CgA; joint CgA HR4.83. Reuses Paper12 Han/Tian, not independent evidence. Prognostic not promoter activity or treatment predictive.
Partial original text audit; visual audit pending.


## Paper 37 — CABINET late-line NET OS
[Notes](../Literature/37_NET_OS_Benchmark_CABINET.md): corrected EMA OS epNET21.95 vs23.39 months; pNET37.26 vs28.65; immature OS and crossover. Context only, not external control.


## Paper 38 — Cross-platform OV protein kinetics
[Notes](../Literature/38_Cross_Platform_OV_Protein_Kinetics.md): shared IL6/IFNG/CXCL10/CCL2 induction; ASP9801 vaccinia stronger second injection, counterexample to adenovirus-specific boost; reovirus combination overlapping reports; targeted text audit only.


## Paper 39 — Antiviral vs antitumour immunity
[Notes](../Literature/39_Antiviral_vs_Antitumour_Immunity.md): TILT melanoma virus-specific ELISpot decrease trends toward longer OS (p=.0744/.0854, nonsignificant); ONCOS102 tumour-antigen responses in two patients. Previously indexed cohorts; Olink cannot establish antigen specificity.


## Paper 40 — Adenovirus prime-boost hypothesis
[Notes](../Literature/40_Adenovirus_Prime_Boost_Comparative_Evidence.md): TILT split-dose amplification, EVOLVE attenuation, vaccinia ASP9801 amplification; no evidence of adenovirus platform superiority. Distinguish residual response, innate conditioning and adaptive memory.
