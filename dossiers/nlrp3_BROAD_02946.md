# OpenAgingLab Tier 1 Primary Audit: Nalfurafine (`BROAD_02946`) vs. NLRP3 (`CHEMBL1741208`)

**Audit Date:** 2026-12-26 | **Verdict:** `REJECTED_CLINICAL_SAFETY` | **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (for direct NLRP3 repurposing; safe/approved only as a `2.5–5 µg/day` micro-dose κ-opioid antipruritic)

## 1. Executive Summary

Nalfurafine (`TRK-820`, `AC-820`, `MT-9938`; hydrochloride salt marketed as **Remitch®**) is a centrally active, pentacyclic 4,5-epoxymorphinan **κ-opioid receptor (KOR / `OPRK1`) full agonist** launched in Japan (2009) and later approved in China for refractory pruritus at **2.5–5 µg/day oral**. Although docking places nalfurafine in the human NLRP3 NACHT/CRID3 pocket (`consensus ΔG = -9.294 kcal/mol`, idealized `Kd ≈ 154 nM` at 298 K / `283 nM` at 310 K; `max Tanimoto = 0.1488`), **repurposing is pharmacologically and clinically non-viable** for three decisive reasons:

1. **Extreme free-exposure deficit (`>7,000×–140,000×`):** Steady-state human plasma `Cmax,tot` at the maximum approved `5 µg/day` oral dose is **10.25 pg/mL (`21.5 pM` / `0.0215 nM`)** (`PMID:26005355`), matching KOR `EC50` (`0.025–0.050 nM`) but falling **`7,159×` below** the idealized `154 nM` docking `Kd` even at `fu = 1.0` (`23,863×–143,180×` below at `fu = 0.30–0.05`), and **`46,495×–929,893×` below** a realistic `1 µM` unoptimized biochemical hit.
2. **Catastrophic on-target opioid toxicity barrier:** Reaching direct NLRP3-engaging plasma concentrations would require **~36–716 mg/day oral** (linear scaling) — **`~7,200×–143,000×`** the approved dose. Human **KOR** (`EC50 = 0.025–0.050 nM`, `Ki = 0.19–0.238 nM`) is **`647×–6,159×` more potent**, and human **mu-opioid receptor (MOR)** (`Kd = 0.72 nM`, `EC50 = 0.72 nM`, `Emax = 70.4%`, `Ki = 5.99 nM`) is **`26×–214×` more potent** than idealized NLRP3 `Kd`. Severe CNS KOR effects (dysphoria, sedation, hallucinations, endocrine disruption) and fatal **MOR-driven respiratory depression/overdose** occur orders of magnitude below direct NLRP3 engagement.
3. **Zero direct NLRP3 validation & weak indirect anti-inflammatory signal:** PubMed returns **0 hits** for nalfurafine + NLRP3/inflammasome/pyroptosis, ChEMBL lists **0 bioactivities** on `CHEMBL1741208`, and in a 2025 rat renal ischemia–reperfusion AKI head-to-head study (`PMID:40596915`), nalfurafine showed **little cytokine suppression** compared with difelikefalin.

---

## 2. Compound Identity, Regulatory Status & Access

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Codes** | Nalfurafine (`TRK-820`, `AC-820`, `MT-9938`); brand: Remitch®, Nopicor | `CHEMBL267495`, `CHEMBL490665` |
| **CAS Numbers** | **`152657-84-6`** (freebase); **`152658-17-8`** (HCl salt) | Wikidata `Q6960874`, KEGG `D06405` |
| **Cross-References** | DrugBank `DB13471`; PubChem CID `6445230`; ATC `V03AX02`; UNII `XC41AVD567` (base) / `25CC4N0P8J` (HCl); PDB ligand `IVB` (`7YIT`, `9V6O`) | UniChem, KEGG, RCSB PDB |
| **Formula / MW / LogP** | `C28H32N2O5` (freebase `476.57 g/mol`; HCl `513.03 g/mol`); `ALogP = 3.09`; `TPSA = 86.38 Å²`; `HBA/HBD = 6/2`; `RotB = 5`; `QED = 0.65` (input `0.6454`); `Ro5 violations = 0`; `pKa = 9.4` | `CHEMBL267495`, `CHEMBL4725319` |
| **InChIKey (freebase)** | `XGZZHZMWIXFATA-UEZBDDGYSA-N` (input SMILES matches `CHEMBL267495` canonically) | `CHEMBL267495` |
| **Regulatory Approvals** | **Japan (PMDA):** Approved 2009 (HD pruritus, Remitch® `2.5 µg` cap/ODT), expanded May 2015 (CLD pruritus, `PMID:35530746`). **China:** Approved for CKD-aP (`PMID:36856148`, `PMID:43196367`). **US FDA:** Not approved (`openFDA` 404). **EU EMA:** **Winfuran** (`EMEA/H/C/002683`, IV) **withdrawn 17 Jan 2014** following negative CHMP opinion (`EMA/33514/2014`; failed efficacy vs. placebo in 339-patient trial). | PMDA/PubMed, `EMA/33514/2014`, openFDA |
| **Access / OTC Status** | **Prescription-only (`Rx-only`)** in approved territories; **NOT OTC**, NOT a cheap commodity/supplement. Oral capsule/ODT bioequivalence studies (`NCT07478133`) reflect specialty Rx generic activity; exact commercial vendor catalog SKUs/pricing were not queried directly due to web-search quota limits. | KEGG `D06405`, ClinicalTrials.gov |

---

## 3. Target Novelty, Structural Context & Pharmacology

### 3.1 NLRP3 Novelty & Structural Assessment
- **Literature novelty:** PubMed E-utilities searches returned **0/217** articles for `(nalfurafine OR "TRK-820") AND (NLRP3 OR inflammasome OR pyroptosis OR "IL-1beta" OR "IL-1")` across `[All Fields]`. ChEMBL returned **0 bioactivity rows** against human NLRP3 (`CHEMBL1741208`, `UniProt: Q96P20`, 1,036 aa) for `CHEMBL267495`, `CHEMBL490665`, `CHEMBL4103513`, and `CHEMBL485583`. EuropePMC full-text queries flagged only 2 tangential hits (`PMID:39946202` [2025, 20 HD patients vs. NB-UVB: non-significant trend in skin cytokines, no NLRP3 assay] and `PMID:41497575` [bioinformatic PD/HSV-1 study]).
- **Indirect KOR→NLRP3 pathway context (mixed/non-transferable):** Tool KOR agonists (`U50,488H`, `Q-U50,488H`) inhibit macrophage/microglial NLRP3 via κ-OR-dependent PFKFB3/glycolysis, SCD1, PI3K/Akt/eNOS, or Ca²⁺/CaMKII/CREB pathways (`PMID:43141881`, `PMID:41492472`, `PMID:34332276`, `PMID:34036389`; note `PMID:36034965` was **retracted** by `PMID:37388002`). Crucially, in a 2025 rat AKI head-to-head study (`PMID:40596915`), difelikefalin suppressed all 13 elevated serum cytokines, U-50488H was moderate, and **nalfurafine showed little cytokine inhibition**.
- **Docking site plausibility (`PDB: 7PZC` / `7ALV`):** The 11 contacting residues (`ALA227_A`, `ALA228_A`, `ARG351_A`, `ARG578_A`, `ASP662_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `ILE574_A`, `LEU628_A`) map to the canonical **CRID3/MCC950 allosteric NACHT pocket** behind Walker A (`PMID:36669831`, `PMC10121800`). MCC950 (`IC50 = 8 nM`, `PMID:32312583`) anchors its acidic **sulfonylurea** between cationic `ARG351` (NBD/sensor-I) and `ARG578` (HD2) with H-bonds to `ALA227`/`ALA228`. By contrast, nalfurafine is a **basic tertiary amine (`pKa = 9.4`)**, cationic at pH 7.4 — electrostatically mismatched against the `ARG351`/`ARG578` cationic clamp, increasing false-positive docking risk (`max Tanimoto = 0.1488`). Its furan ring likely drives generic hydrophobic shape complementarity rather than true pharmacophoric mimicry.

### 3.2 ChEMBL On-Target / Off-Target Potency & SAR

| Target (`ChEMBL ID`) | Species / Assay | Potency | Ratio vs. Idealized NLRP3 `Kd` (`154 nM` @ 298 K) | Source |
| :--- | :--- | :--- | :--- | :--- |
| **hKOR / `OPRK1` (`CHEMBL237`)** | CHO, `[35S]GTPγS` agonist | **`EC50 = 0.025 nM`** (`pCh 10.60`) | **6,159× more potent** | `CHEMBL1143255` / `PMID:17981041` |
| **hKOR (`CHEMBL237`)** | CHO, `[35S]GTPγS` agonist | **`EC50 = 0.050 nM`** (`Emax 98.1%`) | **3,080× more potent** | `CHEMBL3351376` / `PMID:25283554` |
| **hKOR (`CHEMBL237`)** | Binding `Kd` / `[3H]U69,593` `Ki` | **`Kd = 0.19 nM`** / **`Ki = 0.238 nM`** | **810× / 647× more potent** | `PMID:38814086` / `PMID:28051300` |
| **hMOR / `OPRM1` (`CHEMBL233`)** | CHO, `[35S]GTPγS` / Binding `Kd` | **`EC50 = 0.72 nM`** (`Emax 70.4%`) / **`Kd = 0.72 nM`** | **214× more potent** | `PMID:25283554` / `PMID:38814086` |
| **hMOR (`CHEMBL233`)** | CHO, `[3H]DAMGO` binding | `Ki = 5.99 nM` (`MOR/KOR = 25×`) | **25.7× more potent** | `CHEMBL3992519` / `PMID:28051300` |
| **hDOR / `OPRD1` (`CHEMBL236`)** | CHO agonist / Binding `Kd` | `EC50 = 74.1 nM` (`Emax 55.2%`) / `Kd = 115.9 nM` | **2.1× / 1.3× more potent** | `PMID:25283554` / `PMID:38814086` |
| **hOX1R (`CHEMBL5113`)** | CHOK1 antagonist binding | `Ki = 250 nM` (`pCh 6.60`) | **0.62× (comparable)** | `CHEMBL3992519` / `PMID:28051300` |
| **de-CPM metabolite (hKOR)** | Radioligand binding | `Ki = 5.95 nM` (24× weaker than parent) | **25.9× more potent** | `PMID:22981641` |
| **p38 / ERK1/2 (`CHEMBL2094115`/`4040`)** | Downstream phosphorylation* | `EC50 = 5.2 nM` / `0.55 nM` | Signaling readout, not kinase binding | `CHEMBL4406853` / `PMID:31550662` |

*\*Note:* ChEMBL `CHEMBL5131431` (`PMID:35007722`) also records `hKOR Ki = 0.019 nM` / `hMOR Ki = 0.7 nM`, though its curated radioligand text swaps `DPDPE`/`U-69,593` labels. **Key SAR:** 17-N-cyclopropylmethyl, 6β-amide-furan, and phenolic 3-OH anchor high-affinity KOR binding (`PMID:23448474`, `PMID:36906681`); the 14-OH tunes 6-amide orientation affecting KOR vs. OX1R selectivity (`PMID:35007722`).

---

## 4. Human Pharmacokinetics, Metabolism & Free-Concentration Math

| PK Parameter | Verified Human Value (HD Patients, Oral HCl) | Notes / Source |
| :--- | :--- | :--- |
| **Clinical Regimen** | **`2.5–5 µg/day` PO** (soft cap or ODT) | `PMID:19926718`, `PMID:22868684`, `PMID:33201326` |
| **Single Dose `2.5 µg`** | `Cmax = 3.15 pg/mL` (**`6.61 pM`** / `0.0066 nM`), `Tmax = 4.25 h`, `t1/2 = 14.21 h` | `PMID:26005355` (`PMC4433050`) |
| **Single Dose `5 µg`** | `Cmax = 6.51 pg/mL` (**`13.66 pM`** / `0.0137 nM`), `Tmax = 3.0 h`, `t1/2 = 14.03 h` | `PMID:26005355` (`PMC4433050`) |
| **Repeated `2.5 µg/d` (Day 12)** | `Cmax = 5.70 pg/mL` (**`11.96 pM`** / `0.0120 nM`), `Tmax = 4.14 h`, `t1/2 = 25.33 h` | `PMID:26005355` (`PMC4433050`) |
| **Repeated `5 µg/d` (Day 12)** | **`Cmax = 10.25 pg/mL` (`21.51 pM` / `0.0215 nM`)**, `Tmax = 3.86 h`, `t1/2 = 28.34 h` | `PMID:26005355` (`PMC4433050`) |
| **Oral Bioavailability (`%F`)** | **Human absolute `%F`: not retrieved** in open-access sources (mouse PO `~70%`, `PMID:41408869`) | Delivery check: already orally active |
| **Plasma Protein Binding (`fu`)** | **Human `fu`: not retrieved** in open-access sources (sensitivity analysis below) | Data gap — no value assumed |
| **Metabolism / First-Pass** | **Phase I:** `CYP3A4` (major), `CYP2C8`/`CYP2C19` (minor) → `de-CPM` (`PMID:22581509`). **Phase II:** phenolic 3-O-glucuronidation → `NFA-G` and `de-CPM-G` (inactive in vivo, `PMID:22981641`). | Hepatic clearance + dialyzed (`PMID:26005355`) |
| **Transporters & CNS / BBB** | **P-gp substrate** (no P-gp inhibition, `PMID:33201326`), yet **centrally penetrant** (CNS itch, insomnia, sedation, hallucinations; mouse brain entry confirmed `PMID:41408869`). | BBB-active |
| **Accumulation** | Steady state by week 2; BLQ 1 week post-cessation (`PMID:22868684`, `PMID:26005355`). | Dialyzable |

*Freebase MW `476.57 g/mol` used for molar conversions (`10.25 pg/mL = 19.98 pM` if assayed as HCl salt MW `513.03`).*

### 4.1 Free-Concentration (`Cmax,u`) vs. Predicted NLRP3 Affinity (`ΔG = -9.294 kcal/mol`)
Using `ΔG = RT ln(Kd)`: `conf1 (-9.368) = 135.9 nM`, `conf2 (-9.220) = 174.5 nM`, **consensus (`-9.294`) = `154.0 nM` (298.15 K) / `282.5 nM` (310.15 K)**.

| Assumed `fu` (sensitivity) | `Cmax,u` @ `5 µg/d` SS | Deficit vs. `154 nM` (`298 K`) | Deficit vs. `283 nM` (`310 K`) | Deficit vs. `1 µM` (realistic hit) | Linear Equiv. Dose for `154 nM` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `1.00` (ceiling, unbound) | `21.51 pM` (`0.0215 nM`) | **`7,159×`** | **`13,135×`** | **`46,495×`** | **`~35.8 mg/day`** |
| `0.50` | `10.75 pM` (`0.0108 nM`) | **`14,318×`** | **`26,270×`** | **`92,989×`** | **`~71.6 mg/day`** |
| `0.30` | `6.45 pM` (`0.0065 nM`) | **`23,863×`** | **`43,784×`** | **`154,982×`** | **`~119.3 mg/day`** |
| `0.10` | `2.15 pM` (`0.0022 nM`) | **`71,590×`** | **`131,352×`** | **`464,946×`** | **`~358.0 mg/day`** |
| `0.05` | `1.08 pM` (`0.0011 nM`) | **`143,180×`** | **`262,705×`** | **`929,893×`** | **`~715.9 mg/day`** |

*Note on formulation:* **Phytosome, liposomal, or sublingual delivery will NOT rescue nalfurafine** — oral dosing already achieves therapeutic KOR exposure, and the ceiling is **CNS opioid potency**, not GI absorption or solubility.

---

## 5. Clinical Safety, Toxicology & Regimen Fit

| Safety Domain | Verified Evidence | Assessment |
| :--- | :--- | :--- |
| **Black-Box / Regulatory Flags** | `black_box_warning = 0`, `withdrawn_flag = False` (ChEMBL); EMA Winfuran withdrawn for efficacy, not toxicity (`EMA/33514/2014`). | Clean at **`2.5–5 µg/d`** |
| **Clinical Trial & PMS ADRs** | **Phase III (`n=337`, 14 d):** ADRs `35.1%` (`5 µg`), `25.0%` (`2.5 µg`), `16.2%` (placebo); insomnia `24/226` (`PMID:19926718`). **China Ph III (`n=141`):** ADRs `49.1%` (`5 µg`) / `38.6%` (`2.5 µg`) / `33.3%` (placebo) (`PMID:36856148`). **52-wk (`n=211`):** ADRs `48.8%`; insomnia `19.4%` (`15.2%` in `PMC4433050`), constipation `7.1%` (`3.3%`), ↑prolactin `3.3%` (`0.9%`), d/c `6.2%` (`PMID:22868684`, `PMID:26005355`). **HD PMS (`n=3,762`):** ADRs `10.69%` (insomnia `3.38%`, constipation `0.90%`, somnolence `0.85%`, dizziness `0.61%`, nausea `0.35%`); psychiatric incl. hallucination `0.19%`, delirium `0.13%`, depression `0.11%`; serious abnormal hepatic function `0.08%`, cerebral infarction `0.16%`; **no dependence** (`PMID:29391822`). **CLD PMS (`n=1,186`):** ADRs `9.4%` (pre-marketing `61.4%`), serious `0.84%` (hepatic encephalopathy `n=4`, unconfirmed causality) (`PMID:35530746`). | Well tolerated at micro-dose; notable CNS/sleep signal |
| **Dose-Escalation Toxicity (Fatal Barrier)** | Single IM `40 µg` (~8× oral dose) triggers moderate CNS/behavioral effects. Escalation to `~36–716 mg/day` would saturate **CNS KOR** (sedation, dysphoria, CPA confirmed in mice at `0.06 mg/kg`, `PMID:41350553`, psychotomimesis) and **MOR** (`EC50 = 0.72 nM`, `Emax = 70%`: respiratory depression, coma, addiction/overdose). | **INSURMOUNTABLE** |
| **Endocrine / Other Risks** | ↑Prolactin (`0.9–3.3%` clinically; hyperalgesic priming in female mice, `PMID:36625833`), TSH variation (`0.5%`), corticosterone/diuresis (`PMID:34852633`, `PMID:43016735`), GnRH pulse suppression (`PMID:39096756`), reversible systemic hair loss case (`PMID:39401915`), sex-dependent JNK-mediated KOR inactivation (`PMID:40189004`). | Chronic endocrine liability |
| **hERG / QT / DILI / Genotox / Carc** | No clinically significant ECG changes in 52-wk HD trial (`PMID:26005355`). **Gap:** Quantitative hERG `IC50`, thorough QT, Ames/genotoxicity, 2-yr carcinogenicity, and reprotox summaries are not in retrieved open-access sources. | No overt signal at `5 µg/d`; formal tox unretrieved |
| **DDI & Cytotoxicity** | **CYP3A4** substrate (`PMID:22581509`) — strong inhibitors/inducers can shift picomolar exposure; P-gp substrate. No cytotoxic flag in ChEMBL/clinical use. | Moderate CYP3A4 DDI sensitivity |

**Active Clinical Trials (sample of 16 returned):** Completed Phase III `NCT01513161`, `NCT04711603`; Phase I/II `NCT01248650`, `NCT03002233`, `NCT00638495`, `NCT02659696`; Terminated Phase II `NCT01660243` (`MT-9938`); Recruiting/planned `NCT07098351`, `NCT07380113` (vs. anrikefon), `NCT07650851`, `NCT07769073`, `NCT07905976` (PD dyskinesia, `IMM02-KORA`). None target NLRP3 or aging.

---

## 6. Final Verdict & De-Risking Rationale

**Verdict: `REJECTED_CLINICAL_SAFETY`** (do not advance nalfurafine to MD simulation or wet-lab NLRP3 direct-binding repurposing). While safe at `2.5–5 µg/day` as a selective KOR antipruritic, nalfurafine is fundamentally **undoseable** for direct NLRP3 inhibition due to a **`>7,159×–143,180×` `Cmax,u`-to-`Kd` gap**, **cationic charge mismatch** against `ARG351`/`ARG578` of `PDB: 7PZC`, **`26×–6,159×` higher potency at human MOR/KOR** guaranteeing catastrophic CNS and respiratory toxicity far below direct NLRP3 engagement, **0 PubMed/ChEMBL direct hits**, and **weak cytokine inhibition** in vivo (`PMID:40596915`). Do **not** test de novo analogs preserving the morphinan KOR/MOR pharmacophore; prioritize dedicated, non-opioid NLRP3 chemotypes instead.