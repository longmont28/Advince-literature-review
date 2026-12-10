#!/usr/bin/env python3
"""Public-data-free AdVince non-heatmap figure core.

Required input is a LOCAL, authorized advince_v7_1_final.tar.gz.
Source: 00_patient_meta, 08_response_summary, 11_master_patient_matrix,
03_priming_features_patient_assay, 03_protein_priming_timeshift_summary,
09_antibody_change, 10_vital_sign_extremes, 10_ae_by_preferred_term.
No synthetic patients, imputation, external data transfer, or upload.
This is the compact GitHub reproducibility core; the expanded figure generator
(including within-cycle 0/4/24/72h NPX kinetics) is distributed as a separate
full source artifact in the associated analysis conversation.

Inspired by independently reviewed GitHub source:
TAO-QKV/Icarus-Figures examples/complex_panels.py (asymmetric composition);
K-Dense-AI/scientific-agent-skills scientific-visualization (provenance/NA);
VILA-Lab/FigMirror (iterative visual QA concept). No native agents invoked.
"""
import argparse, io, pathlib, tarfile, hashlib, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D

parser=argparse.ArgumentParser()
parser.add_argument("--archive",required=True)
parser.add_argument("--out",required=True)
args=parser.parse_args()
out=pathlib.Path(args.out);out.mkdir(exist_ok=True,parents=True)
arc=pathlib.Path(args.archive)
tf=tarfile.open(arc,"r:gz")
files=tf.getnames()
def read(name):
    matches=[p for p in files if p.endswith("/"+name+".csv")]
    if len(matches)!=1:raise RuntimeError("Missing or duplicate: "+name)
    return pd.read_csv(io.BytesIO(tf.extractfile(matches[0]).read()))
meta=read("00_patient_meta").sort_values("OS_days")
response=read("08_response_summary")
master=read("11_master_patient_matrix")
features=read("03_priming_features_patient_assay")
proteins=read("03_protein_priming_timeshift_summary")
antibody=read("09_antibody_change")
vitals=read("10_vital_sign_extremes")
adverse=read("10_ae_by_preferred_term")
low=set(meta.loc[meta.OS_days<=254,"Patient"])
high=set(meta.Patient)-low
assert len(low)==len(high)==6 and proteins.Assay.nunique()==84
blue="#155A9E";pink="#D43F82";gold="#C58D40";grey="#78858F"
c=lambda patient:blue if patient in low else pink
plt.rcParams.update(dict(font.family="DejaVu Sans",font.size=7,
    axes.spines.top=False,axes.spines.right=False,axes.linewidth=.65,
    pdf.fonttype=42,svg.fonttype="none"))
def page():
    fig=plt.figure(figsize=(7.1,9.3),facecolor="white")
    return fig,fig.add_gridspec(12,12,left=.12,right=.96,top=.95,
                              bottom=.08,hspace=1.5,wspace=1.35)
def head(ax,letter,title):
    ax.set_title(letter+"  "+title,loc="left",fontweight="bold",fontsize=9,pad=7)
def points(ax,data,col,scale=1):
    for i,grp in enumerate((low,high)):
        d=data[data.Patient.isin(grp)][col].dropna()*scale
        ax.scatter(np.linspace(i-.09,i+.09,len(d)),d,s=22,
                   color=[blue,pink][i],zorder=3)
        if len(d):ax.plot([i-.2,i+.2],[d.median()]*2,color="#263238")
    ax.set_xlim(-.4,1.4);ax.set_xticks([0,1],["OS low","OS high"])
def save(fig,index,caption,pdf):
    fig.text(.10,.024,caption,fontsize=6,color=grey)
    stem=out/("AdVince_GitHub_core_F%d"%index)
    fig.savefig(str(stem)+".pdf")
    fig.savefig(str(stem)+".svg")
    fig.savefig(str(stem)+".png",dpi=450)
    pdf.savefig(fig);plt.close(fig)

with PdfPages(out/"AdVince_GitHub_core_ALL.pdf") as pdf:
    # Figure 1: clinical swimmer + three raw-dot comparisons
    fig,gs=page()
    ax=fig.add_subplot(gs[:7,:]);head(ax,"A","Observed OS and PFS: individual patients")
    for n,r in enumerate(meta.itertuples()):
        y=len(meta)-1-n
        ax.barh(y,r.OS_days,color=c(r.Patient),height=.52)
        ax.plot([r.PFS_days]*2,[y-.27,y+.27],color="#263238",lw=1)
        ax.scatter(r.OS_days,y,color="#263238",
                   marker=">" if r.OS_event==0 else "|",s=30)
        ax.text(-15,y,r.Patient,ha="right",va="center",fontsize=7)
    ax.set_yticks([]);ax.set_xlim(0,meta.OS_days.max()*1.08)
    ax.set_xlabel("Observed follow-up (days)");ax.grid(axis="x",alpha=.12)
    for i,(column,label,scale) in enumerate([
        ("Ki67","Ki-67 (%)",100),("BaselineSLD","Baseline SLD (mm)",1),
        ("NCycles","Number of cycles",1)]):
        ax=fig.add_subplot(gs[8:12,i*4:(i+1)*4])
        head(ax,chr(66+i),label);points(ax,meta,column,scale)
        ax.set_ylabel(label)
    save(fig,1,"Low/high groups defined after observing OS; never use as survival predictors.",pdf)

    # Figure 2: radiology waterfall and within-patient best/last slopes
    fig,gs=page();d=response.dropna(subset=["BestChangePct"]).sort_values("BestChangePct")
    ax=fig.add_subplot(gs[:6,:]);head(ax,"A","Best documented change in target lesions")
    ax.bar(range(len(d)),d.BestChangePct,color=[c(p) for p in d.Patient])
    ax.axhline(20,color="#AF6464",ls="--",lw=.8)
    ax.axhline(-30,color="#55887B",ls="--",lw=.8)
    ax.set_xticks(range(len(d)),d.Patient);ax.set_ylabel("Best SLD change (%)")
    ax=fig.add_subplot(gs[7:12,:]);head(ax,"B","Best versus last documented response")
    for r in d.itertuples():
        if not np.isfinite(r.LastChangePct):continue
        ax.plot([0,1],[r.BestChangePct,r.LastChangePct],color=c(r.Patient),alpha=.65)
        ax.scatter([0,1],[r.BestChangePct,r.LastChangePct],color=c(r.Patient),s=18)
    ax.set_xlim(-.25,1.25);ax.set_xticks([0,1],["Best","Last"])
    ax.set_ylabel("Target-lesion SLD change (%)")
    save(fig,2,"Missing imaging is excluded, never replaced with zero. RECIST and necrosis are distinct.",pdf)

    # Figure 3: virology/antibody with paired patient trajectories
    fig,gs=page();dil=antibody.Dilution.value_counts().index[0]
    d=antibody[antibody.Dilution==dil]
    ax=fig.add_subplot(gs[:7,:7]);head(ax,"A","Antibody changes")
    for r in d.itertuples():
        if pd.notna(r.C1) and pd.notna(r.last):
            ax.plot([0,1],[r.C1,r.last],color=c(r.Patient),alpha=.7)
            ax.scatter([0,1],[r.C1,r.last],s=19,color=c(r.Patient))
    ax.set_xticks([0,1],["C1","Last"]);ax.set_xlim(-.25,1.25)
    ax.set_ylabel("Antibody assay signal")
    ax=fig.add_subplot(gs[:7,8:]);head(ax,"B","Antibody rise and OS")
    points(ax,master,"Ab_rise");ax.set_ylabel("Source-scale change")
    ax=fig.add_subplot(gs[8:12,:]);head(ax,"C","Virus DNA vs humoral response")
    for r in master.dropna(subset=["Shed_peak_log","Ab_rise"]).itertuples():
        ax.scatter(r.Shed_peak_log,r.Ab_rise,color=c(r.Patient),s=26)
    ax.set_xlabel("Virus DNA (source log scale)");ax.set_ylabel("Antibody rise")
    save(fig,3,"Detection of viral DNA does not demonstrate productive replication. Signal is not automatically neutralizing antibody.",pdf)

    # Figure 4: clinical inflammation
    fig,gs=page()
    ax=fig.add_subplot(gs[:6,:6]);head(ax,"A","Maximum temperature")
    points(ax,vitals,"TempMax");ax.axhline(38,color="#AF6464",ls="--")
    ax.set_ylabel("°C")
    ax=fig.add_subplot(gs[:6,7:]);head(ax,"B","Peak transaminases")
    points(ax,master,"Transaminase_peak_xULN");ax.set_ylabel("× ULN")
    ax=fig.add_subplot(gs[7:12,:]);head(ax,"C","Recorded adverse events")
    d=adverse.sort_values("n_patients").tail(7)
    ax.barh(d.PT,d.n_patients,color=grey);ax.set_xlabel("Patients with event")
    save(fig,4,"Patient maxima depend on observation frequency. AE counts are not pathway activation measures.",pdf)

    # Figure 5: proteomics volcano, ranked lollipops and paired protein responses
    fig,gs=page();d=proteins.dropna(subset=["med_PrimingIndex","p_priming"])
    ax=fig.add_subplot(gs[:6,:7]);head(ax,"A","Amplitude redistribution, C2–4 versus C1")
    ax.scatter(d.med_PrimingIndex,-np.log10(d.p_priming.clip(lower=1e-12)),
               color=np.where(d.med_PrimingIndex>0,pink,blue),s=16,alpha=.72)
    ax.axhline(-np.log10(.05),ls=":",color=grey);ax.axvline(0,color=grey)
    for r in d.nsmallest(5,"p_priming").itertuples():
        ax.annotate(r.Assay,(r.med_PrimingIndex,-np.log10(r.p_priming)),
                    xytext=(3,3),textcoords="offset points",fontsize=6)
    ax.set_xlabel("Patient-median effect (ΔNPX)");ax.set_ylabel("−log10 nominal P")
    ax=fig.add_subplot(gs[:6,8:]);head(ax,"B","Largest changes")
    z=d.assign(abs_effect=d.med_PrimingIndex.abs()).nlargest(12,"abs_effect")
    z=z.sort_values("med_PrimingIndex")
    ax.hlines(range(len(z)),0,z.med_PrimingIndex,color=grey)
    ax.scatter(z.med_PrimingIndex,range(len(z)),c=np.where(
        z.med_PrimingIndex>0,pink,blue),s=16)
    ax.set_yticks(range(len(z)),z.Assay);ax.axvline(0,color=grey)
    for j,assay in enumerate(["IL2","CSF2","CCL4","IL10"]):
        ax=fig.add_subplot(gs[7:12,j*3:(j+1)*3])
        head(ax,chr(67+j),assay)
        z=features[features.Assay==assay].dropna(subset=["Amp_C1","Amp_late"])
        for r in z.itertuples():
            ax.plot([0,1],[r.Amp_C1,r.Amp_late],color="#BEC6CC",lw=.7)
            ax.scatter([0,1],[r.Amp_C1,r.Amp_late],color=[blue,pink],s=9)
        ax.set_xticks([0,1],["C1","C2–4"]);ax.set_xlim(-.2,1.2)
    save(fig,5,"Archived per-protein paired results; do not equate nominal P with FDR significance.",pdf)

    # Figure 6: OS left/right mirror, no heatmap
    fig,gs=page();mod=read("04_module_scores_patient_level")
    for i,lab in enumerate(["Th1 / IFN axis","Myeloid chemokines",
                            "Innate / acute phase","Cytotoxic / effector"]):
        for k,g in enumerate([low,high]):
            ax=fig.add_subplot(gs[i*3:(i+1)*3,k*6:(k+1)*6])
            d=mod[(mod.Module==lab)&mod.Patient.isin(g)]
            vals=d.z_PrimingIndex; y=np.arange(len(d))
            ax.hlines(y,0,vals,color=[blue,pink][k],lw=1.3)
            ax.scatter(vals,y,color=[blue,pink][k],s=17)
            ax.axvline(0,color=grey,lw=.6)
            ax.set_yticks(y,d.Patient,fontsize=6)
            ax.set_xlim(-2.2,2.2)
            ax.set_title(("OS low  ·  " if k==0 else "OS high  ·  ")+lab,
                         loc="left",fontsize=7)
    save(fig,6,"Mirrored panels share x scale. OS high/low is retrospective grouping, not a prognostic model.",pdf)

manifest=dict(sha256=hashlib.sha256(arc.read_bytes()).hexdigest(),
              analysis_proteins=int(proteins.Assay.nunique()),
              patients=len(meta),group_sizes=[len(low),len(high)],
              missing_policy="never impute",
              note="All input tables stay local. Supplementary full generator in conversation artifacts.")
(out/"AdVince_GitHub_core_manifest.json").write_text(json.dumps(manifest,indent=2))
print("Generated 6 non-heatmap figures in",out)
