<!-- task_key=deep_red_team:15pgdh_CHEMBL583284:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 Deep Red-Team Dossier: `CHEMBL583284` vs 15-PGDH (`CHEMBL1293255`)

**Verdict:** `DOWNGRADE_RISK` (downgraded from Round 1 `PROMISING_NOVEL`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / gene `HPGD`, `UniProt P15428`, `CHEMBL1293255`)  
**Candidate:** `CHEMBL583284` — *5-fluoro-2-methoxy-N-(quinolin-3-yl)benzenesulfonamide*  
**SMILES:** `COc1ccc(F)cc1S(=O)(=O)Nc1cnc2ccccc2c1` | **InChIKey:** `OTPRETHMSRRHTI-UHFFFAOYSA-N`  
**Formula / MW:** `C16H13FN2O3S` / `332.36 g/mol` | **Prior Score:** Docking `-9.776 kcal/mol`; MD `STABLE_BINDER` (`RMSD 1.072 Å`, `-33.06 kcal/mol`); `max_tanimoto 0.2329`  

---

## 1. Executive Red-Team Summary

Round 1 rated `CHEMBL583284` `PROMISING_NOVEL` based on favorable Ro5/QED metrics (`QED 0.80`, `ALogP 3.18`, `TPSA 68.29 Å²`, `HBD 1`, `HBA 4`, `RTB 4`, `0` Ro5 violations), MD stability onto `NAD301_A`, and `>10 µM` inactivity in three ChEMBL assays. Deep multi-source red-teaming **refutes that benign profile on four fronts**:

1. **Disclosed 2009 Prior Art & Hit-to-Lead IP Wall (CoM Bar + Adjacent FTO):** `CHEMBL583284` is explicitly one of 22 compounds published in Dahl et al., 2009 (`PMID:19821572`, `DOI:10.1021/jm900383s`, `CHEMBL1154612`), eliminating new composition-of-matter (CoM) novelty. While no active 15-PGDH patent claims this scaffold, the active Sanford-Burnham Prebys TNAP patent family (`US9458147B2`, `US9884826B2`, `US10370333B2`; expiring `2033-02-21`) directly covers closely related `5-F-2-OMe` nicotinamides and `5-Cl/5-CF3` `quinolin-3-yl` congeners, severely constraining H2L expansion.
2. **Severe Close-Analog Selectivity Cliff (`TNAP / ALPL`, `CHEMBL5979`):** All **11** ChEMBL analogs at Tanimoto `≥ 0.70` (`0.704–0.792`) are from the **tissue-nonspecific alkaline phosphatase (TNAP)** sulfonamide series, with potency down to **`IC50 = 6.0 nM`** (`PPi` assay `CHEMBL4186501`). Crucially, `CHEMBL583284` was only tested in COS1/luminescent assays (`>10 µM`) and was **never tested in the `PPi` biochemical assay**, where close congeners shift **13–300× more potent** (and `5-F-2-OMe` nicotinamide `CHEMBL4217036` hits TNAP at **`19 nM`** `PPi` / **`109 nM`** whole blood).
3. **Zero Experimental Target/PK/Safety Evidence & Structural Flatness:** No `15-PGDH` bioactivity, PK, `f_u`, hERG, CYP, Ames, or DILI data exist for `CHEMBL583284` (PubChem returned HTTP 429 on both pre-fetch and live retry). Its very low `Fsp3` (`1/16 = 0.0625`, 3 aromatic rings) increases scoring-function bias, CYP/solubility risks, and contains a latent `3-aminoquinoline` motif (known **aldehyde oxidase** substrate, `PMID:28884164`).
4. **Target-Level Oncogenic Risk vs Clinical Bar:** `15-PGDH` (`HPGD`) is a validated gastrointestinal tumor suppressor (`PMID:15574495`, `PMID:16880406`, `PMID:19470469`) and its inhibition expands *Kras*-driven pancreatic neoplasia (`PMID:30250298`). Advancing an unvalidated catalog sulfonamide carries unfavorable risk–benefit relative to clinical benchmark `MF-300` (`NCT07613684`, `NCT07921420`).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

| Patent / Pub | Assignee / Source | Status & Est. Expiry | Scope & Relevance to `CHEMBL583284` | FTO / Novelty Impact |
| :--- | :--- | :--- | :--- | :--- |
| **`PMID:19821572`** (`CHEMBL1154612`) | Sanford-Burnham / Millan (*J. Med. Chem.* 2009) | Published prior art (`2009`) | Discloses `CHEMBL583284` (1 of 22 compounds; TNAP `IC50 > 10 µM` COS1). | **Bars CoM novelty** on `CHEMBL583284` per se; only method-of-use/formulation IP possible. |
| **`US9458147B2`** | Sanford-Burnham Prebys | **Active**; exp `2033-02-21` | CoM `Formula I` sulfonamides (`R1/R4` incl. `-F, -Cl, -Br, -OMe`; `A` = phenyl, 5/6-ring heteroaryl, e.g., `5-F-2-OMe-N-pyridin-3-yl`). Text shows `exact_name=0`, `quinolin=0` in claims (`97` in spec). | **Moderate/High H2L risk.** Claims image `"wherein A is selected from:"` requires counsel verification to confirm `quinolin-3-yl` exclusion; `pyridin-3-yl` swaps infringe. |
| **`US9884826B2`** | Sanford-Burnham Prebys | **Active**; exp `2033-02-21` | Method of inhibiting TNAP in vascular calcification / **osteoarthritis** / ankylosis using `Formula I`. `exact_name=0`, `quinolin-3-yl=97` in spec. | **Overlap risk in OA indication** if `Formula I` image covers `quinolin-3-yl` or if optimized analogs hit TNAP. |
| **`US10370333B2`** (`CHEMBL5727238`) | Sanford-Burnham Prebys | **Active**; exp `2033-02-21` | Method of treating pathological/vascular calcification (`Formula I`). `163` unique ChEMBL mols incl. `16` `quinolin-3-yl` (`CHEMBL1569928`, `CHEMBL4215759`, etc.) and `3` `5-F-2-OMe` pyridines. | **Active adjacent IP** (`WO2013126608A1` ceased `2014-08-22`). Not blocking `15-PGDH` aging use directly, blocks TNAP repurposing & many analogs. |
| **`WO2021113512A1` / `WO2024030976A2`** | Stanford / Voyager | Pending / published PCTs | BBB-transport modulation referencing `CHEMBL567850` (`MLS-0038949`, CAS `496014-13-2`) as ALPL/TNAP inhibitor. | Secondary use risk only; confirms active commercial interest in `quinolin-3-yl` benzenesulfonamides. |
| **`US9790233B2`** | Case Western Reserve Univ. | **Active**; exp `2033-04-16` | Thiazolyl-fused `15-PGDH` inhibitors (`SW033291` series). `5F2OMe=0`, `quinolin-3-yl=0`. | **Clear** on CoM; check broad method claims for tissue regeneration if pursued commercially. |
| **`US10301320B2`** (`CHEMBL5727011`) | UK / CWRU / UT System | **Active** (granted `2019-05-28`, pri `2012-04`) | `15-PGDH` modulators; contains **`CHEMBL5889147`** (`IC50 = 427 nM`), the **only** sulfonamide `<1 µM` in all 785 `CHEMBL1293255` `IC50`/`Ki` records (structurally distinct tertiary `N`-substituted `4-OMe` benzenesulfonamide). | **Clear structurally**, but broad target-use claims should be counsel-reviewed. |
| **`US11345702B1`** / `WO2023078461` | Myoforte / Epirium Bio | **Active**; exp `2041-01-22` | `Formula IIq` (`5-/6-` to `10-`membered heteroaryl) `15-PGDH` inhibitors (`MF-300` program). `5F2OMe=0`, `quinolin-3-yl=1` (spec only). | **Clear** structurally; monitors competing aging/sarcopenia franchise. |
| **`US12577217B2`** | Kyorin Pharmaceutical | **Active**; exp `2043-04-02` | `15-PGDH` inhibitors (`WO2020160151A1` ceased `2021-07-31`). `5F2OMe=0`, `quinolin-3-yl=0`. | **Clear** structurally. |

**Bottom-line FTO assessment:** Not a literal `PATENT_BLOCK` for `15-PGDH` aging use (`exact_name = 0` in all inspected claims), **but** `CHEMBL583284` is **unpatentable as CoM (2009 prior art)** and sits immediately inside a dense, active Sanford-Burnham TNAP patent cluster (`exp 2033-02-21`). Note: `CHEMBL583284` has **no verified CAS number** in retrieved primary sources (web hits for `1135121-33-3` were verified to map to a pyrazole-benzenesulfonamide and were rejected).

---

## 3. ChEMBL Close-Analog Selectivity (`≥ 0.70` Tanimoto) & `15-PGDH` SAR Context

Across all `785` `IC50`/`Ki` nM records on human `15-PGDH` (`CHEMBL1293255`), **0 of the 12 molecules** (`CHEMBL583284` + 11 analogs at `≥ 0.70` Tanimoto) have ever been tested against `15-PGDH`. Furthermore, **potent `15-PGDH` inhibitors (`0.05–1.4 nM`)** are almost exclusively fused bicyclic heterocycles (`CHEMBL6170291`, `CHEMBL6151495`, `PMID:40104792`), `SW033291`/`SW209415` thieno[2,3-b]pyridine sulfoxides (`CHEMBL4061483` `Ki = 0.1 nM`, `CHEMBL4070789` `Ki = 0.06 nM`, `PMID:28398755`, `PDB:8CVN`), or benzamide/indolyl piperidine carboxamides (`CHEMBL5915247` `IC50 = 0.5 nM`, `US11345702B1`). Only **1** sulfonamide (`CHEMBL5889147`, `IC50 = 427 nM`) hits `<1 µM`.

| ChEMBL ID | Sim | Change vs `CHEMBL583284` | TNAP `COS1`/Lum `IC50` (nM) | TNAP `PPi` `IC50` (nM) | TNAP Whole Blood `IC50` (nM) | Other Notable Assay Data |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL583284`** | `1.000` | **`5-F, 2-OMe` (candidate)** | `>10,000` | **NOT TESTED** | **NOT TESTED** | GAPDH `>10 µM` (inconc.) |
| `CHEMBL567850` | `0.792` | `2,5-diOMe` (`MLS-0038949`, CAS `496014-13-2`) | `125–270` (`Ki 340–590`) | **`15.0`** | `6,140` | Rat sc `Cmax 4.36 µM`; SMN2 `158.5 nM` (inconc.); TDP1 `23.1 µM` (act.); Vero `CC50 >40 µM` (act. flag); IAP/PLAP/GCAP `>100 µM` |
| `CHEMBL571720` | `0.792` | `5-Me, 2-OMe` | `649–650` | — | — | RLM stab `48%`, PAMPA `7%`, Sol `71.6 µg/mL`, GAPDH `>100 µM` |
| `CHEMBL1569928` | `0.776` | `5-Cl, 2-OMe` | `1,850` | **`6.0`** | `4,510` | `US10370333B2` (`id=818149`) `<100 nM`; GAPDH `>10 µM` |
| `CHEMBL569639` | `0.776` | `5-Br, 2-OMe` | `91–141` | **`6.0`** | `>20,000` | RLM stab `49%`, plasma `66%`, Sol `37.9 µg/mL`; β-glucuronidase `66.5 µM` (`CHEMBL4130423`) |
| `CHEMBL4215759` | `0.765` | `5-CF3, 2-OMe` | — | **`26.0`** | `>20,000` | `US10370333B2` (`id=818150`) `550 nM` |
| `CHEMBL5854631` | `0.760` | `5-Ph, 2-OMe` | — | — | — | `US10370333B2` (`id=818153`) `>1,000 nM` |
| `CHEMBL5894186` | `0.736` | `5-OCF3, 2-OMe` | — | — | — | `US10370333B2` (`id=818241`) `550 nM` |
| `CHEMBL4216295` | `0.731` | `5-CN, 2-OMe` | — | **`38.0`** | ND | `CHEMBL4184174` (`PMID:29174347`) |
| `CHEMBL1606455` | `0.731` | `5-COOMe, 2-OMe` | `>10,000` | — | — | `US10370333B2` (`id=818154`) `550 nM`; GAPDH `>10 µM` |
| `CHEMBL1731166` | `0.708` | `5-F, 2-OMe`, **naphth-2-yl** | `>100,000` | — | — | GCAP `>100 µM` (proves quinoline N is essential for TNAP) |
| `CHEMBL6060835` | `0.704` | `5-CONHMe, 2-OMe` | — | — | — | `US10370333B2` (`id=818155`) `<100 nM` |
| *Ref:* `CHEMBL4217036` | `<0.70` | **`5-F, 2-OMe`**, nicotinamide | — | **`19.0`** | **`109.0`** | Mouse PK (`CHEMBL4186503–8`): `CL 16.8 mL/min/kg`, `Vd 0.88 L/kg`, `t1/2 3.7 h` po |
| *Ref:* `CHEMBL4208605` | `<0.70` | `5-Cl, 2-OMe`, nicotinamide (**SBI-425**) | — | **`16.0`** | **`105.0`** | CYP3A4 `>30 µM`; IAP/PLAP `>80 µM`; hERG `>10 µM` (lit. panel); `CL 5.14 mL/min/kg`, `Vd 1.03 L/kg`, `t1/2 2.3 h`, `F 58%` |

**Key Structural / Pose Critique (`UniProt P15428`, `PDB:2GDZ`, `8CVN`):** The docked contact set (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD301_A`) maps to the SDR substrate cleft flanking `NAD+`, yet omits direct contact with the canonical catalytic dyad **`SER138`/`TYR151`**. Combined with `Fsp3 = 0.0625` (15/16 carbons aromatic/`sp2`), docking energy (`-9.776 kcal/mol`) risks over-rewarding π-stacking onto `NAD301_A` without capturing lid-closing entropy (`8CVN`).

---

## 4. PK, Unbound Exposure Math (`Cmax,u`), Safety & Structural Liabilities

No experimental PK, PPB (`f_u`), hERG, CYP, Ames, or DILI data exist for `CHEMBL583284`. Using **`CHEMBL567850` (sim `0.792`, `4.13 mg/kg` sc rat, `Cmax = 4,355.53 nM`)** as the closest validated chemotype surrogate (with `ALogP 3.18` acidic aryl sulfonamide typical `f_u = 0.02–0.10`, central estimate `0.05`):

* **Estimated `Cmax,u` (if matching `CHEMBL567850` exposure):** `4,355.53 nM × 0.05 = 218 nM` (range: `87 nM` at `f_u = 0.02` to `436 nM` at `f_u = 0.10`).
* **Off-target TNAP engagement risk (surrogate):** `Cmax,u / IC50(TNAP, PPi = 15 nM) = 218 / 15 = 14.5×` (range `5.8×–29.0×`). Even `Cmax,total / IC50(whole blood = 6,140 nM) = 0.71×` (~42% inhibition at peak). Because `CHEMBL583284` lacks `PPi` data, **systemic bone hypomineralization / osteomalacia & hepatic phospholipid/lipid disruption** cannot be ruled out.
* **Required `15-PGDH` potency threshold:** To achieve `≥90%` peak target coverage (`Cmax,u / IC50 ≥ 9`) without dose escalation beyond `~4 mg/kg` sc equiv., `CHEMBL583284` requires **`15-PGDH IC50 ≤ 24 nM`** (`≤ 10 nM` at `f_u = 0.02`).
* **hERG Redfern margin check (sensitivity):** Assuming SBI-425-like `hERG IC50 > 10 µM` (unmeasured for `CHEMBL583284`): at `Cmax,u = 218 nM`, margin is **`>45.9×`** (passes `30×` threshold). **However**, if `CHEMBL583284` turns out to be only `500 nM` active on `15-PGDH` and requires `Cmax,u ≈ 4.5 µM` (20× higher), the hERG margin collapses to **`<2.2×`** (critical QT/TdP liability).
* **ChEMBL PK mass-balance QC alert (`CHEMBL4184174`):** For `CHEMBL4217036` (`5-F-2-OMe` nicotinamide, `10 mg/kg po`), `Vd = 0.88 L/kg` and `CL = 16.8 mL/min/kg` (`1.01 L/h/kg`) predict `t1/2,iv = 0.693 × 0.88 / 1.01 = 0.60 h` (vs `3.7 h` po — flip-flop/nonlinear absorption) and `AUC_iv = 10 / 1.01 = 9.9 µg·h/mL` (vs reported `141 µg·h/mL` and `Cmax 63 µg/mL = 194 µM` — likely a `10×` or dose curation mismatch). Similarly, `CHEMBL4208605` `t1/2,iv = 2.31 h` matches `2.3 h`, but `AUC_iv = 32.4 µg·h/mL` vs reported `848 µg·h/mL` (`521 µM` `Cmax`). **Do not rely uncritically on raw ChEMBL `Cmax` fields.**

### Comprehensive FTO & Liability Matrix

| Liability Domain | Finding / Evidence Basis | Risk Level | Mandatory Mitigation / Assay Gate |
| :--- | :--- | :---: | :--- |
| **Patent / CoM Novelty** | Disclosed in `PMID:19821572` (`2009`); active neighboring TNAP IP `US9458147B2` / `US9884826B2` / `US10370333B2` (`exp 2033-02-21`). | **HIGH** | Patent counsel review of `US9458147B2` `"wherein A is..."` drawing; scaffold-hop away from `pyridin-3-yl` sulfonamides for new CoM. |
| **TNAP (`ALPL`) Selectivity** | `11/11` analogs `≥0.70` Tanimoto hit TNAP (`6–650 nM`); `CHEMBL583284` untested in `PPi` (`CHEMBL4186501`). | **HIGH** | Run human `TNAP PPi` + whole-blood `pNPP` (`IC50` target **`>10 µM`**, `>100×` vs `15-PGDH`); check IAP/PLAP/GCAP. |
| **Primary Target (`15-PGDH`)** | Computational only; `0` sulfonamide quinolin-3-yl actives; `SER138`/`TYR151` not directly contacted. | **HIGH** | Orthogonal biochemical `15-PGDH` (NAD+ turnover + SPR/DSF to exclude aggregation), counter-screen vs SDR family (`11β-HSD1`, `GAPDH`), plus cellular `PGE2` ELISA. |
| **Structural / Reactive Alerts** | ChEMBL `Hetero_hetero` (generic `S–N`); `Fsp3 = 0.0625`; latent **`3-aminoquinoline`** (AO substrate, `PMID:28884164`, potential heteroaromatic amine alert). `5-F` blocks *para*-to-OMe hydroquinone formation, but *O*-demethylation/defluorination possible. | **MODERATE–HIGH** | HLM + rat/human hepatocytes with **±AO inhibitor** (hydralazine/raloxifene) and **GSH/KCN trapping**; kinetic solubility at pH 7.4; dynamic light scattering (aggregation). |
| **AMES / Genotoxicity** | Unmeasured. `3-aminoquinoline` hydrolysis/metabolic release warrants scrutiny (literature notes atypical non-synergistic Ames behavior vs 2-/8-isomers, yet sulfonamide cleavage + N-oxidation untested). | **MODERATE** | GLP-ready mini-Ames (`TA98/TA100/TA1535/TA1537 ±S9`) + micronucleus before in vivo repeat dosing. |
| **hERG / QT Prolongation** | Unmeasured for `CHEMBL583284` (SBI-425 clean `>10 µM`); neutral/weakly acidic sulfonamide reduces basic-amine risk, but flat lipophilicity (`ALogP 3.18`) requires testing. | **MODERATE** | Automated patch-clamp hERG `IC50` (require **`IC50 / Cmax,u ≥ 30×`**; ideally `>15–30 µM` like `15-PGDH` lead benchmarks). |
| **DILI / CYP / Off-Targets** | Unmeasured; analogs show variable RLM stability (`48–78%`), `CHEMBL567850` flagged in `TDP1` (`23 µM`), `SMN2` (`159 nM` inconc.), Vero `CC50 >40 µM`. | **MODERATE** | CYP `1A2/2C9/2C19/2D6/3A4` (±TDI), HepG2/primary hepatocyte cytotoxicity (`CC50`), Cerep/Eurofins 44-target safety panel. |
| **On-Target `15-PGDH` Biology** | `HPGD` loss drives **7.6×** colon tumors (`PMID:16880406`), blocks celecoxib prevention (`PMID:19470469`), expands *Kras* PDAC (`PMID:30250298`). Note: `SW209415` did not accelerate leukemia/myeloma xenografts; `MF-300` Phase 1 (`NCT07613684`, `n=100`, `75–800 mg` SAD, `75–200 mg` QD×5d MAD, `t1/2 12.2–15.9 h`) had no SAEs and advances to Phase 2b (`NCT07921420`, `75/200 mg` QD×24w sarcopenia). | **HIGH (chronic)** / **MOD (pulse)** | **Favor pulse/intermittent or local intra-articular dosing** (e.g., OA cartilage, `PMID:41308124`) over lifelong systemic inhibition; exclude high-risk GI adenoma/CRC/PDAC populations. |
| **Fluorescence / Assay Risk** | Unlikely PAINS (`0` alerts), but quinoline ring can emit UV/blue fluorescence (potential interference in NADH `340/460 nm` assays!). | **MODERATE** | Always confirm `15-PGDH` activity with **orthogonal LC-MS `PGE2`/`15-keto-PGE2`** readout (not fluorescence/NADH absorbance alone!). |

---

## 5. Final Recommendation & Go/No-Go Decision Gate

Do **NOT** advance `CHEMBL583284` into in vivo studies or treat it as a clean novel hit. Run a minimal `~$5–8k` Go/No-Go triage panel first:
1. **Orthogonal `15-PGDH` potency** (biochemical + LC-MS `PGE2 → 15-keto-PGE2`, avoiding NADH fluorescence artifact) — **GO only if `IC50 ≤ 500 nM` (`LE ≥ 0.35`)**.
2. **Counter-screen human `TNAP PPi` + whole blood** — **NO-GO if `TNAP IC50 < 1 µM` or `< 30×` selective vs `15-PGDH`**.
3. **Human/rat liver microsomes ± AOX check + GSH trapping + `f_u` + solubility** and **hERG / CYP3A4 / mini-Ames** prior to any scaffold-hop medchem away from the `US9458147B2` series (exp `2033-02-21`).

*(Data transparency note: PubChem REST API returned HTTP 429 during both pre-fetch and live retry; RDKit was unavailable locally, so `Fsp3` was counted directly from `C16H13FN2O3S` connectivity and similarity/alert fields came directly from ChEMBL REST API v36.)*