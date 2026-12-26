<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00623 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Cmax Audit: Belotecan (`nlrp3_BROAD_00623`)

## Verdict: **`PK_SAFETY_BLOCK`**

**Belotecan** (`CKD-602`, `Camtobell Inj.`, `CHEMBL2111084` / HCl `CHEMBL2107315`) is a **genotoxic, single-digit-nanomolar DNA topoisomerase I (TOP1) poison** approved **only as an IV oncology cytotoxic in South Korea** (no FDA/EMA label). It is disqualified for chronic aging or NLRP3 repurposing by an insurmountable safety ceiling **and** a multi-log PK exposure gap:

1. **Dose-limiting myelosuppression & genotoxicity:** Cyclic IV oncology dosing (`0.50 mg/m²/d × 5 d q21d`) causes **68–90% Grade 3/4 neutropenia**, **5–39% febrile neutropenia**, and sepsis deaths (`PMID:33191408`; `PMID:27566413`; `PMID:23510628`).
2. **Inverted therapeutic window:** Modelled human MTD `Cmax,u` (`17.83 nM`, 1-comp, `fu = 0.65` analog) exceeds tumor viability IC50 (**1.2–2.4 nM**, `CHEMBL6153050`) by **7.4–14.9×**, yet falls **5.6–561× short** of `0.1–10 µM` NLRP3 potency.
3. **No oral human PK & triple-efflux barrier:** Rat oral `%F = 11.4%` (`PMID:18654741`), restricted by **P-gp (ABCB1), MRP2 (ABCC2), and BCRP (ABCG2)** efflux, predicting poor BBB penetration and no viable oral regimen.
4. **Zero NLRP3 evidence:** ChEMBL lists **0** records vs human NLRP3 (`UniProt: Q96P20`, `CHEMBL1741208`); ClinicalTrials.gov lists **0** aging, longevity, inflammation, or NLRP3 trials.

---

## 1. Identity, Properties & Regulatory Status

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| Candidate / Target | `nlrp3_BROAD_00623` (`BROAD_00623`) vs NLRP3 (`Q96P20`, 1,036 aa, 118.2 kDa, `CHEMBL1741208`) | Task JSON; UniProt; ChEMBL |
| Docking Prior | Consensus `-9.269 kcal/mol`; MD `STABLE_BINDER` (unvalidated in vitro) | Task JSON |
| Canonical MOA | Human DNA Topoisomerase I (`TOP1`, `CHEMBL1781`, `HSA:7150`) cleavable-complex poison | `PMID:9875499`; KEGG `D03225` |
| Identifiers | Base: `CHEMBL2111084`, `CID:6456014`, `CHEBI:135702`, `DB12459`, UNII `27Z82M2G1N`, CAS `256411-32-2`; HCl: `CHEMBL2107315`, CAS `213819-48-8`, ATC `L01CE04` | ChEMBL; PubChem; ChEBI; KEGG; `PMID:12785124` |
| Formula / MW | Base `C25H27N3O4`, `433.51 g/mol` (exact `433.20016`), InChIKey `LNHWXBUNXOXMRL-VWLOTQADSA-N`; HCl `469.97 g/mol` | ChEMBL; PubChem |
| Physicochemistry | `XLogP 1.6` (`ALogP 2.62`), `TPSA 91.8–93.45 Å²`, `HBD 2`, `HBA 6–7`, `RotB 5`, `QED 0.47`, 0 Ro5 viol.; solubility `8.22 mg/mL` (HCl); `pKa 2.32, 9.15` | PubChem; ChEMBL; `PMID:12052706` |
| Regulatory | **South Korea only** (`Camtobell Inj.`, 2 mg IV vial, Chong Kun Dang, since 2003; SCLC/ovarian). **Not FDA-approved** (OpenFDA 404); **not EMA-approved**. | `PMC3428134`; `PMID:17947485`; OpenFDA |

---

## 2. Human Dosing, Bioavailability & PK Parameter Table

No oral formulation is approved or clinically studied; clinical use is strictly 30-min IV infusion. Because no FDA/EMA label or open Phase I paper gives directly measured non-liposomal human `Cmax` or plasma protein binding (`PPB`), the table distinguishes **measured human**, **derived** (from human `CL = 5.78 ± 1.32 L/h`), **preclinical**, and **class-analog** (FDA-approved **topotecan**, `Hycamtin`) values.

| Parameter | Value | Basis & Citation |
| :--- | :--- | :--- |
| Standard IV Dose | `0.50 mg/m²/d × 5 d q21d` (mono); `× 4 d + cisplatin 60 mg/m²` (SCLC); `0.30 mg/m²/d × 5 d + carboplatin AUC 5` (ovarian); `1.5 mg/m² weekly × 3` (NSCLC) | Human; `PMC3428134`; `PMID:17947485`; `PMID:21523722`; `NCT01022671` |
| Single Absolute Dose | `0.865 mg` (BSA `1.73 m²`) or `0.825 mg` (BSA `1.65 m²`) at `0.50 mg/m²` | Derived |
| Oral `%F` / Food Effect | **Human: N/A (IV-only, unstudied).** Rat oral **`%F = 11.4%`** (5 mg/kg PO vs topotecan `32.0%`), rising to **`61.5%`** with CsA 40 mg/kg (P-gp/BCRP block) | Rat `PMID:18654741`; review `PMID:42419577` |
| Clearance (`CL`) | **`5.78 ± 1.32 L/h`** (`n=17`, `0.50 mg/m²/d` 30-min IV; unchanged by cisplatin) | Human measured; `PMID:17947485` |
| Terminal `t½` | **`8.55 ± 2.12 h`** (`ke = 0.0811 h⁻¹`; `Racc = 1.17` for q24h) | Human measured; `PMID:17947485` |
| Apparent `Vd` (1-comp) | **`71.3 L`** (`CL / ke`) | Derived from `PMID:17947485` |
| `AUC0–∞` (`0.50 mg/m²`) | **`149.7 ng·h/mL`** (`121.8–193.9` over `CL ± SD`, BSA `1.73 m²`; `142.7` at `1.65 m²`). 5-day cum. `714–748 ng·h/mL` | Derived (`Dose/CL`) |
| `S-CKD602` Cross-Check | Pegylated liposomal `2.1 mg/m² IV` (`n=6`): sum-total `AUC0–∞ = 44,639 ± 32,859 ng·h/mL` (**68×** > 5 d NL-CKD-602 ⇒ implied **`656.5 ng·h/mL/5 d`**, **`131.3/d`**); released `AUC = 525 ± 551 ng·h/mL`; lactone **`97.9 ± 1.4%`** | Human; `PMC3428134` (`PMID:19190127`, `NCT00177281`) |
| `Cmax,total` (`0.50 mg/m²`) | 1-comp Day 1 (30-min IV): **`11.89 ng/mL` (`27.43 nM`, `0.0274 µM`)**; Day 4: **`13.87 ng/mL` (`31.99 nM`)**. 2-comp spike (`1.5–4×`): **`17.8–47.6 ng/mL` (`41.1–109.7 nM`)**. Weekly `1.5 mg/m²` 1-comp: **`35.67 ng/mL` (`82.28 nM`)** | Derived (`(Dose/(CL·Tinf))·(1−e^{−ke·Tinf})`, `MW 433.51`) |
| Protein Binding (`fu`) | **Belotecan PPB unreported.** Primary analog: **`fu = 0.65`** (topotecan PPB ~35%, OpenFDA `Hycamtin`). Sensitivity: `fu = 0.10` (90% bound) & `1.00` | Class comparator: OpenFDA `Hycamtin` |
| Unbound `Cmax,u` | Day 1 1-comp: **`17.83 nM` (`0.0178 µM`)** at `fu = 0.65` (`2.74 nM` at `0.10`; `27.43 nM` at `1.00`); `Cav,24h,u = 9.35 nM` | `Cmax,total × fu` |
| Lactone Stability | Reversible pH-dependent lactone ↔ inactive hydroxy-acid hydrolysis (`PMID:12052706`); acidic `S-CKD602` protects 97.9% lactone. At ~30% free lactone: **`Cmax,u,lactone ≈ 5.35 nM`** | `PMID:12052706`; `PMC3428134` |
| Metabolism (CYP/UGT) | **No human CYP/UGT mass-balance paper indexed** (ChEMBL: 0). Dominated by active parent excretion (analog topotecan: `N`-desmethyl `<10%` AUC + `O`-glucuronide, OpenFDA) | ChEMBL; OpenFDA `Hycamtin` |
| Renal / Biliary Excretion | Human urine **`fe = 37.36 ± 5.55%`** (`PMID:17947485`); **OAT1** uptake (not OAT3) + **BCRP** secretion (`PMID:19552531`). Rat bile **`28.29 ± 2.83%`** (`CLb = 161.0 mL/min/kg`), ↓ to `19.96%` by probenecid (**MRP2/ABCC2**; `PMID:18087819`) | Human & rat; `PMID:17947485`; `PMID:19552531`; `PMID:18087819` |
| BBB / CNS Penetration | **No human CSF/brain PK data.** Triple efflux substrate (**P-gp, BCRP, MRP2**), `TPSA 92–93 Å²`, ionized amine (`pKa 9.15`) ⇒ predicted **low brain ECF exposure**. Minor CNS effects up to `5 mg/kg IV` in animals (`PMID:12785124`). Topotecan WT mouse ECF:plasma **`0.36 ± 0.06`** (vs `0.88 ± 0.07` *Mdr1a/b⁻/⁻Bcrp1⁻/⁻* DKO; `PMID:19567673`) | `PMID:18654741`; `PMID:12052706`; `PMID:12785124`; `PMID:19567673` |
| Unit Audit Note | Pig RIPAC (`PMID:39575997`, `PMC12099050`) abstract misprints `ng/mL`; **Table 1** proves `Cmax = 905 ± 288` & `3,700 ± 1,060 pg/mL` (`2.09` & `8.53 nM`) | `PMC12099050` Table 1 |

---

## 3. Target-Engagement Math (`Cmax,u` vs Assumed NLRP3 `IC50`)

With `MW = 433.51 g/mol` (`100 nM = 43.35 ng/mL`, `1 µM = 433.5 ng/mL`, `10 µM = 4,335 ng/mL`):

| Scenario | `Cmax,tot` (nM) | `fu` | `Cmax,u` (nM / µM) | `/100 nM` | `/1 µM` | `/10 µM` | `/MCF7 IC50 (1.2 nM)` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`0.50 mg/m²` D1, 1-comp** | `27.43` | `0.65` | **`17.83` (`0.0178 µM`)** | `0.178×` | `0.0178×` | `0.00178×` | **`14.9×`** |
| `0.50 mg/m²` D1, high PPB | `27.43` | `0.10` | `2.74` (`0.0027 µM`) | `0.027×` | `0.0027×` | `0.00027×` | `2.3×` |
| `0.50 mg/m²` D1, unbound | `27.43` | `1.00` | `27.43` (`0.0274 µM`) | `0.274×` | `0.0274×` | `0.00274×` | `22.9×` |
| `0.50 mg/m²` (~30% lactone) | `8.23` | `0.65` | `5.35` (`0.0053 µM`) | `0.053×` | `0.0053×` | `0.00053×` | `4.5×` |
| `0.50 mg/m²`, 2-comp (`4×`) | `109.71` | `0.65` | `71.31` (`0.0713 µM`) | `0.713×` | `0.0713×` | `0.00713×` | **`59.4×`** |
| `1.5 mg/m²` weekly, 1-comp | `82.28` | `0.65` | `53.48` (`0.0535 µM`) | `0.535×` | `0.0535×` | `0.00535×` | **`44.6×`** |

Reaching `Cmax,u = 100 nM / 1 µM / 10 µM` (`fu = 0.65`) demands **`5.6× / 56.1× / 561×`** the oncology MTD `Cmax`. Capping free drug at `0.1×` MCF7 IC50 (`0.12 nM`) leaves an **`833× / 8,333× / 83,333×`** potency gap.

---

## 4. Safety, Preclinical Toxicity & ClinicalTrials.gov Audit

* **Phase 2b SCLC mono (`NCT01497873`, `PMID:33191408`/`PMC7884704`, `n=80`):** G3/4 neutropenia **`68%`**, thrombocytopenia **`36%`**, anemia **`28%`**, leukocytopenia **`20%`**, febrile neutropenia **`5%`**, SAEs **`>40%`**.
* **Phase 2b ovarian mono (`NCT01630018`, `PMID:32994466`/`PMC7853132`, `n=141` enrolled, `71` belotecan):** Table 4 neutropenia `G3 64.8%`, `G4 52.1%` (non-mutually-exclusive across cycles); anemia `G3 15.5%`, `G4 1.4%`; thrombocytopenia `G3 8.5%`, `G4 4.2%`.
* **Phase III BP vs EP ES-SCLC (`NCT00826644`, `PMID:27566413`/`PMC5002146`, `n=71` BP):** Non-inferior RR (`59.2%` vs `46.1%`), **no PFS/OS gain**; G3/4 neutropenia **`77%`**, thrombocytopenia **`54.3%`** vs `16.9%` (`p<0.001`), anemia **`34.3%`** vs `13.0%` (`p=0.003`), febrile neutropenia **`15.7%`**, 1 pneumonia death.
* **Elderly (`≥65 y`, `PMID:23918044`, `n=26`) & Phase II BP (`NCT00754858`, `PMID:23510628`, `n=42`):** G3/4 neutropenia **`80.8%`** (elderly mono) and **`90.2%`** with `39.0%` febrile neutropenia and 4 septic-shock deaths (BP).
* **Polypharmacology & genotoxicity:** Stabilizes G-quadruplex DNA/RNA (`ΔTm 6.6–16.2 °C`; `c-Myc`, `NRAS`, `HER2`, `YY1`) with γ-H2AX breaks (`MCF7 1.2 nM`, `SK-BR-3 2.0 nM`, `MDA-MB-231 2.4 nM`; `CHEMBL6153050`, `PMID:39793440`); glioma IC50 `9.07–84.66 nM` (`PMID:19424618`).
* **Subacute & developmental tox:** 4-wk IV rat `NOAEL = 0.013–0.018 mg/kg/d` (marrow atrophy/fibrosis, splenic/thymic atrophy, **cardiac auricular hypertrophy, liver centriacinar telangiectasis**, incomplete 2-wk recovery; `PMID:15546689`); dog `NOAEL = 0.005 mg/kg/d` (`PMID:15778009`). Teratogenic in rats (`NOAEL = 5 µg/kg/d`; dilated cerebral ventricle/anophthalmia/agnathia at `80 µg/kg/d`; `PMID:15808800`) and rabbits (`NOAEL = 0.024 mg/kg/d`; `PMID:15720034`).
* **Age sensitivity:** `S-CKD602` patients `≥60 y` had **`2.7×` higher exposure** (`p=0.02`; `PMID:19675541`; `PMID:21233302`).
* **ClinicalTrials.gov (`9` trials; `0` aging/inflammation/NLRP3):** Completed: `NCT00826644` (Ph3 SCLC), `NCT01497873` (Ph2b SCLC), `NCT01630018` (Ph2b ovarian), `NCT00754858` (Ph2 SCLC), `NCT01022671` (Ph2 weekly NSCLC), `NCT00430144` (Ph2 cervical), `NCT00177281` (Ph1 `S-CKD602`); other: `NCT01784107` (Ph1b/2 unknown), `NCT07123103` (Ph1 recruiting, `XB371` IV). Belotecan-derived payload `KL610023` also powers TROP2-ADC **sacituzumab tirumotecan** (`NCT04152499`, `PMID:40481574`; TroFuse-005 Ph3, `PMID:42933460`), confirming targeted conjugation is required to manage toxicity.
* **NLRP3 context & conclusion:** TOP1 inhibitors CPT and topotecan induce a `CD74^high/MHC^high` microglial state in vitro/zebrafish (`PMID:42784460`), via TOP1 (not direct NLRP3 binding; belotecan untested). Given extreme myelotoxicity, teratogenicity, triple-efflux low oral/BBB exposure, and a negative TI vs NLRP3 potency, **assign `PK_SAFETY_BLOCK` and deprioritize `nlrp3_BROAD_00623`.**