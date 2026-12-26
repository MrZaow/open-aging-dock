# Tier 1 Primary Audit: Dovitinib (`nlrp3_BROAD_01511`) vs. Human NLRP3

> **VERDICT: `REJECTED_CLINICAL_SAFETY`** | **Regimen Classification: `REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` anti-aging/geroprotection use).

## 1. Executive Summary
Dovitinib (`TKI258`, `NVP-TKI258`, `CHIR-258`; `CHEMBL522892`, CAS `405169-16-6`) is an unapproved, Phase 3 oncology multi-targeted receptor tyrosine kinase inhibitor (RTKi) docked into the human NLRP3 NACHT/MCC950 allosteric cleft (`-9.557 kcal/mol`, MD RMSD `1.227 Å`). Although **direct NLRP3 inhibition is unpublished** (0 ChEMBL assays vs. `CHEMBL1741208`; 0 EuropePMC TITLE/ABS hits), dovitinib is **disqualified on clinical safety, genotoxicity, and selectivity**: (1) it is a Hoechst 33258-like DNA minor-groove binder and **dual Topoisomerase I/IIα poison** causing DNA double-strand breaks (γH2AX) in human cells (`PMID:23041231`); (2) it displays extreme pan-kinase promiscuity (**54/222** human targets `≤100 nM`, **142/222** `≤1,000 nM`); (3) clinical Phase 2/3 oncology trials reveal prohibitive toxicity (47.5% SAEs in GOLD Phase 3, up to 88–100% Grade 3–4 AEs, pulmonary embolism, hypertensive crisis, fatal cardiac arrest, hepatotoxicity, and myelosuppression); and (4) potent **AhR/CYP1A1/1A2 autoinduction** drives severe DDIs (**97% erlotinib AUC reduction**, `PMID:26149476`). Moreover, dovitinib was recently reported to inhibit necroptosis (RIPK1) and ferroptosis (NRF2/HMOX1) (`PMID:40841340`), confounding any cellular anti-inflammatory attribution to NLRP3.

## 2. Compound Identity, Regulatory Status & Commercial Access
| Field | Value / Verification |
| :--- | :--- |
| **INN / Research Codes** | Dovitinib (`TKI258`, `NVP-TKI258`, `CHIR-258`, `GFKI-258`) |
| **Database IDs** | ChEMBL `CHEMBL522892` (parent); `CHEMBL4297063` (lactate hydrate); `CHEMBL5570498` (dilactate); PubChem CID `135398510`; DrugBank `DB05928`; ChEBI `CHEBI:748972` |
| **CAS Numbers** | **`405169-16-6`** (free base); `692737-80-7` (DL-lactate); `915769-50-5` (lactate hydrate) *(Wikidata `Q27453625` / `Q27274482` / `Q27264378`)* |
| **Formula / MW / InChIKey** | `C21H21FN6O` / **`392.44 Da`** / `PIQCTGMSNWUMAF-UHFFFAOYSA-N` |
| **SMILES** | `CN1CCN(c2ccc3nc(-c4c(N)c5c(F)cccc5[nH]c4=O)[nH]c3c2)CC1` *(exact match to `CHEMBL522892`)* |
| **PhysChem (`CHEMBL522892`)** | ALogP `2.54` · TPSA `94.04 Å²` · HBD `3` · HBA `5` · RotB `2` · Ro5 viol. `0` · QED `0.49` (pipeline `0.4874`) |
| **Regulatory / Market Status** | **Not FDA/EMA-approved** (`max_phase = 3.0`; OpenFDA Drugs@FDA & Labels: HTTP 404). Phase 3 GOLD failed vs. sorafenib (`PMID:24556040`); Novartis ceased development (`PMID:27932416`). FDA cleared an **Oncoheroes IND** (Sept 2023) for juvenile osteosarcoma (`PMID:39459413`). *(Note: `PMID:28500786` erroneously refers to dovitinib as "FDA-approved".)* |
| **ClinicalTrials.gov Footprint** | **50 trials** (30 Completed, 11 Terminated, 5 Withdrawn, 4 Unknown); Phase 3: `NCT01223027` (RCC GOLD, n=564 treated), `NCT02116803` (extension, n=12). |
| **Lab / OTC / Generic Access** | **Not OTC, not a cheap generic.** Available strictly as a **research-grade chemical reagent** / investigational oncology agent. |

## 3. Target Novelty & Structural Pose Critique (NLRP3 `CHEMBL1741208` / UniProt `Q96P20`)
- **Direct NLRP3 Novelty:** **0** bioactivity records for `CHEMBL522892` vs. NLRP3 (`CHEMBL1741208`) in ChEMBL, and **0** EuropePMC `TITLE/ABS` hits for `(dovitinib OR TKI258 OR CHIR-258) AND (NLRP3 OR inflammasome OR pyroptosis OR caspase-1 OR GSDMD)`. Broad full-text co-mentions (`PMID:42026237` MDR1/hepatoblastoma; `PMID:40588471` pulmonary hypertension review) do **not** evaluate dovitinib against NLRP3.
- **Adjacent Anti-Inflammatory Novelty (Confounder):** **`PMID:40841340`** (*ACS Chem Biol* 2025, `PMC12456401`) identifies dovitinib as a dual inhibitor of **necroptosis** (via **RIPK1**; ChEMBL `CHEMBL5464` `Kd = 320.0 nM`) and **ferroptosis** (via NRF2/HMOX1 and lipid peroxidation), mitigating TNF-induced SIRS and ConA liver injury. This proves prior inflammation-related repurposing outside NLRP3 and creates severe pathway confounding (RIPK1, CSF1R, TNIK, JAK1, LCK) in cellular inflammasome assays.
- **Upstream NLRP3-Linked Kinases (`CHEMBL522892`):** Weak or inactive — `NEK7` (`CHEMBL4849`) `Kd = 5,600 nM`; `BTK` (`CHEMBL5251`) `Ki = 1,995.3 nM` (`Kd >10,000 nM`); `SYK` (`CHEMBL2599`) `Kd >10,000 nM`.
- **Docking/MD Pose Critique:** Contact residues map to the **canonical MCC950/CRID3 NACHT allosteric cleft** adjacent to the Walker A ATP-binding motif (`226–234` in `Q96P20`): `ALA227_A, ALA228_A` (Walker A), `MET408_A, ILE411_A` (HD1), `PHE575_A, ARG578_A` (HD2), `GLN624_A, SER626_A, LEU628_A` (WHD), and `ASP662_A` (cf. reference crystal `PDB:7ALV`, 2.835 Å, bound to diarylsulfonylurea `RM5`; MCC950 `CHEMBL5399888` THP-1 NLRP3 `IC50 = 8.1 nM`, `CHEMBL5380838`). **Key structural red flag:** despite `3 HBD / 5 HBA` and `TPSA = 94.04 Å²`, the pose forms **only `1 polar contact` out of 12** (`max_tanimoto = 0.1685`), indicating desolvation risk and hydrophobic/planar stacking typical of docking false positives for Hoechst-like bisbenzimidazole/quinolinone scaffolds.

## 4. ChEMBL Polypharmacology & Selectivity Profile (`CHEMBL522892`)
Across **222 distinct human targets** with pChEMBL values in ChEMBL: **`17` ≤ 10 nM (`7.7%`)**, **`54` ≤ 100 nM (`24.3%`)**, **`142` ≤ 1,000 nM (`64.0%`)** — extreme kinome promiscuity with **zero selectivity window** over essential vascular, hematopoietic, and cardiac kinases.

| Target (ChEMBL ID) | Assay Type | Potency (Median nM) | Source Doc | Clinical / Safety Consequence |
| :--- | :---: | :---: | :--- | :--- |
| **CAMK1G** (`CHEMBL5258`) | Kd | **`1.0`** | `CHEMBL3991601` | Off-target CNS/calcium signaling |
| **MLCK / MYLK** (`CHEMBL4627`) | Kd | **`2.0`** | `CHEMBL1908390` | Smooth muscle/endothelial/cardiac liability |
| **c-KIT** (`CHEMBL1936`) | IC50 / Kd | **`3.0`** / `7.5` | `CHEMBL3997770` / `1908390` | Myelosuppression, hematotoxicity |
| **CSF1R** (`CHEMBL1844`) | IC50 / Kd | **`3.0`** / `60.0` | `CHEMBL3997770` / `1150977` | Macrophage/microglial depletion |
| **FLT3** (`CHEMBL1974`) | IC50 / Ki / Kd | **`3.0`** / `3.2` / `4.8` | `CHEMBL3997770` / `1201862` | Marrow suppression (`PMID:16033847`) |
| **PDGFRβ** (`CHEMBL1913`) | Kd / IC50 / Ki | **`3.8`** / `5.0` / `6.3` | `CHEMBL1150977` / `3997770` | Pericyte/vascular disruption, edema |
| **RET** (`CHEMBL2041`) | Ki / Kd | **`5.0`** / `47.0` | `CHEMBL1201862` / `3991601` | GI/thyroid/cardiac off-target |
| **FGFR1** (`CHEMBL3650`) | IC50 / Ki / Kd | **`8.0`** / `25.1` / `150` | `CHEMBL3997770` / `1201862` | Phosphate/bone/wound-healing toxicity |
| **VEGFR1** (`CHEMBL1868`) | IC50 / Ki / Kd | **`8.0`** / `39.8` / `69.0` | `CHEMBL1139379` / `1201862` | Hypertension, PE, thromboembolism |
| **VEGFR3** (`CHEMBL1955`) | IC50 / Ki | **`8.0`** / `100` | `CHEMBL2417410` / `1201862` | Lymphangiogenesis inhibition |
| **TNIK** (`CHEMBL4527`) | IC50 / Kd | **`8.0`** / `24.0` | `CHEMBL3751797` / `1150977` | Wnt/JNK inflammatory confounding |
| **FGFR3** (`CHEMBL2742`) | IC50 / Ki | **`9.0`** / `39.8` | `CHEMBL1139379` / `1201862` | Primary oncology target (`PMID:15598814`) |
| **VEGFR2** (`CHEMBL279`) | IC50 / Ki / Kd | **`13.0`** / `19.9` / `68.0` | `CHEMBL5241062` / `1201862` | HTN, endothelial injury, PE |
| **LCK** (`CHEMBL258`) | Ki | **`19.9`** | `CHEMBL1201862` | T-cell immunosuppression |
| **FGFR2** (`CHEMBL4142`) | IC50 / Kd | **`40.0`** / `410` | `CHEMBL5241062` / `1150977` | Epithelial/GI toxicity |
| **Aurora B** (`CHEMBL2185`) | Ki / Kd | **`79.4`** / `280` | `CHEMBL1201862` / `1150977` | Mitotic catastrophe, aneugenicity |
| **CHK1** (`CHEMBL4630`) | Ki | **`158.5`** | `CHEMBL1201862` | DNA-damage checkpoint abrogation |
| **RIPK1** (`CHEMBL5464`) | Kd | **`320.0`** | `CHEMBL1150977` / `5150038` | Necroptosis blockade (`PMID:40841340`) |
| **JAK1** (`CHEMBL2835`) | Kd | **`380.0`** | `CHEMBL3991601` | Immunosuppression, cytokine confound |
| **DNA / TopI & TopIIα** | Biochemical/cell | Active in K562 cells | `PMID:23041231` | **Minor-groove binding, γH2AX DSBs** |

## 5. Human Oral PK, ADME & Free-Concentration Math (`Cmax,u` vs. Potency)
| PK / ADME Parameter | Quantitative Value (Human unless noted) | Source |
| :--- | :--- | :--- |
| **Typical Oncology Regimen** | `500 mg` PO QD, **5-days-on / 2-days-off** (`300 mg` in DDI/GBM) | `NCT01223027`, `PMID:23339124`, `23400739` |
| **Oral Absorption / Mass Balance** | `[14C]`-dovitinib 500 mg PO (`n=4`): **61% feces** (52–69%), **16% urine** (13–21%); only **6–19% unchanged** in feces → **high oral absorption** *(absolute IV `%F` not reported)* | `PMID:23010851` |
| **Formulation & Food Effect** | CSF capsule vs. FMI tablet bioequivalent (`AUC_last` GMR `0.95` [0.88–1.01]; `Cmax` GMR `0.98` [0.91–1.05]); no meaningful food effect (HF vs. fasted: `AUC` `−9%`, `Cmax` `−18%`) | `PMID:25648347`, `25193431`, `27681579` |
| **Volume of Distribution (`Vz/F`)** | **`2,160 L`** (extensive tissue sequestration; urothelial tissue `94–5,812 nM`) | `PMID:23010851`, `27932416` |
| **Primary Metabolism / Clearance** | Predominantly oxidative: fluorobenzyl hydroxylation & methylpiperazine N-/C-oxidation; major **CYP1A2** role; HLM in vitro `t1/2 = 15.48 min`, `CLint = 52.39 mL/min/kg` *(human `t1/2` not stated in retrieved abstracts)* | `PMID:23010851`, `29101463`, `39459413` |
| **Steady-State `Cmax` / `AUC`** | At **`300 mg` 5-on/2-off** (`n=24`): GM `Cmax = 144 ng/mL` (CV 41%) = **`366.9 nM`**; `AUC0–72h = 2,880 ng·h/mL` (CV 47%). *(Linear scaling to 500 mg ≈ `611.6 nM` total; illustrative only — continuous `>400 mg/d` is overproportional, `PMID:23400739`.)* | `PMID:29101463` (`MW 392.44`) |
| **CYP1A2 Victim DDI** | + **fluvoxamine**: GM `Cmax = 259 ng/mL` (**`660.0 nM`**, GMR `1.80` [1.66–1.95]); `AUC0–72h = 8,290 ng·h/mL` (GMR **`2.88`** [2.58–3.20]) | `PMID:29101463` |
| **AhR / CYP1A Perpetrator DDI** | Activates **AhR**; induces `CYP1A1`, `CYP1A2`, `ABCC3`, `ABCG2`; inhibits BCRP (`IC50 = 10.3 ± 4.5 µM`); **erlotinib `Cmax` `−93%` (`p=0.02`), `AUC0–24` `−97%` (`p<0.01`)** | `PMID:25521244`, `26149476` |
| **Plasma Protein Binding (`fu`)** | Exact equilibrium-dialysis `fu` **not reported in retrieved public sources**; binds **HSA Sudlow site I** moderately (`PMID:40582029`) | Sensitivity modeled below |
| **BBB / CNS Penetration** | Reported to cross BBB (`PMID:27100354`, `28500786`), though Phase 2 recurrent GBM failed PFS-6 (`12%` / `0%`, `PMID:31292802`); quantitative human CSF:plasma ratio not verified | `PMID:27100354`, `31292802` |

**Explicit Free-Concentration Math (`Cmax,u` vs. Hypothetical NLRP3 Affinity & Verified Kinases):**
Because Vina scores are uncalibrated, converting `-9.557 kcal/mol` via $\exp(\Delta G / RT)$ at `298.15 K` gives a purely nominal **`98.8 nM`** (true `Kd` could easily be `10×–100×` weaker given `polar = 1`). Using verified steady-state `300 mg` `Cmax,total = 366.9 nM` (`PMID:29101463`) and a realistic basic-TKI unbound-fraction sensitivity envelope (`fu = 0.01–0.10`):
- **`fu = 0.01`** (99% bound): `Cmax,u = 3.7 nM` (500 mg lin. est. `6.1 nM`) → **`0.04×`** of `98.8 nM`; requires **`10,000 nM` total (`27.3×` of 300 mg)** to hit `100 nM` free.
- **`fu = 0.02`** (98% bound): `Cmax,u = 7.3 nM` (500 mg est. `12.2 nM`) → **`0.07×`** of `98.8 nM`; requires **`5,000 nM` total (`13.6×`)**.
- **`fu = 0.05`** (95% bound): `Cmax,u = 18.3 nM` (500 mg est. `30.6 nM`) → **`0.19×`** of `98.8 nM`; requires **`2,000 nM` total (`5.5×`)**.
- **`fu = 0.10`** (90% bound): `Cmax,u = 36.7 nM` (500 mg est. `61.2 nM`) → **`0.37×`** of `98.8 nM`; requires **`1,000 nM` total (`2.7×`)**.

**Translational Catch-22:** Even at `fu = 0.02–0.05` (`Cmax,u ≈ 7–31 nM`), **`Cmax,u / IC50` already reaches `1–10×` for `c-KIT`, `CSF1R`, `FLT3`, `PDGFRβ`, `FGFR1/3`, `VEGFR1–3`, `CAMK1G`, `MLCK`, and `RET`**. Achieving free NLRP3 coverage (`≥100 nM`) guarantees catastrophic multi-kinase and TopI/IIα toxicity (`TI < 0.1`). No phytosome/liposomal delivery rescues systemic toxicity because **oral absorption is already high (`PMID:23010851`)**.

## 6. Clinical Safety, Toxicology & Disqualification Rationale
| Safety Domain | Verified Finding & Severity | Citation |
| :--- | :--- | :--- |
| **Genotoxicity / DNA Damage** | **FAIL (CRITICAL):** Hoechst 33258-like DNA minor-groove binder; stabilizes human **Topoisomerase I & IIα cleavage complexes**, inhibits yeast TopII ATPase, induces **γH2AX DSBs** in K562 cells. | `PMID:23041231` |
| **Phase 3 GOLD (`NCT01223027`)** | **FAIL:** `n=280` dovitinib vs. `284` sorafenib. **SAEs 47.5% (133/280)** vs. 39.4% sorafenib; other AEs **95.7% (268/280)**. Gr3–4: hyperTG `14%`, fatigue `10%`, HTN `8%`, diarrhea `7%`. Failed PFS (`3.7` vs `3.6 mo`, HR `0.86`, p=`0.063`). | `NCT01223027`, `PMID:24556040` |
| **Cardiovascular / Thromboembolic** | **FAIL:** 317-kinase promiscuity correlates with cardiac myocyte damage (`PMID:20832415`); **Gr4 hypertensive crisis** (600 mg) & Gr2 bradycardia (500 mg); Gr3–4 HTN **`17%`** (endometrial), **`54%`** (neoadjuvant HCC); **8% PE SAE & 1 fatal cardiac arrest/PE**; `NCT02116803` extension (`n=12`): acute MI, CAD, myocardial ischemia, bradycardia. | `PMID:20832415`, `23339124`, `25981814`, `34251745`, `NCT02116803` |
| **Hematologic / Hepatic (DILI)** | **FAIL:** Gr3–4 **thrombocytopenia `9–21%`**, **neutropenia `13–25%`**, Gr3 transaminitis/GGT increase, Gr3+ hepatotoxicity/hematotoxicity in GBM Ph1. **`88%` Gr3–4 AEs / `83%` dose reduction in just 4 wk** (HCC); **`100%` (13/13) Gr3–4 AEs** (NMIUC: *"long-term administration was not feasible"*). | `PMID:24084771`, `25457633`, `25903089`, `26149476`, `27100354`, `27932416`, `28850565`, `34251745` |
| **hERG / QTc / Formal Label** | **DATA GAP:** 0 hERG (`CHEMBL240`) assays in ChEMBL; no dedicated TQT paper retrieved; no FDA/EMA label (unapproved; no formal black-box warning exists). | ChEMBL, OpenFDA (404) |
| **Carc. / Repro / Endocrine** | No regulatory label; **high intrinsic hazard** from VEGFR/FGFR/PDGFR + Aurora B/CHK1 + TopI/IIα poisoning (teratogenicity, wound healing, bone/physeal toxicity, secondary malignancy risk). | Class pharmacology + `PMID:23041231` |
| **Regimen Fit Decision** | **`REJECTED_CLINICAL_SAFETY`** — Even **intermittent pulse dosing** (already used clinically: 5-on/2-off!) produced 47.5% SAEs, PE, HTN, and 88–100% Gr3–4 AEs; TopI/IIα DNA damage precludes pulse geroprotection. | All trials above |

## 7. Recommendation for OpenAgingLab Pipeline
- **Do NOT advance dovitinib** for NLRP3 repurposing or any chronic/pulse longevity testing; deprioritize immediately (`REJECTED_CLINICAL_SAFETY`).
- **Biophysical follow-up only if benchmarking docking artifacts:** If evaluating the benzimidazole-quinolinone scaffold purely as a computational decoy/hit-expansion seed (non-clinical), run an orthogonal DSF/SPR screen against recombinant NLRP3 NACHT (`Q96P20`) plus a counter-screen for RIPK1 (`CHEMBL5464`) and TopI/IIα poisoning; prioritize removing kinase hinge-binding and DNA-intercalating planarity and adding Walker A / `ARG578` H-bond donors/acceptors (analogous to `RM5` in `PDB:7ALV`).
- **Key Unresolved Gaps:** Exact human plasma `fu` (equilibrium dialysis), human clinical `t1/2` / `CL/F` from `NCT01443481` hepatic-impairment CSR (no posted CT.gov results), hERG `IC50`, and experimental NLRP3 binding (`Kd`/`IC50`). None of these gaps could overturn the disqualifying human toxicity and genotoxicity profile.