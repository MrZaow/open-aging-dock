<!-- task_key=pk_cmax_audit:ephx2_CHEMBL5095073 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 PK / Cmax Audit: MOTUGIVATREP (`ephx2_CHEMBL5095073`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `EPHX2` / sEH (`UniProt:P34913`, `CHEMBL2409`, 555 aa; docking `-11.261 kcal/mol`, `STABLE_BINDER`) | **Actual Clinical Target:** TRPV1 antagonist (`HSA:7442`, hTRPV1 `IC50 = 0.66 nM`; `PMID:42749621`) | **Key Regulatory Source:** Japan PMDA Review Report, **Avarept 0.3% Ophthalmic Suspension** (Dec 3, 2025; `https://www.pmda.go.jp/files/000281980.pdf`)

## 1. Executive Summary

Motugivatrep (`SJP-0132`, **Avarept**, `CHEMBL5095073`, PubChem CID `137350798`, CAS `920332-28-1`, UNII `7SHP2FH6HQ`, KEGG `D12841`, InChIKey `MAWBBYZCTDJMDD-HFQYIWAZSA-N`) was discovered by Mochida Pharmaceutical and developed by Senju Pharmaceutical. It is approved **only in Japan** (PMDA, Dec 2025) as a **0.3% ophthalmic suspension (1 drop/eye QID)** for dry eye disease (DED), and is **not FDA- or EMA-approved** (openFDA `motugivatrep`: 404; `SJP-0132`: false-positive numeric matches only).

Systemic `EPHX2` repurposing fails on both exposure and an insurmountable **on-target TRPV1 safety block**:
- **Approved ocular exposure:** `Cmax,total = 0.102–0.141 ng/mL` (Day 1, `NCT04139122`) and PopPK `Cmax,ss = 1.92 ng/mL` (`4.76 nM`). With human PPB `99.3%` (`fu = 0.007`), **`Cmax,u = 0.0018–0.0333 nM`**—**3,001–300,141× below** `100 nM–10 µM`.
- **Hard oral TRPV1 safety ceiling:** In Study `3260A1-1000-EU` (`2.5–60 mg` oral SD; PMDA Sec. 6.2.1.1), even **`2.5 mg` PO** (`Cmax,u = 0.30 nM`, `0.45× hTRPV1 IC50`) caused core **hyperthermia (`+1.18°C`, 4 h vs `+0.26°C` placebo)**, **HPPT elevation (`+5.75°C`, 2 h)**, and **QTcF shortening (`−14.7 ms`, 2 h)**. At **`60 mg` PO** (`Cmax,u = 6.79 nM`, `10.3× hTRPV1 IC50`), hyperthermia hit `+1.53°C` (8 h) and HPPT `+13.04°C` (4 h; `+8.29°C` at 72 h), yet `Cmax,u` stayed **14.7× below `100 nM`**. Linear scaling to `100 nM` unbound requires **`~884 mg` PO** (`151.5× hTRPV1 IC50`).
- **Zero EPHX2 validation:** `0` ChEMBL bioactivities/mechanisms/indications (`≥80%` similarity yields only `CHEMBL5095073`) and `0` PubMed hits linking motugivatrep/`SJP-0132` to `EPHX2`/`sEH`.

## 2. Compound Properties & Pharmacology

- **Physicochemistry:** `C22H20F3NO3`; MW `403.39` (PMDA/KEGG; `403.40` ChEMBL/PubChem); `XLogP 3.7` (PubChem) / `ALogP 4.36` (ChEMBL); `TPSA 58.6 Å²`; `HBD 2`, `HBA 3` (ChEMBL; `6` incl. F in PubChem), `RotB 2`, `QED 0.73`, `0` Ro5 violations. Both ChEMBL (`[C@H](O)`) and PubChem (`[C@@H]1O`) encode `(7R)-7-hydroxy-5,6,7,8-tetrahydronaphthalen-1-yl` (`MAWBBYZCTDJMDD-HFQYIWAZSA-N`).
- **TRPV1 selectivity (`PMDA Sec. 3.1.1`; `PMID:42749621`):** Capsaicin-stimulated Ca²⁺ `IC50`: **human `0.66 nM`**, rat `0.46 nM`, mouse `2.1 nM`, dog `1.2 nM`, monkey `0.57 nM`, rat DRG `2.8 nM`. Weak hTRPV4 inhibition only at `10 µM`; inactive on TRPA1/TRPM8/TRPV3 up to `10 µM`. Cerep panel: minimal binding only at `5-HT2A`/`5-HT2B` (% redacted in PMDA English PDF). Suppresses substance P in rat trigeminal ganglia (`≥1 nM`), IFNγ in murine CD4⁺ T cells (`1–10 nM`), and CCL5/CXCL10 in hyperosmotic HCE-T cells (`0.1–10 µM`; `PMID:43113350`).

## 3. Clinical & Non-Clinical PK / ADME Table

| Parameter | Human Ophthalmic (Avarept 0.3% QID) | Human Oral SD (`3260A1-1000-EU`) | Non-Clinical / In Vitro | Source |
| :--- | :--- | :--- | :--- | :--- |
| Dose / Regimen | 1 drop/eye QID (`3 mg/mL`; ~`0.72–1.20 mg/d` if `30–50 µL`/drop*) | `2.5, 7.5, 15, 30, 60 mg` SD (n=6/arm, non-JP) | Rat: `1` IV / `3` PO; Dog: `1` IV / `5` PO `mg/kg` | PMDA Sec. 4.1.1, 6.2 |
| Oral `%F` | N/A (no human absolute F study) | **N/R** (no human IV arm) | Rat **`80.5%` (M), `85.5%` (F)**; Dog **`69.1%` (M), `48.0%` (F)** | PMDA Table 5 |
| Food Effect | N/A | **N/R** (no food-effect study) | Corn oil vehicle (PO) | PMDA Sec. 5, 6.1 |
| `Cmax,total` | D1: **`0.102±0.064`** (0.3% SD), **`0.141±0.107`** (0.3% MD); PopPK SS: **`1.92 ng/mL`** | `2.5`: **`17.1±5.88`**; `7.5`: **`52.2±11.6`**; `15`: **`90.4±28.7`**; `30`: **`221±61.2`**; `60`: **`391±93.8 ng/mL`** | Rat PO: `4.48–4.82 µg/mL`; Dog PO: `1.10–1.26 µg/mL` | `NCT04139122`; PMDA T5,20,24,fn.11 |
| `Ctrough, D8` | 0.3% QID: **`1.48±0.98`** (JP), **`1.16±0.39`** (non-JP); 1%: `3.31–4.13 ng/mL` | N/A (SD) | — | PMDA Table 26 |
| `AUClast` | 0.3% SD: `0.85±0.46`; MD D1 (0–4 h): `0.32±0.18`; PopPK `AUC0-24,ss`: **`42.4 ng·h/mL`** | `2.5`: `92.5`; `7.5`: `526`; `15`: `778`; `30`: `1,630`; `60`: **`4,270 ng·h/mL`** | Rat IV/PO: `32–39`/`71–89`; Dog IV/PO: `5.2–6.3`/`15–18 µg·h/mL` | `NCT04139122`; PMDA T5,20,24,fn.11 |
| `tmax` / `t1/2` | `3–12 h` / `6.0 h` (0.03%, n=2), `14.0 h` (1%, n=1); `Rac D8/D2 ≈ 2.85` | `1.25–2.0 h` / **`11.5–18.9 h`** (`7.5–60 mg`) | Rat: `6.0–10.2 h`; Dog: `6.5–8.8 h` | PMDA T5,20,24; `NCT04139122` |
| `Vz/F` / `CL/F` | 1%: `Vz/F 15,700 L`, `CL/F 781 L/h` | `Vz/F 323–499 L`; **†`CL/F ~14–22 L/h` (`268–359 mL/min`)** | Rat CL: `27–33`; Dog CL: `169–203 mL/h/kg` | PMDA Tables 5, 20, 24 |
| PPB (`fu`) / B:P | **`99.3±0.08%`** (**`fu = 0.007`**); B:P `0.537–0.711` | Same (`fu = 0.007`) | Rat `99.8%`, Dog `99.5%` | PMDA Sec. 4.2.1 |
| BBB / Distribution | Rabbit ocular: cornea `522`, conjunctiva `1,090`, chorioretina `17.7 ng/g`, AH `2.12 ng/mL` | **No human CSF/brain data (`Kp,uu` N/R)**; Caco-2 `Papp = 26.1×10⁻⁶ cm/s` | Rat QWBA (`3 mg/kg` PO): highest in GI, adrenal, liver, pigmented fur; **no brain:plasma ratio reported** | PMDA Sec. 4.1.3, 4.2.2–3 |
| Metabolism / Excretion | Unchanged parent; no plasma metabolites in Study 2-01 (1%, n=9) | rCYP: **`CYP3A4`, `CYP2C19`, `CYP2D6`**. Hepatocytes: unchanged + 12 minor metabolites (no human-specific) | ¹⁴C recovery (0–168 h): **feces `83.1–86.0%`** (Dog IV `75.3%`), **urine `3.8–4.9%`** | PMDA Sec. 4.3–4.4, 6.2.2.2 |
| DDI Potential | Negligible at `1.92 ng/mL` (`0.033 nM` unbound) | CYPs `IC50 > 5 µM` (weak CYP2B6 TDI: `36.7%` at 30 min/`5 µM`); UGT1A1/2B7 neg (`0.25 µM`); CYP2B6/3A4 mRNA ↑ at `≥10 µM`; **P-gp `IC50 = 2.5 µM`, BCRP `IC50 = 0.25 µM`** | OATP1B1/1B3, OAT1/3, OCT2, MATE1/2-K, BSEP `IC50 > 0.25 µM` | PMDA Sec. 4.5.1–4.5.2 |

*\*Assumed standard `30–50 µL` drop; exact drop volume N/R in English PDF. `†`PMDA English Table 20 labels `CL/F` as `L/h` (`268–359`), but `Dose/AUClast` (`14.1–19.3 L/h`) and `ln(2)·Vz/F/t1/2` (`16.0–21.8 L/h` = **`267–363 mL/min`**) confirm a 60-fold unit typo for `mL/min`. `NCT04139122` Cohort 5/6 `Cmax` reflects Day 1 (0–4 h), explaining why Day 8 `Ctrough` (`1.16–4.13 ng/mL`) exceeds Day 1 `Cmax`.*

## 4. Unbound Exposure vs Potency (`Cmax,u = Cmax,total × 0.007`)

Using `MW = 403.39 g/mol`: `Cmax,total (nM) = (Cmax [ng/mL] / 403.39) × 1000`.

| Scenario | `Cmax,tot` (ng/mL) | `Cmax,tot` (nM) | **`Cmax,u` (nM)** | / `0.66 nM` (hTRPV1) | / `100 nM` | / `1 µM` | / `10 µM` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.3% SD (`NCT04139122`) | 0.102 | 0.254 | **0.00177** | `0.0027×` | `1.8×10⁻⁵×` | `1.8×10⁻⁶×` | `1.8×10⁻⁷×` |
| 0.3% MD D1 (`NCT04139122`) | 0.141 | 0.349 | **0.00244** | `0.0037×` | `2.4×10⁻⁵×` | `2.4×10⁻⁶×` | `2.4×10⁻⁷×` |
| 0.3% QID SS (PopPK) | 1.92 | 4.760 | **0.0333** | `0.050×` | **`3.3×10⁻⁴×`** | **`3.3×10⁻⁵×`** | **`3.3×10⁻⁶×`** |
| 1.0% QID D8 `Ctrough` (non-JP) | 4.13 | 10.24 | **0.0717** | `0.109×` | `7.2×10⁻⁴×` | `7.2×10⁻⁵×` | `7.2×10⁻⁶×` |
| Oral `2.5 mg` SD* | 17.1 | 42.39 | **0.297** | **`0.45×`** | `0.0030×` | `3.0×10⁻⁴×` | `3.0×10⁻⁵×` |
| Oral `7.5 mg` SD* | 52.2 | 129.4 | **0.906** | `1.37×` | `0.0091×` | `9.1×10⁻⁴×` | `9.1×10⁻⁵×` |
| Oral `15 mg` SD* | 90.4 | 224.1 | **1.569** | `2.38×` | `0.0157×` | `0.0016×` | `1.6×10⁻⁴×` |
| Oral `30 mg` SD* | 221.0 | 547.9 | **3.835** | `5.81×` | `0.0384×` | `0.0038×` | `3.8×10⁻⁴×` |
| Oral `60 mg` SD* | 391.0 | 969.3 | **6.785** | **`10.28×`** | **`0.0679×`** | **`0.0068×`** | **`6.8×10⁻⁴×`** |

*\*Safety-blocked oral doses.* Linear extrapolation from `60 mg` SD indicates **`~884 mg`** PO (`151.5× hTRPV1 IC50`) for `Cmax,u = 100 nM`, **`~8.84 g`** for `1 µM`, and **`~88.4 g`** for `10 µM`.

## 5. Safety Block & Toxicology

- **Human oral TRPV1 toxicity (`3260A1-1000-EU`, PMDA Tables 21–23):**
  - *Core body temperature* (baseline `35.9–36.1°C`; placebo `+0.26–0.49°C`): `2.5 mg` **`+1.18°C` (4 h)**; `7.5 mg` **`+1.50°C` (8 h)**; `15 mg` **`+1.58°C` (8 h)**; `30 mg` **`+1.48°C` (8 h)**; `60 mg` **`+1.53°C` (8 h; `+0.97°C` at 24 h)**. Mirrors rat (`+1.0–2.1°C`), dog (`+1.75–1.88°C`), and monkey (`+0.4–0.5°C`) telemetry (PMDA Table 4) and the class-wide termination of oral TRPV1 antagonists for hyperthermia up to `40°C` (PMDA Sec. 3.R.2).
  - *HPPT (burn risk; placebo `+0.28–1.29°C`):* `2.5 mg` **`+5.75°C` (2 h)**; `7.5 mg` **`+10.76°C` (4 h)**; `60 mg` **`+13.04°C` (4 h; `+8.29°C` at 72 h)**.
  - *QTcF shortening* (secondary to hyperthermia; hERG only `12.8%` inhibition at `2.48 µM`): **`−11.6 to −16.9 ms`** at 2 h across `2.5–60 mg` (placebo `−0.17 ms`). Table 23 lists `14.7±10.6` at 8 h/`60 mg` (likely omitted minus sign).
- **Ophthalmic RMP risk (PMDA Table 41, Sec. 7.R.3.1):** Even with eye drops, **"abnormal temperature sensations"** hit **`50/690` (`7.2%`)** on motugivatrep vs **`0`** on placebo (`35/518`, `6.8%` at `0.3%`; `14/85`, `16.5%` at `1.0%`), led by *feeling cold* (`33/690`, `4.8%`). Listed as an **Important Potential Risk** in the Avarept RMP, with thermal-burn warnings and post-marketing monitoring in **elderly/cognitively impaired** patients.
- **Toxicology / Carcinogenicity:** Oral LD `>2,000 mg/kg` (mouse/rat); IV lethal `<50 mg/kg` (rat). 26-wk rat NOAEL `50 mg/kg/d` (`AUClast 312,000–913,000 ng·h/mL`). Oral carcinogenicity NOEL: 26-wk rasH2-Tg mouse `100 mg/kg/d` (`≥1,689×` ocular `AUC0-24,ss`), 24-mo rat `50 mg/kg/d` (`≥8,679×`; quadriceps atrophy `≥5 mg/kg`). Negative 7-wk dermal Tg-rasH2 skin-promotion assay up to `750 µg/d` (`PMID:42422506`, `PMC13342311`).

## 6. ClinicalTrials.gov & Aging / EPHX2 Context

- **Motugivatrep / `SJP-0132` (`n = 2` CT.gov trials; zero aging/longevity trials):** `NCT04139122` (Ph 1/2, COMPLETED, N=89, DED SAD/MAD; `PMID:41554419`); `NCT06717152` (Ph 3, COMPLETED, N=427, China DED 8w QID, no results posted). Japan studies: Ph 2b `Study 2-01` (N=344; `PMID:41352685`), Ph 3 `Study 3-02` (N=535; `PMID:42824517`, `PMC13628487`), 52-wk Ph 3 `Study 3-01` (N=162; `PMID:42936767`, `PMC13702833`), and add-on DED (`PMID:42787786`, `PMC13604011`).
- **EPHX2/sEH context (unrelated molecules):** Preclinical sEH inhibition aids vascular cognitive decline/tauopathy (`PMID:25277097`; `PMID:40264187`). Human trials test selective sEH inhibitors—not motugivatrep—e.g., `NCT00847899`, `NCT01762774`, `NCT03318783`, and **EC5026** in Parkinson's disease (`NCT07142044`).

## 7. Conclusion

**`PK_SAFETY_BLOCK`.** Avarept (`0.3%` QID) yields `Cmax,u = 0.002–0.033 nM` (`>3,000×` below `100 nM`), and systemic oral dosing triggers TRPV1 **hyperthermia, HPPT/thermal-burn hazard, and QTcF shortening at `2.5 mg`**, blocking escalation anywhere near `100 nM–10 µM` (`15–1,474×` short even at `60 mg` PO). Do not advance `CHEMBL5095073` for `EPHX2`; pursue TRPV1-silent selective sEH inhibitors instead.