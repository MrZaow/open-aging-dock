<!-- task_key=pk_cmax_audit:ephx2_CHEMBL349811 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK Audit: TULOPAFANT (`CHEMBL349811`) vs sEH / EPHX2

**Candidate:** `ephx2_CHEMBL349811` | **Target:** Soluble epoxide hydrolase (sEH / `EPHX2`, `CHEMBL2409`, UniProt `P34913`) | **Docking / MD:** `-11.128 kcal/mol` (`STABLE_BINDER`) | **Experimental EPHX2 Data:** None (0 ChEMBL records) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity, Stereochemistry QC & Regulatory Status

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| INN / Codes | **Tulopafant** / `RP-59227` (`RP 59227`, `59227 RP`) | `CHEMBL349811`; `PMID:2205718` |
| Class / Stereo | (+)-(3R)-Pyrrolo[1,2-c][1,3]thiazole-7-carboxamide (`d`-enantiomer) | PubChem `CID 44370579`; `PMID:2545861` |
| CAS Numbers | **`116289-53-3`** (active); **`117101-67-4`** (deprecated) | PubChem PUG View (`CID 44370579`) |
| Cross-Refs | UNII `IQ3Q8N1287`; DrugBank `DB20815`; NCIt `C81573`; Pharos `TZGQQ5JDHTR9`; Wikidata `Q27280847` | PubChem; GSRS; NCI EVS |
| InChIKey | **`PQQFNXGONTVQLM-RUZDIDTESA-N`** (`/t25-/m1/s1`); task `[C@@H]` and PubChem `[C@H]` SMILES are **identical** `(3R)` isomers (atom-order inversion only) | ChEMBL & PubChem |
| Flat Duplicate | `CHEMBL64449` / `CID 65927` (`PQQFNXGONTVQLM-UHFFFAOYSA-N`) | ChEMBL; `PMID:8027984` |
| Formula / MW | `C25H19N3O2S` / **`425.51 Da`** (`425.5` PubChem) | ChEMBL; PubChem |
| Physchem | `XLogP3 = 3.8` / `ALogP = 5.16` (**1 Ro5 violation**); `TPSA = 89.3 A^2` (PubChem, incl. S) / `63.99 A^2` (ChEMBL, excl. S); `HBD=1`, `HBA=4-5`, `RotB=5`, `4` Ar rings, `QED=0.45` | PubChem; ChEMBL |
| Regulatory | **Unapproved / Discontinued** Phase 2 PAFR antagonist (`max_phase=2.0`, `first_approval=None`, `withdrawn_flag=False`, `drug_warnings=[]`) | ChEMBL; OpenFDA (0); DailyMed (0) |
| ClinicalTrials.gov | **0 trials** (`tulopafant`, `RP 59227`, `59227 AND PAF`; pre-2000 program) | CT.gov v2 API |
| Patents | 21 PubChem-linked patents (e.g. `EP-1336602-A1`, `EP-2525830-B1`, `US-2007116729-A1`, `US-2013053301-A1`) | PubChem xrefs |

## 2. Human & Preclinical Pharmacokinetic Parameter Table

Exhaustive queries across PubMed (18 unique PMIDs covering `tulopafant`, `RP 59227`, `RP-59227`, `RP59227`, `59227 RP`, `59227RP`, `116289-53-3`, `117101-67-4`), EuropePMC full text (31 hits), CrossRef, ChEMBL, PubChem, OpenFDA (`/drug/label.json`, `/drug/drugsfda.json`), DailyMed SPL, and ClinicalTrials.gov v2 confirm **no FDA/EMA prescribing label and zero published quantitative human PK tables**.

| PK Parameter | Verified Value / Status | Species / Model & Source |
| :--- | :--- | :--- |
| Standard Human Oral Dose | **`240 mg` p.o. single dose** (no chronic regimen standardized) | Asthmatics (n=8), DB-PC crossover (`PMID:7812682`, Townley et al., 1994) |
| Human PD Proof of Absorption | No FEV1 protection (early/late antigen challenge), **but** significant (`p < 0.05`) drop in peak blood NCA/ECA and *ex vivo* PAF eosinophil chemotaxis in serum at 0 h & 4 h | Human (`PMID:7812682`) |
| Oral Bioavailability (`%F`) | **Not disclosed in humans.** Preclinical oral activity: guinea pig PAF bronchoconstriction `ED50 = 5.5 umol/kg` (**`2.34 mg/kg` p.o.**, 5 h pre-dose); PAF hyperreactivity active at `10 mg/kg` p.o. (inactive at `3 mg/kg` p.o.) | Human: NR; Guinea pig: `CHEMBL349811`/`PMID:7861415`; `PMID:1601051` |
| Food Effect | **Not disclosed** | No label or PK study |
| `Cmax,total` (human) | **Not disclosed** (`Cmax[nM] = Cmax[ng/mL] / 425.51 x 1000`) | No human PK study indexed |
| Plasma Protein Binding (`fu`) | **Not directly measured in humans.** Indirect shift: RP 59227 potency was **3.5-4.3x weaker** in undiluted rabbit PRP vs washed platelets (and 2.3x / 5.0x weaker at 400k / 600k platelets/uL), showing protein + cellular binding | Rabbit platelets (`PMID:2372657`, Floch & Cavero, 1990) |
| `Cmax,u` (human) | **Not disclosed** (`Cmax,u = Cmax,total x fu`; see Section 4) | Formula-bounded only |
| `AUC`, `Tmax`, `t1/2`, `CL/F`, `Vd/F` | **Not disclosed** (PD activity at 0 h & 4 h post-challenge implies absorption within ~1-4 h; `t1/2` unknown) | Human (`PMID:7812682`) |
| Preclinical IV Dosing | **`2.5 mg/kg` i.v.** cut canine infarct size (AAR `39.0+/-5.0%` to `24.8+/-3.4%`) & VF (`8/11` to `3/12`, `p<0.05`); `100 ug/kg` i.v. blocked guinea pig PAF hyperreactivity | Dog (`PMID:9833148`); Guinea pig (`PMID:1601051`) |
| Metabolism (CYP/UGT) | **Not experimentally disclosed.** *In silico structural alerts:* cyclic thioether (`S`-oxidation via CYP/FMO), benzophenone (AKR/CBR reduction, hydroxylation), 3-pyridyl (CYP coordination, `N`-oxidation), carboxanilide (hydrolysis/hydroxylation to 3-aminobenzophenone) | Structural inference (`C25H19N3O2S`) |
| BBB / CNS (`Kp`, `Kp,uu`, CSF) | **No measured tulopafant CNS/CSF data.** `MW 425.5`, `HBD 1`, `XLogP3 3.8` favor passive crossing, but `ALogP 5.16` & `TPSA 64-89 A^2` imply high nonspecific brain binding; **P-gp untested** (comparator apafant/`WEB 2086` is an Mdr1a substrate, `PMID:12128165`) | Computed + `PMID:12128165` |
| CNS Scaffold Off-Target | Close analog **`[3H]52770 RP`** binds guinea pig cortical membranes (`Kd=0.38 nM`, `Bmax=1190 fmol/mg`) at a **non-PAFR site** not displaced by PAF | Guinea pig brain (`PMID:2714731`) |

*ChEMBL Curation Note:* In `CHEMBL349811` (`CHEMBL1128244`/`PMID:7861415`), `activity_id 609275` pairs `Oryctolagus cuniculus` (`IC50=36.0 nM`) with a guinea pig *in vivo* text string (likely table-row mismatch). Flat record `CHEMBL64449` (`PMID:8027984`) adds rabbit platelet `Ki=31.8 nM`, mouse paw edema `ED50=4.07 mg/kg`, and rat vascular permeability `ED50=2.27 mg/kg`.

## 3. On-Target Pharmacology vs Unvalidated EPHX2 Hypothesis

Tulopafant is a potent, stereoselective PAFR antagonist with **zero experimental EPHX2 data**:
- Human platelet membranes: `Ki = 6.2 +/- 1.3 nM` (`[3H]PAF`, n=7; `PMID:2156995`); `IC50 = 11.0 nM` (`pChEMBL=7.96`, `CHEMBL349811`/`CHEMBL250`).
- Human PMNs: `d`-enantiomer **500-fold more potent** than `l`-enantiomer on elastase release (`PMID:2545861`).
- Canine platelets: `Ki = 7.9 nM` (`PMID:2842653`, top of 16 antagonists).
- Guinea pig macrophages: `Ki = 3.1 +/- 0.3 nM` (`PMID:1650834`); Schild `pA2` shifts from `7.39` (5 min, competitive, slope `1.17`) to `8.76` (30 min, noncompetitive, slope `0.67`; `PMID:1326625`).
- Human `EPHX2` (`CHEMBL2409`, `P34913`): **0 ChEMBL bioactivity records**.

## 4. Free-Concentration Math (`Cmax,u / IC50`) & Selectivity Barrier

Formulas: `Cmax,total(nM) = Cmax,total(ng/mL) / 425.51 x 1000`; **`Cmax,u = Cmax,total x fu`**.
Because human `Cmax,total` and `fu` are unreported, Table A evaluates **hypothetical sensitivity scenarios** (*NOT measured PK*) across plausible `fu = 0.01, 0.05, 0.10` (`ALogP=5.16`; rabbit PRP shift, `PMID:2372657`) vs assumed EPHX2 `IC50` (`100 nM`, `1 uM`, `10 uM`) and known human **PAFR `Ki = 6.2 nM`**.

### Table A. Hypothetical `Cmax,u / IC50` Matrix (Illustrative Only)

| `Cmax,total` (nM / ng/mL) | `fu` | `Cmax,u` (nM) | `/100 nM` | `/1 uM` | `/10 uM` | `/PAFR Ki (6.2 nM)` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 100 nM (`42.6`) | 0.01 | 1.0 | 0.010 | 0.0010 | 0.00010 | 0.16x |
| 100 nM (`42.6`) | 0.05 | 5.0 | 0.050 | 0.0050 | 0.00050 | 0.81x |
| 100 nM (`42.6`) | 0.10 | 10.0 | 0.100 | 0.0100 | 0.00100 | 1.61x |
| 500 nM (`212.8`) | 0.01 | 5.0 | 0.050 | 0.0050 | 0.00050 | 0.81x |
| 500 nM (`212.8`) | 0.05 | 25.0 | 0.250 | 0.0250 | 0.00250 | 4.03x |
| 500 nM (`212.8`) | 0.10 | 50.0 | 0.500 | 0.0500 | 0.00500 | 8.06x |
| 2,000 nM (`851.0`) | 0.01 | 20.0 | 0.200 | 0.0200 | 0.00200 | 3.23x |
| 2,000 nM (`851.0`) | 0.05 | 100.0 | **1.000** | 0.1000 | 0.01000 | **16.1x** |
| 2,000 nM (`851.0`) | 0.10 | 200.0 | **2.000** | 0.2000 | 0.02000 | **32.3x** |

### Table B. Minimum `Cmax,total` for `Cmax,u / IC50 = 1.0`

| Assumed EPHX2 `IC50` | `fu = 0.10` | `fu = 0.05` | `fu = 0.01` | `Cmax,u / PAFR Ki` |
| :--- | :---: | :---: | :---: | :---: |
| **`100 nM`** | 1,000 nM (`0.43 ug/mL`) | 2,000 nM (`0.85 ug/mL`) | 10,000 nM (`4.26 ug/mL`) | **16.1x** |
| **`1 uM`** | 10,000 nM (`4.26 ug/mL`) | 20,000 nM (`8.51 ug/mL`) | 100,000 nM (`42.55 ug/mL`) | **161.3x** |
| **`10 uM`** | 100,000 nM (`42.55 ug/mL`) | 200,000 nM (`85.10 ug/mL`) | 1,000,000 nM (`425.51 ug/mL`) | **1,612.9x** |

Even if `240 mg` p.o. reaches `Cmax,u ~ 6-50 nM` (consistent with anti-PAF *ex vivo* PD), it remains **2- to 1,600-fold below** `100 nM-10 uM` EPHX2 inhibition, while `1 uM` free coverage triggers **`161x PAFR Ki`** saturation (`4.3-42.6 ug/mL` total plasma).

## 5. ClinicalTrials.gov & EPHX2 Benchmark Context

Tulopafant has **0 CT.gov records**; **14 `EPHX2`/sEH trials** exist (none past Phase 2; `PMID:40227865`):

| Benchmark | Human EPHX2 Potency (ChEMBL) | Oral Regimen & PK | Key Age-Related / CNS / CV `NCT` IDs |
| :--- | :--- | :--- | :--- |
| **GSK2256294** (`CHEMBL3818875`) | `IC50 = 0.027-0.028 nM` (110 nM in 30-min assay) | `2-20 mg` SAD / `6-18 mg QD`; **`t1/2 = 25-43 h`**, no food/age/sex effect; 99.8% inhibition (`PMID:26620151`) | `NCT01762774` (COPD), `NCT02006537` (**elderly vs young PK**), `NCT03318783` (aSAH/DCI), `NCT03486223` (diabetes/obesity) |
| **EC5026** (`CHEMBL4752759`) | `Ki < 0.05 nM` (`IC50 = 19 nM`, `PMID:40227865`) | `0.5-24 mg` SAD; **`t1/2 = 41.8-66.9 h`**; fed `+66%` Cmax / `+53%` AUC (`PMID:39300734`) | `NCT07142044` (**Parkinson's disease**, Ph1/2), `NCT06438471` (neuropathic pain / spinal stenosis) |
| **AR9281** (`CHEMBL436774`) | `IC50 = 7.0-15.0 nM` | `100-400 mg q8h` x 7 d; **`t1/2 = 3-5 h`**, >=90% sEH inhibition (`PMID:21422238`) | `NCT00847899` (hypertension / IGT, Ph2) |

*(Also `NCT00654966`, Phase 2 sEH inhibitor in heart failure microvessel tone.)*

## 6. Verdict & Next Gate

**Verdict: `PK_LOW_EXPOSURE`** — Quantitative human PK (`%F`, `fu`, `Cmax,total`, `Cmax,u`, `AUC`, `t1/2`, CYP/UGT, BBB `Kp,uu`) is **undisclosed**; the sole human dose (`240 mg` p.o., `PMID:7812682`) only proves transient peripheral activity vs `PAFR Ki=6.2 nM`, far below `0.1-10 uM` EPHX2 thresholds and blocked by `16x-1,613x` PAFR over-engagement plus an analog non-PAFR CNS site (`PMID:2714731`). *If prioritized:* measure human EPHX2 `IC50` (require `<5 nM`), plasma `fu`, HLM `S`-oxidation/CYP stability, and MDCK-MDR1 efflux before any *in vivo* aging work.