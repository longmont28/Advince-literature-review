# AdVince: non-heatmap publication figures

This branch introduces a **local-only, reproducible figure-engineering workflow** for the RADNET manuscript. It does **not** contain patient-level data, original clinical spreadsheets, raw Olink tables, or unpublished results.

## Reproducibility

1. Keep the original `advince_v7_1_final.tar.gz` in your authorized local environment.
2. Run `python Figures/plot_advinces_no_heatmap.py --archive /secure/path/advince_v7_1_final.tar.gz --out /secure/path/figures`.
3. Review the six generated figures at actual print width, cross-check all N and annotations, and retain source-table hashes.
4. An expanded companion script (`AdVince_GitHub_multiformat.py`) was produced in the analysis environment; it additionally contains 0/4/24/72-hour raw NPX kinetics, shared-scale OS mirror plots, and more detailed figure panels. The expanded script and generated PDFs are **conversation artifacts**, not stored in GitHub or embedded in this repository.

## Distinct figures, not repeated heatmaps

| Figure | Main presentation | Scientific requirement |
|---|---|---|
| F1 Clinical population | Patient swimmer, PFS tick, Ki-67/SLD dots | Show censoring, don't split KM by observed OS |
| F2 Tumour response | Target-lesion waterfall, serial best/last slopes | Use available radiological observations only |
| F3 Virology | Paired humoral response, virus DNA correlation | DNA != live infectious virus; binding != neutralization |
| F4 Safety | Temperature, transaminase dot plots, AE bars | Observation frequency and units must be stated |
| F5 Immune kinetics | Volcano, lollipop, protein paired slopes | 84 filtered of 89; per-protein familywise/FDR status |
| F6 OS-group view | Mirrored per-patient module dot plots | Retrospective visualization; avoid predictive claims |

## Important AdVince-specific rules

- Data include 12 patients; the observed-OS split of <=254 vs >254 days is **descriptive and post hoc** (6/6), not a baseline prognostic classifier. Never claim an OS KM comparison between groups defined using OS itself.
- PT11 has no C1 predose Olink sample. Never infer, interpolate, or back-fill that baseline; report actual N per assay and contrast.
- For C2–C4 kinetic averages, first aggregate repeated later cycles *within each patient*, then summarize patients. Do not treat patient-cycles as independent.
- In the archive, `00_patient_meta.csv` and `08_response_summary.csv` have different completeness for BestChangePct; the radiology waterfall uses the latter explicitly. Check denominators (currently 9 evaluable patients).
- Manual 10–12 module names are functional labels, **not claims of Reactome/KEGG pathway enrichment**.
- Keep absolute NPX and baseline-relative ΔNPX distinct. SEM bars are descriptive; for inferences use patient resampling/mixed models and the correct assay/multiplicity family.
- Necrosis is radiologic interpretation, not histologic proof. Imaging and endpoint definitions require protocol verification.
- Render → inspect → revise, preferably three iterations; do not approve based on successful code execution alone.
- Export PDF/SVG/PNG and caption containing N, unit of replication, CI/SEM definition, assay filter and missingness.

## Code inspirations directly inspected

- [Icarus Figures](https://github.com/TAO-QKV/Icarus-Figures/blob/main/examples/complex_panels.py): asymmetric GridSpec, panel hierarchy, vector export.
- [K-Dense Scientific Visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md): truthful statistical encoding, explicit missingness, provenance and output QA.
- [FigMirror](https://github.com/VILA-Lab/FigMirror): iterative Drawer/Reviewer design process.

The code in this branch is independently written rather than copied from these projects. No native agent was installed, and no private clinical records were transmitted to GitHub.
