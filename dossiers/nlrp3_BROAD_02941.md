# Tier 1 Primary Audit: Nafamostat (`BROAD_02941`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily dosing or systemic intermittent pulsing in aging/geroprotection; only justified for approved short-term, in-hospital IV indications in Japan/South Korea under intensive electrolyte and hemodynamic monitoring)

## Executive Summary
Nafamostat (clinical salt: nafamostat mesylate / FUT-175 / Futhan) is a synthetic, broad-spectrum, mechanism-based **aryl-ester serine protease inhibitor** that docks favorably into the human NLRP3 NACHT allosteric pocket (`-9.605 kcal/mol`, implied rigid-body `Kd` = `91.1 nM` at `298.15 K`, `170.6 nM` at `310.15 K`). However, deep translational auditing decisively rejects systemic repurposing for NLRP3 inhibition on **safety, pharmacokinetic, selectivity, and novelty** grounds:
1. **Unacceptable clinical safety:** Severe, rapid-onset anaphylactic shock (`JADER n=746`, immune SOC `ROR=19.19`; `VigiAccess` shock `ROR=186.27`, mechanistically amplified by potent human diamine oxidase [DAO] inhibition, `Ki=27–138 nM`), frequent hyperkalemia (`47%` incidence in COVID-19 cohort; `29%` early discontinuation in the DEFINE Phase 1b/2a RCT, `OR 5.17` for ≥1 AE) driven by long-lived ENaC-blocking metabolites (`t1/2` up to `31.4 h`), bleeding/thrombocytopenia (`FAERS` GI hemorrhage `ROR=15.44`, decreased platelets `ROR=7.52`), and an uncharacterized hERG binding signal (`AC50=3.3 µM`).
2. **Severe PK failure:** Negligible oral bioavailability (`F=0.95–1.59%` in rats; single 200 mg human tablet mostly `<LLOQ`), rapid blood/liver ester hydrolysis (`t1/2=5–23.1 min`), and poor intact BBB penetration. Even at `1,600 mg/day` oral mesylate (`400 mg QID`), unbound average concentration (`Cavg,u=1.4–2.7 nM`, sensitivity range `fu=0.10–0.20`) is **34–122× below** predicted NLRP3 `Kd`, while metabolites accumulate `294–11,796×` above parent exposure.
3. **Massive off-target sink:** Nafamostat inhibits essential serine proteases (`matriptase`, `TMPRSS2`, `hepsin`, `trypsin`, `C1s`, `FXIIa`) **4–4,555× more potently** than its predicted NLRP3 affinity, and its aryl ester is cleaved covalently by serine proteases.
4. **Incomplete novelty:** NLRP3 inflammasome suppression by nafamostat is **already published** via indirect HDAC6/NF-κB pathways (`PMID:37725105`, `PMID:38703569`), with zero direct NLRP3 NACHT binding data in ChEMBL.

---

## 1. Chemical Identity, Physicochemical Profile & Docking Assessment

| Parameter | Value / Verified Identifier | Source / Notes |
| :--- | :--- | :--- |
| **Free Base / Salt** | Nafamostat (`CHEMBL273264`, `DB12598`, `KEGG:D08240`, `UNII:Y25LQ0H97D`, `PubChem:4413`) / Dimethanesulfonate (`CHEMBL3989553`, `KEGG:D01670` JP19, `UNII:1D2T74921W`) | Monomesylate also catalogued (`CHEMBL1091841`) |
| **CAS Numbers** | Free base: **`81525-10-2`** · Mesylate salt: **`82956-11-4`** | Verified via Wikidata & KEGG |
| **Formula / MW** | `C19H17N5O2` (`347.38 g/mol`) · Mesylate: `C21H25N5O8S2` (`539.59 g/mol`; freebase fraction `0.644`) | `InChIKey: MQQNFDZXWVTQEH-UHFFFAOYSA-N` |
| **SMILES** | `N=C(N)Nc1ccc(C(=O)Oc2ccc3cc(C(=N)N)ccc3c2)cc1` | Cleavable phenyl ester joining 4-guanidinobenzoate & 6-amidino-2-naphthol |
| **Descriptors (ChEMBL)** | `ALogP=2.65`, `TPSA=138.07 Å²`, `HBD=5`, `HBA=4`, `RTB=4`, `3` aromatic rings, `Ro5=0`, **`QED=0.2137`** | Strongly basic bis-basic (benzamidine + arylguanidine); predominantly **dicationic (+2)** at pH 7.4 |
| **Target & Pocket** | Human NLRP3 (`CHEMBL1741208`, `UniProt:Q96P20`: Pyrin `1–93`, FISNA `140–210`, **NACHT `220–536`**) | Docked residues (`ALA227/228, ARG578, ASP662, GLN624, GLU629, ILE411, LEU628, PHE410, SER626`) map to canonical MCC950 intramolecular-glue pocket (`PDB:7ALV`, `2.835 Å`, `PMID:34687713`) |
| **Docking Metrics** | Consensus `-9.605 kcal/mol` (`-9.643` / `-9.566`), `13` contacts, `5` polar; `MD=null` | Idealized `ΔG=RT ln Kd`: **`91.1 nM`** (`298.15 K`) / **`170.6 nM`** (`310.15 K`) |
| **Scaffold Novelty** | `max_tanimoto = 0.2353` vs. known NLRP3 inhibitors (e.g., MCC950 `CHEMBL5399888`: `IC50=8.1 nM`, `QED=0.73`) | Structurally unrelated to anionic diarylsulfonylureas; docking likely overestimates binding due to unpenalized +2 desolvation in the Walker A/ARG578 pocket |

**Mechanism-based ester instability:** Co-crystal structures with uPA (`PMID:36039386`, `PMC9674978`) show catalytic cleavage of nafamostat's central ester, covalently acylating Ser195 with **4-guanidinobenzoic acid (GBA)** and releasing **6-amidino-2-naphthol (AN)**. This reactive ester drives both protease polypharmacology and rapid metabolic clearance.

---

## 2. Literature Novelty & NLRP3 Mechanism Audit

EuropePMC returned **171 hits** for `nafamostat AND NLRP3` and **205 hits** for `nafamostat AND inflammasome`, while ChEMBL lists **0** bioactivities for nafamostat against `CHEMBL1741208` (out of 1,334 IC50 entries).
- **HDAC6-mediated indirect NLRP3 inhibition (`PMID:37725105`, 2023):** In caerulein-induced acute pancreatitis mice and LPS-primed THP-1 cells, nafamostat mesilate inhibited **HDAC6**, suppressing HDAC6-dependent NF-κB transcriptional priming of NLRP3/pro-IL-1β and disrupting the physical HDAC6–NLRP3 association/transport. No direct NLRP3 NACHT binding assay (SPR/CETSA/ITC) was performed. (Corroborated in ChEMBL: `CHEMBL3989553` inhibits `CHEMBL1865` HDAC6 by `98.33%` [custom peptide] / `29.89%` [commercial peptide], `CHEMBL4808148`.)
- **Acute spinal cord injury (`PMID:38703569`, 2024):** At `5 mg/kg/day` in mice and in LPS+ATP-stimulated BV2 microglia, nafamostat suppressed NLRP3-mediated pyroptosis via NF-κB modulation and lowered NEK7 and cathepsin B expression.
- **Upstream NF-κB/inflammatory signaling:** Suppresses IκBα phosphorylation/degradation and iNOS in LPS-treated macrophages (`PMID:12890431`), attenuates TNF-α-induced endothelial ROS/p66shc/p38 (`PMID:25954127`), and reduces renal fibrosis via granzyme B/IL-17/c-Fos (`PMID:41244830`).

**Novelty verdict:** Pathway-level NLRP3 suppression is **already published** and mechanistically attributed to **HDAC6 + NF-κB + broad serine protease inhibition**, whereas direct NLRP3 NACHT binding remains unvalidated and pharmacologically implausible relative to sub-nanomolar protease targets.

---

## 3. ChEMBL Polypharmacology & Off-Target Liability Matrix

| Target (`ChEMBL ID`) | Organism | Metric | Potency | Ratio vs. NLRP3 `Kd` (`91–171 nM`) | Translational / Safety Implication |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Matriptase / ST14** (`CHEMBL3018`) | Human | `Ki` | **`0.02 nM`** | **4,555–8,530× more potent** | Dominant epithelial protease sink |
| **TMPRSS2** (`CHEMBL1795140`) | Human | `IC50` | **`0.5–1.0 nM`** | **91–341× more potent** | Primary antiviral target (Calu-3 `EC50=1.4–5.0 nM`, `CHEMBL4303835`; SPR `KD=60.9 µM`, `PMID:42424700`) |
| **Hepsin** (`CHEMBL2079849`) | Human | `Ki` / `IC50` | **`0.53 nM`** / `5.0 nM` | **172–322× more potent** | Hepatic/epithelial protease sink |
| **Trypsin / PRSS1** (`CHEMBL209`) | Human | `IC50` | **`17–20 nM`** | **4.6–10× more potent** | Pancreatic/GI target (PF614-MPAR) |
| **HGFA** (`CHEMBL3351190`) | Human | `Ki` / `EC50` | **`25 nM`** / `490 nM` | **3.6–6.8× more potent** | HGF/c-MET axis disruption |
| **Complement C1s** (`CHEMBL3913`) | Human | `IC50` | **`29–140 nM`** | **1.2–5.9× more potent** | Systemic complement suppression |
| **Factor XIIa** (`CHEMBL2821`) | Human | `Ki` | **`105 nM`** | **~0.9–1.6×** | Intrinsic coagulation blockade |
| **Plasmin** (`CHEMBL1801`) | Human | `IC50` / `Ki` | `240` / `410 nM` | ~0.2–0.7× | Antifibrinolytic / hemostasis shift |
| **Thrombin** (`CHEMBL204`) | Human | `IC50` | `290–1,900 nM` | ~0.05–0.6× | **Anticoagulation / bleeding risk** |
| **Kallikrein-1 / C1r** (`CHEMBL2319`/`4611`) | Human | `IC50` | `650` / `800–1,040 nM` | ~0.09–0.26× | Kinin/complement modulation |
| **Factor Xa** (`CHEMBL244`) | Human | `IC50` | `21,100 nM` | Weak | Secondary |
| **Diamine Oxidase (DAO)** (`PMID:35688477`) | Human | `Ki` (putrescine / histamine) | **`27 nM` / `138 nM`** | **0.7–6.3×** (`IC50=2–3 µM` in plasma) | **Blocks histamine breakdown → augments fatal anaphylaxis** |
| **NMDA1 / Grin1** (`CHEMBL330`) | Rat | `AC50` | `290 nM` | ~0.3–0.6× | CNS liability if BBB breached |
| **KCNH2 / hERG** (`CHEMBL240`) | Human | `AC50` (binding) | **`3,300 nM`** | ~0.03–0.05× | **QT flag** (radioligand assay `CHEMBL5291721`; patch-clamp unconfirmed) |
| **DAT / ADRA2C / H3 / SERT / M1** | Human | `AC50` | `2.8 / 3.2 / 7.9 / 8.2 / 8.7 µM` | Broad weak hits | Off-target GPCR/transporter promiscuity |
| **Prelamin-A/C qHTS** (`CHEMBL1293235`) | Human | `Potency` | `8.9 nM` | Confirmatory qHTS | Possible splicing assay activity/confounder |
| **FTO** (`CHEMBL2331065`) | Human | `IC50` | `13,800 nM` | Weak | Minor |
| **Cytotoxicity** (Vero / Caco-2) | Monkey/Human | `CC50` | `>100 µM` / `>20 µM` | Low in vitro | HUVEC viable `0.01–100 µg/mL` (`PMID:25954127`); toxicity is systemic/clinical, not cell-lethal |

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Free-Concentration Math

### Metabolism, Absorption & BBB
- **Oral bioavailability (`%F`):** Rat absolute oral `F` = **`0.95%`** (`10%` DMSO) and **`1.59%`** (`10%` DMSO/`10%` Tween 80) at `20 mg/kg` PO (`PMID:35335247`). In humans (`PMID:42416313`, `KCT0005647`), a single `200 mg` fasted tablet gave quantifiable parent at only 1 time point in 2/8 subjects.
- **First-pass & blood metabolism (non-CYP):** Hydrolyzed rapidly to **AN** and **GBA** by **erythrocyte/plasma arylesterases** (`DTNB`-sensitive; RBC `Vmax=278 nmol/min/mL, Km=628 µM`; plasma `Vmax=160 nmol/min/mL, Km=8,890 µM`), **hepatic/intestinal microsomal CES2** (`r=0.815` vs. aspirin, `p<0.01`; `Vmax=26.9 nmol/min/mg, Km=1,790 µM`; `PMID:16702735`), and **liver cytosolic long-chain acyl-CoA hydrolase** (`Vmax/Km ≥3×` microsomes; `Km=157–197 µM`; `PMID:17624024`). No ChEMBL CYP inhibition records exist; primary DDIs are **pharmacodynamic** (anticoagulants, K+-sparing/RAAS drugs, histamine releasers).
- **Protein binding (`fu`):** Primary experimental `%` was not retrievable from ChEMBL or an FDA/EMA label (not US/EU licensed). Sensitivity analysis uses **`fu=0.10–0.20`** (80–90% bound range; `B/P` and `fu` strongly govern CL in PBPK, `PMID:36632076`).
- **BBB/CNS penetration:** Poor due to `TPSA=138.07 Å²`, `HBD=5`, and +2 charge. Functional confirmation: IV nafamostat (`3 mg/kg`) suppressed **hepatic** TNF/IFN-γ in TLR7/8-challenged mice with **no effect on brain or lung cytokines** (`PMID:34991643`). Stroke/SCI efficacy (`PMID:26861077`) reflects vascular thrombin protection of a compromised barrier, not parenchymal CNS exposure.

### Human PK vs. Predicted NLRP3 `Kd` (`91.1–170.6 nM`) & Off-Targets
*(Conversion: `1 µg/L = 1 ng/mL = 2.879 nM` total freebase, `MW=347.38`. Oral `400 mg QID` mesylate = `1,030 mg/day` freebase.)*

| Regimen / Study | Parameter | Total (`µg/L` / `nM`) | Est. Unbound (`fu=0.10–0.20`) | `Cu / Kd` (NLRP3 `91–171 nM`) | Half-life (`t1/2`) & Key Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Oral `400 mg QID` × 7 d** (`PMID:42416313`, `n=8`) | Trough `Ctrough,ss` | `0.14` / `0.4 nM` | `0.04–0.08 nM` | **`0.0002–0.0009×`** | `Tmax,ss=0.50–0.88 h`; `t1/2,ss=0.61–3.84 h`; parent accum `23.86×` (supra-proportional, `AUC` slope `95% CI: 1.73–4.02`) |
| **Oral `400 mg QID` × 7 d** (`PMID:42416313`) | Mean `Cavg,ss` | `4.72` / `13.6 nM` | **`1.4–2.7 nM`** | **`0.008–0.03×`** (34–122× below) | **Metabolites dominate:** AN `t1/2=21.2–31.4 h` (ratio `294–3,800×`, accum `7.4–13.7×`); GBA `t1/2=8.3–14.7 h` (ratio `1,026–11,796×`, accum `1.8–2.1×`) |
| **Oral `400 mg QID` × 7 d** (`PMID:42416313`) | Peak `Cmax,ss` | `52.34` / `150.7 nM` | **`15.1–30.1 nM`** | **`0.09–0.33×`** (transient) | Saturates matriptase (`755×`), TMPRSS2 (`30×`), hepsin (`28×`); hERG binding margin `110–219×` |
| **IV `10–40 mg` / 90 min** (`PMID:36040613`) | Peak `Cmax` | `10–90` / `29–259 nM` | `2.9–51.8 nM` | `0.02–0.57×` | Approved AP dose `10 mg` IV / 2 h BID; high `%CV` (`AUC0-t 58.8%`, `PMID:36632076`) |
| **IV DIC `0.1–0.2 mg/kg/h`** (`PMID:36040613`) | `Css` | `14–130` / `40.3–374.2 nM` | **`4.0–74.8 nM`** | `0.02–0.82×` | Classic `t1/2=5–23.1 min` (`PMID:10832450`); **DEFINE RCT (`PMID:35152152`)** found parent **almost undetectable** in vivo at `0.2 mg/kg/h` |
| **ECMO `15+ mg/h` IV** (`PMID:40487408`, `n=24`) | aPTT `IC50` | `350` (pt) / `581` (circuit) | `35–116 nM` | ~0.4–1.3× (toxic anticoag.) | hERG binding margin shrinks to **`28–94×`** (patient) / **`17–57×`** (circuit) |

**Active oral trials:** `NCT04406415` (`NAF-101`, oral solution `10–200 mg TID × 5 d`, completed, no results posted); `NCT05090280`/`NCT06500793` (`PF614-MPAR`, `1–10 mg` nafamostat for **local intestinal trypsin inhibition**, not systemic exposure; `PMID:41774070`).

---

## 5. Clinical Safety, Pharmacovigilance & Regimen Fit

| Safety Domain | Verified Clinical / Real-World Evidence | Mechanism & Aging-Population Risk |
| :--- | :--- | :--- |
| **Anaphylaxis / Shock (CRITICAL)** | **JADER** (`PMID:42470012`, `n=2,051` reports, `123` deaths [`4.60%` of outcomes]): Immune SOC `n=997`, **`ROR=19.19 (17.74–20.77)`**; **anaphylactic shock `n=746`**, shock `n=341`; median onset **`1 day`** (`58.55%` Day 1, Weibull `β=0.325`). **WHO-VigiAccess** (`PMID:42244882`, `n=1,572`): immune `23.80%`, shock **`ROR=186.27`**, anaphylactoid shock **`ROR=143.45`**. HD **cardiac arrest** cases (`PMID:27668164`, `PMID:28428933` Kounis syndrome). | IgE/non-IgE reactions **amplified by potent DAO inhibition (`Ki=27/138 nM`)**, impairing extracellular histamine clearance (`PMID:35688477`). Unacceptable outside monitored acute care. |
| **Hyperkalemia (CRITICAL)** | **JADER `n=200`** (`PMID:42470012`). **COVID-19 cohort (`PMID:35313385`):** **`47%` (21/45)**; duration `OR=1.55/day (p=0.031)`, ROC cutoff **`6 days`**. **DEFINE RCT (`PMID:35152152`, `PMID:36040613`):** **`29%` (6/21)** stopped early for hyperkalemia; ≥1 AE `86% vs 57% (OR=5.17)`, creatinine **`+10.57 µmol/L`**, worse oxygen-free days (`RR=0.55`). Case series: `4/4` (`>6 mEq/L` in 2/4, `PMID:33269265`). | Dual hit from long-lived metabolites: (1) **ENaC blockade** in collecting duct (`GBA 10 µM`, `AN 100 µM`, amiloride-like; `PMID:8012693`, `PMID:8745149`); (2) **extrarenal Na+/K+-ATPase inhibition** (`PMID:8911880`). Acute risk exacerbated by age-related CKD/RAAS inhibitors; hyponatremia also reported (`PMID:40005426`). |
| **Bleeding / Hematology** | **FAERS** (`PMID:42889164`, `n=233`): DIC `ROR=112.68`, **GI hemorrhage `ROR=15.44 (8.74–27.29)`**, **decreased platelets `ROR=7.52 (4.35–13.00)`**. Subcortical cerebral microbleeding (`PMID:36040613`); retroperitoneal hemorrhage/hematoma (`PMID:42470012`). Agranulocytosis historically flagged (not elevated vs. no-anticoagulation in `n=490` CKRT study, `PMID:38934038`). | Broad coagulation/fibrinolysis protease inhibition; incompatible with long-term unsupervised dosing. |
| **Hepatic / hERG / Repro-Carc** | JADER hepatobiliary `n=59` (`ROR=0.54`, no disproportionality), though hepatic dysfunction is noted clinically (`PMID:42416313`). **hERG binding `AC50=3.3 µM`** (`CHEMBL240`). Oral MAD (`PMID:42416313`, `n=24` young healthy males, 7 d) showed mild TEAEs (diarrhea `18.3%`, pyrexia `12.5%`, headache `12.5%`), **no SAEs** — severely underpowered for rare/chronic/elderly risks. **Carcinogenicity/genotoxicity/teratogenicity:** **Data gap** (no FDA/EMA label). | Oral 7-day data in healthy males do **not** derisk chronic metabolite-driven hyperkalemia or DAO-amplified anaphylaxis in aging adults. |

**Regulatory & Commercial Access:** Prescription-only hospital IV generic in **Japan and South Korea** (`Futhan`/`Ronastat`, `JP19`). **Not FDA- or EMA-approved; not OTC or a dietary supplement.** Readily stocked as an inexpensive research-grade chemical (`CAS:82956-11-4` mesylate, `81525-10-2` free base).

**Delivery & Medicinal Chemistry Verdict:** Lipid/phytosomal or sublingual formulations **cannot** rescue nafamostat because blood arylesterases hydrolyze the ester within minutes and systemic parent/metabolite toxicities (DAO, ENaC, bleeding) remain intrinsic. Experimental subcutaneous glycyrrhizic-acid complexes (`PMID:37298530`) produced injection-site swelling/toxicity, and inhaled microparticles (`PMID:34575594`) target lung only. For NLRP3-driven aging biology, abandon the bis-basic aryl-ester scaffold entirely and pursue non-ester, CNS-penetrant selective NLRP3 (diarylsulfonylurea/MCC950-class) or selective HDAC6 inhibitors.

---

## Key Verified Citations
`PMID:37725105` · `PMID:38703569` · `PMID:34687713` (`PDB:7ALV`) · `PMID:36039386` · `PMID:35688477` · `PMID:42416313` (`PMC13338761`, `KCT0005647`) · `PMID:35335247` · `PMID:36632076` · `PMID:36040613` (`PMC9425784`) · `PMID:35152152` (`PMC8831100`) · `PMID:40487408` · `PMID:10832450` · `PMID:16702735` · `PMID:17624024` · `PMID:8012693` · `PMID:8745149` · `PMID:8911880` · `PMID:42470012` (`PMC13384604`) · `PMID:42244882` · `PMID:42889164` · `PMID:35313385` · `PMID:33269265` · `PMID:27668164` · `PMID:28428933` · `PMID:38934038` · `PMID:34991643` · `PMID:26861077` · `PMID:41774070` · `PMID:37298530` · `PMID:34575594` · `PMID:41244830` · `PMID:12890431` · `PMID:25954127` · `PMID:40005426` · `PMID:42424700` · `CHEMBL273264` · `CHEMBL3989553` · `CHEMBL1741208` · `CHEMBL5399888` · `NCT04406415` · `NCT05090280` · `NCT06500793`