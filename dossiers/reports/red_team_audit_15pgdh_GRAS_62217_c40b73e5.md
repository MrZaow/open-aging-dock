<!-- task_key=red_team_audit:15pgdh_GRAS_62217 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit — β-Naphthyl Anthranilate (`15pgdh_GRAS_62217`)

**Verdict:** `DOWNGRADE_RISK` (downgraded from `UNCERTAIN_NEEDS_DATA`)  
**Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for oral/OTC anti-aging dosing; safe only as **trace food flavoring / fragrance**)  
**Target:** Human 15-PGDH (`HPGD`/`SDR36C1`, EC `1.1.1.141`, UniProt `P15428`, 266 aa, catalytic `Tyr151`; `CHEMBL1293255`; PDB `2GDZ`, `8CWL`, `8FD8`, `9PFL`)

---

## 1. Executive Challenge to Prior Verdict

The prior `UNCERTAIN_NEEDS_DATA` verdict flagged missing IC50/Ki, MD, and human PK for this `-10.133 kcal/mol` docking hit, but **missed four decisive red flags**:

1. **Analog screening undermines potency:** `CHEMBL3185451` has 0 ChEMBL bioactivities (Tanimoto `0.1692` vs known 15-PGDH leads), yet its **56.1%-sim analog `CHEMBL1410875`** (`4-acetamidophenyl 2-aminobenzoate`) failed confirmation in the **PubChem HPGD/15-PGDH qHTS (`CHEMBL1614038`, AID 2429/2407/2427): Potency = 28,183.8 nM (28.2 µM), `Inconclusive`**.
2. **Assay-interference signature:** **`CHEMBL1407906`** (`2-naphthyl benzoate`, **60.0% sim**) actively inhibits **firefly luciferase (`CHEMBL5567`, 2.39 µM)** and flags **10 `Inconclusive` records across 7 named + Unchecked qHTS targets** (`CHEMBL1201862`: TDP1 8.9 µM, Tau 14.1 µM, FTL 14.1 µM, Menin/MLL 28.2 µM, NRF2 25.9 µM, ATAD5 23.1–25.9 µM, Geminin 3.7 µM).
3. **Ester lability & structural alerts:** ChEMBL triggers **3 alerts**: `Dundee: aniline`, `Dundee: phenol ester`, and `MLSMR: Ester`. Rapid first-pass hydrolysis liberates stoichiometric **2-naphthol** (`CHEMBL14126`), collapsing MoS to **~10× at 500 mg/d** vs rat NOEL (`40 mg/kg/d`) and introducing CYP1A2 inhibition (`IC50 = 17 µM`) and hemolysis/G6PD risk.
4. **On-target CRC metastasis paradox:** `15-PGDH` is a colonic tumor suppressor; `SW033291` increased PGE2, EMT markers (`N-cadherin`, `Snail`, `Twist2`), HCT116 invasion, and **colon cancer liver metastasis** (`PMID:36288851`).

---

## 2. Chemical Identity, Properties & Alerts

| Parameter | β-Naphthyl Anthranilate | 2-Naphthol | Anthranilic Acid | SW033291 (Benchmark) |
| :--- | :--- | :--- | :--- | :--- |
| **ChEMBL / CAS** | `CHEMBL3185451` / `63449-68-3` | `CHEMBL14126` / `135-19-3` | `CHEMBL14173` / `118-92-3` | `CHEMBL4061483` / Tool probe |
| **SMILES** | `Nc1ccccc1C(=O)Oc1ccc2ccccc2c1` | `Oc1ccc2ccccc2c1` | `Nc1ccccc1C(=O)O` | `CCCC[S+]([O-])c1sc2nc(-c3cccs3)cc(-c3ccccc3)c2c1N` |
| **MW / ALogP** | `263.30` / `3.64` | `144.17` / `2.55` | `137.14` / `0.97` | `412.61` / `6.18` |
| **TPSA (Å²) / HBD / HBA** | `52.32` / `1` / `3` | `20.23` / `1` / `1` | `63.32` / `2` / `2` | `61.97` / `1` / `5` |
| **QED / Phase** | `0.44` / `None` (`oral=False`) | `0.60` / `-1.0` | `0.57` / `None` | `0.38` / Preclinical |
| **Alerts (ChEMBL)** | `aniline`; `phenol ester`; `Ester` | `0` | `aniline` | N/A |
| **15-PGDH (`CHEMBL1293255`)** | **0 records** | **0 records** | **0 records** | `Ki = 0.1 nM`; `IC50 = 1.23–2.53 nM` |

*InChIKey:* `YJFCKXVXEKHSEC-UHFFFAOYSA-N` | *PubChem:* `CID 62217` (REST API HTTP 429 during audit; verified via secondary indexing/task metadata) | *Flavor IDs:* `FEMA 2767`, `JECFA 1544`, `FLAVIS 09.801`, `EINECS 264-155-8`, FDA `21 CFR § 172.515`. OpenFDA drug label: HTTP `404`. ClinicalTrials.gov: `0` trials.

---

## 3. Novelty & Clinical 15-PGDH Landscape

* **PubMed / EuropePMC:** **0 publications** link β-naphthyl anthranilate (`63449-68-3` / `FEMA 2767`) to `15-PGDH`, aging, or sarcopenia. Only two regulatory entries exist: RIFM (`PMID:32640363`, `DOI:10.1016/j.fct.2020.111531`, *Food Chem Toxicol* 144 Suppl 1, 2020:111531) and EFSA FGE.96 (`PMC13093198`, *EFSA J* 2011; 9(12)). No patents claim it for `15-PGDH`.
* **Target & clinical bar:** `15-PGDH` inhibition regenerates marrow/liver/colon (`PMID:26068857`, *Science* 2015) and aged mouse muscle (`PMID:33303683`, *Science* 2021). Across **785 `IC50`/`Ki` (nM) records** in `CHEMBL1293255`, leads achieve `0.05–0.1 nM` (`CHEMBL6170291`, `CHEMBL6151495`, `SW033291` `PMID:28398755`; oral quinoxaline amides `PMID:36322935`; bicyclics `PMID:40104792`; qHTS/SAR `PMID:21072165`, `PMID:24360556`, `PMID:25834895`). Epirium Bio's **`MF-300`** completed Phase 1 (`NCT07613684`, `PMC12762834`: SAD 75–800 mg, MAD 75–200 mg QD×5d, `Tmax` 1.17–2.58 h, `t1/2` 12.2–15.9 h, urinary PGE2↑/PGE-MUM↓) and plans Phase 2 sarcopenia (`NCT07921420`, `NOT_YET_RECRUITING`, est. Jan 2027). Reviews (`PMID:43176735`, `PMID:43017731`) confirm oral 15-PGDH blockers remain prescription-grade investigational drugs.

---

## 4. Selectivity & Off-Target Findings

* **`CHEMBL1410875` (56.1% sim):** `15-PGDH` qHTS `28.2 µM` (`Inconclusive`, `CHEMBL1614038`); also `Inconclusive` on `HSD17B10` (`31.6 µM`), `KDM4E` (`31.6 µM`), `ALDH1A1` (`20.0 µM`).
* **`CHEMBL1407906` (60.0% sim):** Active on firefly luciferase (`CHEMBL5567`, `2.39 µM`); `10` `Inconclusive` records across `7` named + Unchecked qHTS targets (`CHEMBL1201862`).
* **2-Naphthol (`CHEMBL14126`):** `0` records vs `15-PGDH` or `hERG` (`CHEMBL240`); inhibits **`CYP1A2` (`CHEMBL3356`, `IC50 = 17 µM`)**, `CYP2A5` (`78 µM`), `CYP2A6` (`140 µM`); K562 `IC50 > 100 µM`.
* **Anthranilic acid (`CHEMBL14173`):** `0` records vs `15-PGDH`; tyrosinase `IC50 = 4.72–5.15 µM`; HEK293 `> 15 mM`; ABAT `> 5 mM`.
* **Neighbors:** Methyl anthranilate (`CHEMBL1493986`, 51.4% sim) hit `HSD17B10` (`31.6 µM`); naphthyl carbamate (`CHEMBL80252`, 50.0% sim) hit `FAAH1` (`18.3 µM`).

---

## 5. Oral PK, Hydrolysis & Free-Concentration Math

**No human `%F`, `fu`, or `Cmax` exist for `CHEMBL3185451`.** Phenolic aryl esters undergo rapid cleavage by gut/hepatic carboxylesterases (`CES1`/`CES2`) and plasma esterases (`PON1`/`BChE`). Stoichiometrically, **100 mg BNA (`0.380 mmol`) → 54.8 mg 2-naphthol + 52.1 mg anthranilic acid**.

**Sensitivity model (unmeasured; assumptions stated):**  
`Cmax,u (nM) = (F × Dose_mg / Vd_L) × (10^6 / MW) × fu` (`MW = 263.30`, `Vd = 70 L`, `fu = 0.02` [opt. `0.05`], intact `F = 0.01` [opt. `0.05–0.10`]).

| Oral Dose Scenario | `Cmax,tot` (nM) | `Cmax,u` (nM) | 2-Naphthol (mg/kg, 70 kg) | MoS vs NOEL (40 mg/kg) | vs `CHEMBL1410875` (28.2 µM) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Flavor (`0.05 mg/d`, F=1%, fu=0.02) | `0.0` | `0.00` | `0.0004` | `>100,000×` | `<10^-6×` |
| Flavor high (`0.5 mg/d`, F=1%, fu=0.02) | `0.3` | `0.01` | `0.004` | `>10,000×` | `<10^-5×` |
| `10 mg` (F=1%, fu=0.02) | `5.4` | `0.11` | `0.08` | `511×` | `4×10^-6×` |
| `100 mg` (F=1%, fu=0.02) | `54.3` | `1.09` | `0.78` | `51×` | `4×10^-5×` |
| `100 mg` opt. (F=5%, fu=0.05) | `271.3` | `13.56` | `0.78` | `51×` | `0.0005×` |
| `500 mg` (F=1%, fu=0.02) | `271.3` | `5.43` | `3.91` | **`10.2×`** | `0.0002×` |
| `500 mg` opt. (F=10%, fu=0.05) | `2,712.9` | `135.65` | `3.91` | **`10.2×`** | **`0.005×`** |

At `100 mg` oral (`F=1%`, `fu=0.02`), reaching `Cmax,u ≥ IC50` demands **`IC50 ≤ 1 nM`** (comparable to `SW033291`), **>20,000×** more potent than `CHEMBL1410875` (`28.2 µM`). Even at `500 mg` optimistic PK, `Cmax,u` (`136 nM`) trails `28.2 µM` by **>200×** while releasing `274 mg` 2-naphthol (`Cmax,tot ≈ 1.36 µM` at `F_free=5%`, ~12.5× below `CYP1A2 IC50 = 17 µM`). **Liposomal/phytosome or sublingual delivery will NOT fix this**: systemic plasma/hepatic esterases still cleave the aryl ester, and `TPSA 52.3 Å²` already enables passive uptake/BBB entry.

---

## 6. Safety, Regimen Fit & Bioisostere Trap

* **Trace flavor ≠ oral drug:** JECFA `1544` (2005) found *"no safety concern at current levels of intake"* (no numerical ADI); RIFM (`PMID:32640363`) and Canada's Aromatic Amines assessment cover trace consumer exposure only.
* **2-Naphthol (OECD SIDS):** Rat oral `LD50` 1,320–1,960 mg/kg; 28-day rat: **adrenal weights↑ at ≥50 mg/kg/d**, **nephrotoxicity (creatinine/electrolytes) at 150 mg/kg/d**; OECD TG 415 repro/offspring **NOEL = 40 mg/kg/d** (`10.2×` MoS at 500 mg/d violates the 100× safety factor). Phase II `O`-glucuronidation/sulfation clears parent (`PMID:2517106` shows immature fetal capacity), but overload risks naphthoquinone/epoxide ROS, GSH depletion, DILI, **hemolysis/methemoglobinemia (G6PD deficiency)**, skin sensitization (OECD TG 406), and severe eye damage. Ames and *in vivo* micronucleus: negative; not classified as human carcinogen (mouse topical tumor promotion noted).
* **Anthranilic acid:** Endogenous tryptophan metabolite; low acute toxicity (rat `LD50` ~4,549–5,410 mg/kg), negative NCI/NTP carcinogenicity; `aniline` alert still warrants idiosyncratic DILI caution on intact parent.
* **On-target & cardiac/CNS:** `15-PGDH` loss promotes CRC EMT/metastasis (`PMID:36288851`); **no hERG/QT data** exist; low `TPSA` predicts CNS/BBB penetration.
* **Critical SAR trap:** Do **NOT** swap ester→amide via **`CHEMBL2263134`** (`Nc1ccccc1C(=O)Nc1ccc2ccccc2c1`, 52.5% sim) — amide cleavage releases **2-naphthylamine**, a human bladder carcinogen (`PMID:41372596`, `PMID:41285321`, `PMID:38787121`). Replace the **entire 2-naphthyl ring** (cf. `PMID:36322935`).

---

## 7. Lab / OTC Access & Next Step

`63449-68-3` is **not** a marketed OTC supplement or generic drug; it is a specialty bulk/RFQ aroma chemical (Parchem/Aladdin/Bide; not standard-stocked at Sigma-Aldrich). Do **not** advance as an OTC/human candidate. Only if salvaging the anthranilate pharmacophore for medchem, run an **orthogonal non-luciferase assay** (LC-MS PGE2/15-keto-PGE2 or UV NADH kinetics with `2-naphthol`/`anthranilic acid` controls + `SW033291` benchmark) plus plasma/S9 ester stability.

---

## 8. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Potency / Novelty** | 0 BNA records; 56%-sim `CHEMBL1410875` `Inconclusive` (28.2 µM) | **High** | `CHEMBL1614038` (AID 2429); EuropePMC (`0`) |
| **Assay Interference** | 60%-sim `CHEMBL1407906` hits luciferase (2.39 µM) + 7+ qHTS targets | **High** | `CHEMBL5567`, `CHEMBL1201862` |
| **Oral PK / Hydrolysis** | Labile aryl ester; no human PK; `Cmax,u` ~1 nM at 100 mg (model) | **Critical** | `phenol ester` / `Ester` alerts; §5 math |
| **2-Naphthol Toxicity** | `54.8 mg/100 mg`; `10.2×` MoS at 500 mg; renal/adrenal; G6PD; `CYP1A2` 17 µM | **Critical** | `CHEMBL14126`, `CHEMBL3356`; OECD SIDS |
| **Structural Alerts / DILI** | `Dundee: aniline`; redox/GSH risk; no hERG/QT data | **High** | ChEMBL alerts; `PMID:32640363` |
| **On-Target Cancer Risk** | `15-PGDH` tumor suppressor; blockade drives CRC metastasis | **Critical** | `PMID:36288851` (`SW033291`) |
| **Bioisostere Trap** | Ester→amide (`CHEMBL2263134`) risks **2-naphthylamine** release | **Critical** | `PMID:41372596`, `PMID:41285321`, `PMID:38787121` |
| **Regulatory / Access** | Flavor-only (`21 CFR § 172.515`, `JECFA 1544`, no ADI); no trials/OTC | **High** | `CT.gov` (`0`), OpenFDA (`404`), `PMC13093198` |