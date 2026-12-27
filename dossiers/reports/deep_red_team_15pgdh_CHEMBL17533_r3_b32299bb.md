<!-- task_key=deep_red_team:15pgdh_CHEMBL17533:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL17533`

**Verdict: `DOWNGRADE_RISK`** | **Target:** 15-PGDH (`HPGD`, `UniProt:P15428`, `CHEMBL1293255`) | **Candidate:** `CHEMBL17533` / `CID 14548135` (`1,1,1-trifluoro-N-[3-(quinolin-2-ylmethylsulfanyl)phenyl]methanesulfonamide`; `AGFZARUDZBXHDL-UHFFFAOYSA-N`; `C17H13F3N2O2S2`, MW `398.43`)

## Executive Summary

Round 2 (`PROMISING_NOVEL`) misread `CHEMBL17533` as having *"benign CysLT1 (85% inhib) pharmacology vs sibling CHEMBL17809."* Verification refutes that premise on four grounds:

1. **Missed Phase 2 Analog & Inverted Selectivity:** ChEMBL `>=0.70` Tanimoto returned only self (`1` hit), missing **`CHEMBL17344` = ritolukast (`Wy-48,252`, `CID 60539`, CAS `111974-60-8`, Max Phase 2)**, the direct `-O-` bioisostere (sim **`0.636`**). In `PMID:2498516` (`CHEMBL1124479`), `CHEMBL17809` (`-3.0%`) is **inactive**, while `CHEMBL17533` is a **potent, orally active LTD4/CysLT1 antagonist** (`85%` ID, `97%` PO LTD4; `59%` PO OVA at `25 mg/kg`), matching ritolukast (`99%` ID, `100%` PO, `Ki 35 nM`).
2. **Mechanistic Self-Antagonism:** Ritolukast inhibits **PGE2 synthesis (`IC50 4.3 µM`)**, **COX (`TXB2 3.3–9.1 µM`)**, and **5-LO (`2.0–4.6 µM`)** (`PMID:2454830`, `CHEMBL1125472`). Similar activity in `CHEMBL17533` directly opposes 15-PGDH inhibition (elevating PGE2).
3. **Protonophore / ADME / Class Toxicity:** Fails **both Pfizer 3/75 criteria** (`ALogP 4.79 >3`, `TPSA 59.06 Å² <75`) and **GSK 4/400** (`ALogP >4`). Acidic triflanilides (`mefluidide` `CID 40896`: `pKa 4.6–4.78`) act as **mitochondrial OXPHOS protonophores** — *all* tested TFMS analogs uncoupled rat liver mitochondria (`RCI I50 <1` to `>1,000 µM`, `r = 0.97`, `PMID:8388210`). Add thioether S-oxidation, PFAS status, and CysLT1 class warnings (`montelukast` boxed neuropsychiatric warning; `zafirlukast` fatal DILI).
4. **No Wet-Lab 15-PGDH Data & Chronic On-Target Risk:** `0` measured 15-PGDH records (docking `-10.133 kcal/mol`, MD `RMSD 2.99 Å`). `HPGD` is a **colon tumor suppressor** (`7.6×` tumors in `Hpgd-/- ApcMin`, `PMID:16880406`); recessive loss causes **PHOAR1** (`PMID:18500342`), requiring intermittent/local dosing.

**Why `DOWNGRADE_RISK` (not `PATENT_BLOCK`):** `CHEMBL17533` is **1989 public-domain prior art** (`PMID:2498516`), so exact CoM is unpatentable and 1980s Wyeth CoM patents would be expired; no exact-structure 15-PGDH patent was verified. Active method-of-use and bicyclic IP remain dense, warranting formal FTO review.

## 1. Patent / FTO & Prior-Art Landscape

| Patent / Prior Art | Year | Scope / Authors | FTO Relevance |
| :--- | :---: | :--- | :--- |
| `PMID:2498516` (`10.1021/jm00126a006`) | 1989 | Musser et al., Wyeth (`CHEMBL1124479`) | Exact disclosure of `CHEMBL17533`/`Wy-48,252`; CoM unpatentable, expired (~2009). |
| `US-9790233-B2`, `US-10301320-B2` | 2017–19 | Modulating 15-PGDH (`CHEMBL5726509`/`CHEMBL5727011`) | Broad tissue-repair method-of-use watch (`63`/`81` records). |
| `US-9789116-B2`, `US-10869871-B2` | 2017–20 | SDR modulators (`CHEMBL5726493`/`CHEMBL5728183`, SW033291) | Distinct thieno[2,3-b]pyridine CoM; audit method claims (`288` records each). |
| `US-11345702-B1` (`CHEMBL5729136`) | 2022 | PGDH inhibitors/methods (`129` records, `0.5–0.6 nM`) | Distinct scaffold (`CHEMBL5915247`/`CHEMBL5856725`); active US IP. |
| `WO2010129712` / `US2010284989` | 2010 | Markowitz & Bertagnolli — colon cancer | Tumor-suppressor prior art. |
| `US2011269954` / `EP2383263` / `WO2010077101` | 2010–11 | Cho et al. — TZD 15-PGDH inhibitors | Distinct TZD scaffold. |
| `WO2004073594` / `EP1594438` / `US7705041` | 2004–10 | Michelet & Commo — dermal/hair (`FR2881427`, 2006) | Cosmetic/pigmentation claims. |
| `PMID:40104792` (`CHEMBL6115043`) | 2025 | Rong & Liang — 5,6-/6,6-bicyclic modulators | Active IP (`IC50 0.05–0.30 nM`, `CHEMBL6151495`/`CHEMBL6170291`). |
| `NCT07613684` / `NCT07921420` | 2025–26 | Epirium Bio **`MF-300`** (Ph1 done; Ph2 **sarcopenia**) | Lead clinical competitor (`PMID:42398271`, `PMID:43176735`). |

*FTO Gap:* Google Patents XHR (`503`), PubChem SDQ (`404`), and `search_web` (`429`) were unavailable; data derive from EuropePMC `SRC:PAT`, ChEMBL patents, PubChem PUG-REST, and CT.gov v2. Attorney USPTO/EPO/WIPO Markush & method-claim clearance is required before spend.

## 2. ChEMBL Close-Analog SAR (`>=0.70` Blind Spot)

Similarity hits: `1` (`>=70%`, self), `4` (`>=60%`), `9` (`>=50%`), `30` (`>=40%`). Morgan fingerprints penalize `-S-` vs `-O-`, hiding **`ritolukast`**:

| ChEMBL ID | Name (Phase) | Sim | Change vs `CHEMBL17533` | ALogP / MW | Bioactivity (`CHEMBL1124479` unless noted) |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **`CHEMBL17533`** | Catalog (`CID 14548135`) | `100%` | `3-meta`, `-S-`, `2-quin`, `-CF3` | `4.79` / `398.43` | **LTD4 `85%` ID, `97%` PO**; OVA PO `59%` (`25 mg/kg`). `0` 15-PGDH. |
| `CHEMBL440459` | Catalog (`CID 14548140`) | `66.1%` | `-CF3`→`p-tolyl` | `5.64` / `420.56` | LTD4 ID `25 mg/kg`: `10%` (acidic pKa required). |
| `CHEMBL17020` | Catalog (`CID 14548136`) | `64.2%` | `3-meta`→`2-ortho` | `4.79` / `398.43` | LTD4 ID `25 mg/kg`: `-5%` (strict meta vector). |
| **`CHEMBL17344`** | **Ritolukast (`Wy-48,252`, Ph2)** | `63.6%` | **`-S-`→`-O-` isostere** | `4.08` / `382.36` | LTD4 **`99%` ID, `100%` PO**, `ID50 0.1 mg/kg`, **`Ki 35 nM`**, `pKB 7.6–7.8`; **5-LO `2.0–4.6 µM`, COX `3.3–9.1 µM`, PGE2 `4.3 µM`**; `F 49–102%`, `t1/2 0.5–17.7 h`. |
| `CHEMBL17937` | `Wy-48,090` | `55.9%` | `-O-`, naphthyl | `5.23` / `432.42` | LTD4 `99%` ID, `98%` PO (`pKB 7.04`); **5-LO `230 nM`**, COX `11.9 µM`. |
| `CHEMBL17774` | Catalog | `50.8%` | `-O-`, `2-quinoxalinyl` | `3.47` / `383.35` | LTD4 `96%` ID, `97%` PO; OVA `78%` ID, `23%` PO. |
| `CHEMBL17809` | *Prior sibling* | `46.8%` | `-O-`, **`3-quinolyl`** | `4.08` / `382.36` | LTD4 ID `25 mg/kg`: **`-3.0%`** (inactive regioisomer). |

CysLT1 drugs (`CHEMBL787`, `CHEMBL603`, `CHEMBL21333`, `CHEMBL15177`) have `0` 15-PGDH records. No ritolukast discontinuation reason was found in EuropePMC/CT.gov (`0` trials).

## 3. Physicochemistry, `pKa`/`LogD7.4`, Alerts & Binding Site

- **Descriptors:** `ALogP 4.79` (ChEMBL) / `XLogP 4.40` (PubChem), `TPSA 59.06 Å²` (excl. S) vs `92.7 Å²` (PubChem, incl. S), `HBD 1`, `HBA 4` (`8` incl. F), `RotB 5`, `3` aromatic rings (`16` atoms), `QED 0.6281`, `Fsp3 0.118` (`2/17` C; `0.062` excl. `-CF3`), `0` Ro5 violations. **Fails Pfizer 3/75 (`ALogP >3`, `TPSA <75`) & GSK 4/400 (`ALogP >4`).**
- **`pKa` / `LogD7.4`:** Anchored on `mefluidide` (`CID 40896`, `pKa 4.6–4.78`, `10.1080/10629369508050157`), `99.76–99.84%` is anionic at pH 7.4 → `LogD7.4 = 1.99–2.17` (`ALogP 4.79`) or `1.60–1.78` (`XLogP 4.40`); `pKa 4.0/5.0/5.5/6.0` → `LogD7.4(ALogP) = 1.39/2.39/2.88/3.37` (vs ritolukast `1.28` at `pKa 4.6`).
- **Efficiency (`HA 26`):** Hypothetical `IC50 1/10/100/1,000 nM` → `LE 0.47/0.42/0.37/0.32`, `LLE 4.21/3.21/2.21/1.21` (below target `>=5`).
- **Alerts (PAINS-free; manual audit, no local RDKit):** (1) **TFMS OXPHOS uncoupler** (`PMID:8388210`; `nimesulide` sulfonanilide DILI precedent `PMID:12137558`, though lacking nitroarene); (2) **thioether (`Ar-S-CH2-Q`)** CYP/FMO S-oxidation (chiral sulfoxide/sulfone) + C–S cleavage; (3) **quinoline** N-oxidation/AO; (4) **PFAS** (PubChem); (5) **assay risk:** aggregation (`0.01%` detergent + DLS), 340 nm NADH interference (run LC-MS/MS PGE2).
- **Structure:** Docked residues (`ALA140, ASN95, GLN148, GLY184, ILE190, ILE194, LEU139, LEU191, MET143, NAD302`) match `2GDZ` (`1.65 Å`), but `8CVN`/`8CWL` (`PMID:36774348`), `9PFL`/`9PFM`, and `PMID:43097690` prove sub-nM inhibitors lock the **`F185`/`Y217` lid** via ordered waters. Mean MD `RMSD 2.99 Å` is mobile.

## 4. PK, Unbound `Cmax` Math & Safety Margins

No PK exists for `CHEMBL17533`. Free-drug math (`Cmax,u = Cmax,total × fu`; MW `398.43`):

| Compound / Model | Dose | Total `Cmax` | `PPB` (`fu`) | `Cmax,u` (nM) | `Cmax,u / Target` Ratio |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`SW033291`** (`CHEMBL4061483`) | `10 mg/kg` IP mouse | `1,500 nM` (`AUC 3.35 µM·h`) | **`99.98%`** (`0.0002`) | **`0.30`** | **`3.0×` vs `Ki 0.1 nM`**; `0.14×` vs `IC50 2.2 nM` (`CHEMBL4049436`). |
| **`Montelukast`** (`CHEMBL787`) | `10 mg` PO (`PMID:8692739`) | `385` M / `350` F ng/mL (`657`/`597 nM`) | **`>99%`** (`<=0.01`) | **`<=6.57`** | `F 64%`, `Vss 8–11 L`, `t1/2 2.7–5.5 h`, CYP2C8 ~80% (`PMID:21838784`). **Boxed NP warning.** |
| **`Zafirlukast`** (`CHEMBL603`) | `40 mg` PO (`PMID:10751029`) | `697±314 ng/mL` (`1,211 nM`) | **`>99%`** (`<=0.01`) | **`<=12.1`** | `t1/2 ~10 h`, food `-40%` (`PMID:11888331`). **Fatal DILI** (indole iminium, `PMID:16167835`, *absent* here). |
| `CHEMBL17533` Low | ~1–5 mg eq PO | `100 ng/mL` (`251 nM`) | `99.0%` / `99.9%` | `2.51` / `0.25` | `0.025×`/`0.0025×` vs 15-PGDH `100 nM` (fail); `0.07×`/`0.007×` vs CysLT1 `35 nM`. |
| `CHEMBL17533` Mid | ~10 mg eq PO | `385 ng/mL` (`966 nM`) | `99.0%` / `99.9%` / `99.98%` | `9.66`/`0.97`/`0.19` | Needs 15-PGDH `<=1–10 nM`; at `fu 0.01`, **`0.28×` CysLT1 `Ki 35 nM`**. |
| `CHEMBL17533` Zaf-like | ~40 mg eq PO | `700 ng/mL` (`1,757 nM`) | `99.0%` / `99.9%` | `17.6` / `1.76` | **`0.50×` CysLT1 `Ki`**; `57×` below `1 µM` OXPHOS (`<100×`). |
| `CHEMBL17533` High | ~100 mg eq PO | `1,000 ng/mL` (`2,510 nM`) | `99.0%` / `99.5%` | `25.1` / `12.6` | **`0.72×` CysLT1 `Ki`**; `40×` below `1 µM` OXPHOS (unsafe chronic). |

## 5. FTO & Liability Matrix / Go-No-Go

| Domain | Severity | Evidence | Required Gate |
| :--- | :---: | :--- | :--- |
| **FTO / CoM IP** | **HIGH** | 1989 prior art (`PMID:2498516`); active method IP (`US-9790233-B2`, `US-11345702-B1`, `PMID:40104792`) | Attorney Markush/method review; redesign for CoM. |
| **15-PGDH Potency** | **CRITICAL** | `0` wet-lab data; MD `2.99 Å` vs `SW033291` `Ki 0.1 nM` | LC-MS/MS `IC50`/`Ki` (`0.01%` detergent, SPR). Kill `>50 nM`. |
| **CysLT1 Off-Target** | **HIGH** | `85%` ID/`97%` PO LTD4; O-analog `Ki 35 nM`; boxed NP warning | Human `CysLT1`/`CysLT2` `Ki`; need `>=100×` margin. |
| **COX/5-LO Paradox** | **HIGH** | `Wy-48,252`: `PGE2 4.3 µM`, `COX 3.3–9.1 µM`, `5-LO 2.0–4.6 µM` | A549 PGE2 `>=1.8×` (`<=1 µM`), COX-1/2, 5-LO. |
| **DILI / OXPHOS** | **HIGH** | TFMS uncouple (`PMID:8388210`); zafirlukast/nimesulide DILI | HepG2 Glu/Gal Seahorse (`>=30 µM`), BSEP, GSH trap. |
| **hERG/QT/AMES** | **MOD–HIGH** | `ALogP 4.79`, Pfizer 3/75 fail, planar quinoline; `0` tox data | hERG (`>=10 µM`, `>=30× Cmax,u`), Nav1.5/Cav1.2, AMES ±S9. |
| **Chronic On-Target** | **HIGH** | `Hpgd-/-` `7.6×` colon tumors (`PMID:16880406`); YAP1 (`PMID:27864128`); PHOAR1 (`PMID:18500342`) | **Pulse/local dosing only**; polyp exclusion (`PMID:33303683`, `40608981`, `40643509`, `32669620`). |
| **CYP / DDI / PK** | **MOD–HIGH** | `montelukast` CYP2C8 80%; `zafirlukast` CYP2C9/3A4 TDI | HLM/HHep `CLint` + sulfoxide ID, CYP TDI, `fu,p`, sol, `pKa`. |

**Decision:** Deprioritize `CHEMBL17533` behind non-acidic, non-CysLT1, patentable series (`SW222746`/`MF-300` class). Reconsider *only* if Tier-0 panel passes: 15-PGDH `IC50 <=20 nM` + A549 PGE2 `>=1.8×`; `>=100×` selectivity vs CysLT1/COX/5-LO; OXPHOS `>=30 µM`, hERG `>=10 µM`, AMES negative, clean GSH trap; legal FTO clearance.