# OpenAgingLab Tier 1 Primary Audit: Gliquidone (`BROAD_01965`) vs NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY`)  
**Audit Date:** 2026-12-26 | **Task Key:** `primary_audit:nlrp3_BROAD_01965`

---

## 1. Executive Summary

Gliquidone (Glurenorm; AR-DF 26; `CHEMBL383634`; CAS `33342-05-1`) is a **launched, prescription-only, ex-US second-generation sulfonylurea** (`ATC A10BB08`; **not FDA-approved**) that fails Tier 1 translational repurposing for systemic NLRP3 inhibition on **three independent disqualifying grounds**:

1. **Zero novelty (established prior art):** Gliquidone is already directly published as an NLRP3 inflammasome inhibitor in **three independent studies** (`PMID:31712208`, `PMID:34776934`, `PMID:41022315`) and multiple reviews (`PMID:40686254`, `PMID:40771585`, `PMID:34443594`). It embeds the canonical acidic **sulfonylurea pharmacophore** (`-SO2-NH-C(=O)-NH-`) shared with glyburide (`CHEMBL472`) and MCC950/CRID3 (`CHEMBL3183703`); the low `max_tanimoto` (`0.2593`) is a fingerprint artifact of the bulky tetrahydroisoquinoline-1,3-dione headgroup rather than true scaffold novelty.
2. **Insurmountable free-concentration PK/PD gap (406× to >2,300,000×):** At the standard 30 mg oral dose (`Cmax,total` mean `0.65 µg/mL` = `1.23 µM`; `PMID:9105542`), extreme plasma protein binding (`>99%`, `fu ≤ 0.01`; `CHEMBL4699523` reports `fu = 0.000035`) restricts peak unbound exposure to **`Cmax,u = 12.3 nM`** (conservative `fu = 0.01`) or **`0.043 nM`** (`fu = 0.000035`). This falls **~8,118-fold short** of gliquidone's THP-1 NLRP3 `IC50` (`100 µM`; `PMID:31712208`) and **~406-fold short** of the active BV2 microglial concentration (`5 µM`; `PMID:34776934`).
3. **Mechanism-based clinical lethality (severe hypoglycemia):** Gliquidone's primary pharmacology is glucose-independent pancreatic β-cell `ABCC8`/SUR1-`KCNJ11`/Kir6.2 blockade (`IC50 = 0.45 µM` patch clamp, `PMID:26044612`; INS-1E insulin secretion `EC50/IC50 = 229.9 nM`, `CHEMBL1201862`). A standard 30 mg dose already triggers >40% insulin spikes and −15% plasma glucose in T2DM patients (`PMID:9105542`). Escalating exposure by 400–8,000× to engage NLRP3 would cause fatal hypoglycemic coma, and even chronic low-dose use in non-diabetic aging adults introduces unacceptable hypoglycemia and hyperinsulinemic risk.

---

## 2. Chemical Identity, Target Mapping & Docking Assessment

| Parameter | Value | Verified Source |
| :--- | :--- | :--- |
| **Identifiers** | `BROAD_01965` / `CHEMBL383634` / `DB01251` / PubChem CID `91610` / CAS `33342-05-1` / ATC `A10BB08` | ChEMBL, DrugBank, PubChem, `PMID:9105542` |
| **InChIKey / Formula** | `LLJFMFZYVVLQKT-UHFFFAOYSA-N` / `C27H33N3O6S` | `CHEMBL383634` |
| **SMILES** | `COc1ccc2c(c1)C(=O)N(CCc1ccc(S(=O)(=O)NC(=O)NC3CCCCC3)cc1)C(=O)C2(C)C` | Task / `CHEMBL383634` |
| **Physicochemical** | MW `527.64 g/mol`, ALogP `3.52`, TPSA `121.88 Å²`, HBD `2`, HBA `6`, RTB `7`, Ro5 violations `1` (MW > 500), QED `0.5316`, **acidic pKa `5.0`** (>99.6% ionized at pH 7.4) | `CHEMBL383634`, `CHEMBL1153781` (`PMID:19586686`) |
| **Target** | Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`, 1,036 aa; aliases `CIAS1`, `NALP3`, `PYPAF1`) | UniProt, ChEMBL |
| **Docking Metrics** | Consensus **`-9.678 kcal/mol`** (`conf1 -9.705`, `conf2 -9.651`), `15` contacts, `5` polar, `max_tanimoto = 0.2593` | Task |
| **Contacting Residues** | `ALA227_A, ARG351_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A, MET661_A` | Task |

**Structural Interpretation:** The docked residue footprint recapitulates the **canonical CRID3/MCC950 allosteric NACHT-domain pocket** (bridging NBD/HD1/WHD/HD2/trLRR; PDB `7PZC`, `7ALV`, `7VTQ`, `7VTP`). In `7PZC`/`7ALV`, the anionic sulfonylurea bridges the cationic clamp of **Arg351** and **Arg578** adjacent to **Ala227/228** (Walker A), while **Ile411**, **Leu628**, **Met661**, and **Glu629** stabilize the inactive auto-inhibited conformation. Docking energy (`-9.678 kcal/mol`) is strongly favored by that exact pre-validated sulfonylurea salt-bridge pharmacophore, **not** by a novel binding mode. Crucially, no direct biophysical binding assay (SPR/ITC/CETSA/ATPase) has been recorded in ChEMBL (`0` entries for `CHEMBL383634` against `CHEMBL1741208`).

---

## 3. PubMed Novelty & Comparator SAR

| Compound (ChEMBL ID) | NLRP3 Assay Potency | Source |
| :--- | :--- | :--- |
| **MCC950 / CRID3** (`CHEMBL3183703`) | `IC50 = 5.0–8.1 nM` (human MDMs / THP-1); Na salt (`CHEMBL4750616`): `30 nM` (PBMC) vs **`2,900 nM` (human whole blood; 97× shift)**; SPR `Kd = 22.9 nM` (`CHEMBL6151225`) | ChEMBL `CHEMBL1741208` |
| **Glyburide / Glibenclamide** (`CHEMBL472`) | `IC50 = 10,000 nM` (human BMDMs, LPS/ATP); `12,000 nM` (human monocytes); `20 µM` (*C. albicans*/THP-1) | ChEMBL `CHEMBL1741208`, `PMID:31712208` |
| **Glimepiride** (`CHEMBL1481`) | `IC50 = 52 µM` (*C. albicans*/THP-1); `0` ChEMBL rows on `CHEMBL1741208` | `PMID:31712208` (`PMC6985747`) |
| **Gliquidone** (`CHEMBL383634`) | **`IC50 = 100 µM`** (*C. albicans*/THP-1 IL-1β); active at **`5 µM`** in BV2 microglia (LPS); `0` ChEMBL rows on `CHEMBL1741208` | `PMID:31712208`, `PMID:34776934` |
| **Glisoxepide** | `IC50 = 156 µM` (*C. albicans*/THP-1) | `PMID:31712208` |

**Prior-Art Details:**
- **`PMID:31712208`** (`PMC6985747`, *Antimicrob Agents Chemother* 2020, DOI `10.1128/aac.01777-19`): Explicitly tested gliquidone alongside glyburide, glimepiride, and glisoxepide in human THP-1 macrophages (*C. albicans*/Candidalysin and LPS+ATP). All inhibited NLRP3-dependent IL-1β release (`NLRP3-/-` control verified) without altering THP-1 viability; gliquidone was 5× weaker than glyburide (`100 µM` vs `20 µM`) and ~12,500× weaker than MCC950.
- **`PMID:34776934`** (`PMC8587901`, *Front Aging Neurosci* 2021, DOI `10.3389/fnagi.2021.754123`): Demonstrated that gliquidone (`5 µM` in BV2 cells; non-toxic ≤25 µM, reduced viability at 50 µM; `10–20 mg/kg` i.p. in WT mice) attenuated LPS-induced microgliosis, IL-6/COX-2, ERK/STAT3/NF-κB phosphorylation, and microglial NLRP3 inflammasome activation (astrocyte effects were NLRP3-independent). *Audit flag:* That abstract inaccurately calls gliquidone "FDA approved"; it is **not** approved by the US FDA.
- **`PMID:41022315`** (*Eur J Pharm Sci* 2025, DOI `10.1016/j.ejps.2025.107296`): Repurposed gliquidone as a putative SIRT2 inhibitor in H2O2-injured HK-2 renal cells, again observing downstream suppression of NLRP3 inflammasome activation, plus autophagy induction and antifibrotic effects.
- **Additional off-target polypharmacology:** Gliquidone was recently reported to alleviate DSS-induced colitis in rats by targeting **CPT1A** (`PMID:41798070`, *J Pharm Anal* 2026) and to inhibit murine **tofacitinib metabolism** (`IC50 = 1.140 µM`; rat `AUC +43.3%`, `Cmax +45.1%`, `CL −27.5%`; `PMID:40386187`, *Drug Des Devel Ther* 2025).

**SAR Takeaway:** Sulfonylureas already represent the exact medicinal-chemistry lineage that spawned MCC950/CRID3. Replacing gliquidone's bulky, lipophilic tetrahydroisoquinoline-1,3-dione-ethylphenyl motif with a compact hexahydroindacene boosted NLRP3 potency >10,000-fold while abolishing SUR1 binding — confirming gliquidone itself is an **obsolete, weak, non-selective ancestor** rather than a novel hit.

---

## 4. Quantitative Human Oral PK, Delivery & Free-Concentration Math

| PK / Exposure Parameter | Human Value | Units / Notes & Source |
| :--- | :--- | :--- |
| **Clinical Regimen (Rx)** | `15–120 mg/day` PO (max single dose `60 mg`; BE SmPC typical max `90 mg/day`, DE/AT max `120 mg/day`) | Glurenorm SmPC (BE/DE/AT); **Rx only**, taken before meals |
| **BCS Class & Absorption (`%F`)** | **BCS Class II** (low aqueous solubility, high permeability); rapid, near-complete GI absorption with high inter-subject variability (`CV 82%`) | `PMID:42292148`, `PMID:9105542`, `PMID:1243665` (no formal absolute `%F` percentage stated in retrieved SmPC; formulation-sensitive, ASD studied) |
| **`Cmax,total` (30 mg PO)** | Mean **`0.65 µg/mL`** (`1.232 µM`); range `0.12–2.14 µg/mL` (`0.227–4.056 µM`); CV `82%` | `PMID:9105542` (n=20 PK, T2DM); concordant with `~600 ng/mL` (`PMID:1243665`) and `700 ng/mL` plasma at 15 mg (`PMID:1103897`) |
| **`tmax` / `AUC0-inf` (30 mg PO)** | Median `2.25 h` (`1.25–4.75 h`) / Mean `5.1 µg·h/mL` (`1.5–10.1`, CV `56%`) | `PMID:9105542`; `CHEMBL4028801` lists `AUC = 5,100.17 ng·h/mL`, `Css = 0.403 µM` (15–120 mg QD) |
| **`t1/2` / `Vdss` / `CL`** | `t1/2α ≈ 1.2 h` (`0.4–3.0 h`), `t1/2β ≈ 8 h` (`5.7–9.4 h`); `Vdss = 0.16 L/kg` (albumin-restricted; older `Vd/F ~0.63 L/kg`); human hepatic `CL = 0.96 mL/min/kg` | `PMID:9105542`, `CHEMBL1153781` (`PMID:19586686`), `CHEMBL4699523` (`PMID:32985885`) |
| **Metabolism & Excretion** | Extensive hepatic Phase I (hydroxylation/demethylation; **principal: CYP3A4**, `Vmax/Km` 3–12× > CYP2C9, CYP2C19, CYP2D6; 4 metabolites e.g. AR-DF 33). **~95% biliary/fecal**, **~5% renal** (minimal accumulation in mild-moderate CKD) | `PMID:23987740`, `PMID:1103897`, `PMID:1243665` |
| **Plasma Protein Binding (`fu`)** | SmPC: **`>99%`** (`fu ≤ 0.01`, `CHEMBL1153781` stored as `logFu = 0.01`). High-sensitivity acidic-drug assay: **`99.9965%`** (`fu = 0.000035`) | SmPC / `PMID:19586686` / `CHEMBL4699523` (`PMID:32985885`) |
| **CNS / BBB Penetration** | **Expected very poor** (no quantitative human CSF:plasma ratio published): MW `527.64`, TPSA `121.88 Å²`, anionic at pH 7.4 (`pKa 5.0`), `>99%` albumin-bound | Calculated from physicochemical/PK properties (`PMID:34776934` in vivo CNS effects relied on `10–20 mg/kg` i.p. + LPS-compromised BBB) |

### Explicit Free-Concentration (`Cmax,u` vs `IC50`) Calculations (`MW = 527.64 g/mol`)

| Scenario | Total Conc. (`µM`) | Assumed `fu` | Unbound Conc. (`Cmax,u` / `Css,u`) | Ratio vs `IC50 = 100 µM` (`PMID:31712208`) | Fold Shortfall vs `100 µM` | Fold Shortfall vs `5 µM` (BV2) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **30 mg PO mean `Cmax`** | `1.232 µM` | `0.01` (SmPC) | **`12.32 nM`** | `0.000123` | **8,118×** | **406×** |
| **30 mg PO max outlier `Cmax`** | `4.056 µM` | `0.01` (SmPC) | **`40.56 nM`** | `0.000406` | **2,466×** | **123×** |
| **60 mg PO max single (scaled)** | `2.464 µM` | `0.01` (SmPC) | **`24.64 nM`** | `0.000246` | **4,059×** | **203×** |
| **Human `Css` (`CHEMBL4028801`)** | `0.403 µM` | `0.01` (SmPC) | **`4.03 nM`** | `0.000040` | **24,814×** | **1,241×** |
| **30 mg PO mean `Cmax` (`CHEMBL4699523` `fu`)** | `1.232 µM` | `0.000035` | **`0.043 nM`** | `4.3 × 10⁻⁷` | **>2,300,000×** | **>116,000×** |

Even **ignoring** protein binding entirely (`Cmax,total = 1.232 µM`), exposure sits **81-fold below `100 µM`**. Solubility-enabling formulations (e.g., ASD; `PMID:42292148`) or liposomal/sublingual delivery cannot solve this: improved absorption increases *both* free drug and lethal SUR1-driven hypoglycemia proportionally.

---

## 5. Safety, Off-Target Pharmacology & Regulatory Profile

| Safety Domain | Findings & Quantitative Metrics | Risk Level |
| :--- | :--- | :--- |
| **On-Target Hypoglycemia (SUR1/Kir6.2)** | `IC50 = 0.45 µM` (HIT-T15, `PMID:26044612`); `INS-1E = 229.9 nM` (`CHEMBL1201862`); 30 mg PO lowers glucose 15% in T2DM (`PMID:9105542`). Fatal hypoglycemia in non-diabetic/overdose settings (octreotide rescue review, `PMID:39821850`). | **FATAL / DISQUALIFYING** |
| **Cardiovascular (`SUR2A`/`SUR2B`, hERG)** | Cardiomyocyte SUR2A `IC50 = 119.1 µM` (~265× selective over SUR1) & VSMC SUR2B `149.7 µM` (~333×; vs glibenclamide `0.01`/`0.09 µM`; `PMID:26044612`). **hERG (`CHEMBL240`): `AC50 > 30,000 nM`** (`CHEMBL5291721`, `PMID:37468498`). | Low (at antidiabetic dose) |
| **Hepatotoxicity / DILI & Transporters** | BSEP `IC50 = 11.6 µM` (`Css/IC50 = 0.035`), MRP4 `6.3 µM` (`0.064`), MRP3 `23.85 µM` (`0.017`) (`CHEMBL4028801`, `PMID:23956101`). Rare idiosyncratic class DILI; severe hepatic impairment contraindicated (biliary clearance). | Low–Moderate (high if escalated) |
| **Acute Toxicity / Carcinogenicity** | Mouse oral `LD50 > 15 g/kg`; rat oral `>1.75–20 g/kg`; rat IV `3,750 mg/kg`. No established human carcinogenicity signal, though chronic hyperinsulinemia opposes longevity signaling. | Low acute / Unfavorable chronic metabolic |
| **CYP / DDI Liability** | CYP3A4 substrate (principal, `PMID:23987740`); CYP3A4 `AC50 = 10.0 µM` (`CHEMBL340`), CYP2C9 `AC50 = 12.6 µM` (`CHEMBL3397`). CYP3A4 inhibitors elevate hypoglycemia risk. Tofacitinib DDI (`PMID:40386187`). | Moderate |
| **Regulatory / Black-Box / Trials** | **Not FDA-approved** (no Drugs@FDA entry; no FDA black box; ChEMBL `max_phase = 2.0`, `withdrawn = false`). Approved ex-US (EU e.g. DE/BE/AT, China) as Rx Glurenorm (`NCT00568074`, `NCT07907965`). Contraindicated in T1DM, severe hepatic/renal failure, pregnancy/lactation, porphyria, acute stress. | Prescription-only (ex-US) |

---

## 6. Checklist Closure & Commercial Access

- **Novelty:** **Failed** — directly published as an NLRP3 inhibitor (`PMID:31712208`, `PMID:34776934`, `PMID:41022315`).
- **Oral Bioavailability & Delivery:** Rapidly absorbed BCS Class II drug (`CV 82%`), hepatically cleared via CYP3A4 (~95% biliary/fecal), `>99%` albumin-bound; formulation engineering cannot decouple systemic exposure from hypoglycemia.
- **Clinical PK/Dose Realism:** **Failed** — `Cmax,u` (`12.3 nM` at `fu = 0.01`; `0.043 nM` at `fu = 0.000035`) is 406–8,118× (to >10⁶×) below cellular NLRP3 activity (`5–100 µM`).
- **Regimen & Safety Fit:** **`REJECTED_CLINICAL_SAFETY`**. Unsuitable for chronic daily or intermittent pulse dosing in non-diabetic aging populations.
- **Lab & OTC Access:** **CAS `33342-05-1`**. **Not OTC** anywhere; strictly **Rx-only** ex-US (Glurenorm / generics 30 mg tablets; unavailable in US). Research-grade material is commercially available (Selleckchem `S3151`, ~US$147/50 mg; Cayman Chemical `29596`, ≥98%; Sigma-Aldrich/BP standards) strictly for *in vitro* reference use.

---

## 7. Key Verified References

- `PMID:31712208` (`PMC6985747`, DOI `10.1128/aac.01777-19`) — Second-generation sulfonylureas inhibit NLRP3 (`gliquidone IC50 = 100 µM`).
- `PMID:34776934` (`PMC8587901`, DOI `10.3389/fnagi.2021.754123`) — Gliquidone inhibits microglial NLRP3 (`5 µM` BV2; `10–20 mg/kg` i.p. mice).
- `PMID:41022315` (DOI `10.1016/j.ejps.2025.107296`) — Gliquidone/SIRT2 nephroprotection & NLRP3 suppression.
- `PMID:41798070` (`PMC12966598`, DOI `10.1016/j.jpha.2025.101409`) — Gliquidone targets CPT1A in colitis.
- `PMID:9105542` (von Nicolai et al., *Arzneimittelforschung* 1997) — Human 30 mg PO PK (`Cmax 0.65 µg/mL`, `t1/2α 1.2 h`, `t1/2β 8 h`).
- `PMID:1243665` & `PMID:1103897` (Kopitar & Koss, *Arzneimittelforschung* 1975) — `14C`-gliquidone biliary excretion (~95%) & renal (~5%).
- `PMID:23987740` (DOI `10.3109/00498254.2013.831957`) — Human CYP3A4 principal metabolic clearance.
- `PMID:26044612` (DOI `10.1016/j.diabres.2015.05.036`) — Patch-clamp SUR1 (`0.45 µM`), SUR2A (`119.1 µM`), SUR2B (`149.7 µM`).
- `PMID:32985885` (`CHEMBL4699523`), `PMID:23956101` (`CHEMBL4028801`), `PMID:37468498` (`CHEMBL5291721`), `PMID:19586686` (`CHEMBL1153781`), `PMID:39821850`, `PMID:40386187`, `PMID:42292148`, `PMID:40686254`.