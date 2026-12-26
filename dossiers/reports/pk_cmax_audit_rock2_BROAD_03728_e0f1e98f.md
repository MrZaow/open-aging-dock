<!-- task_key=pk_cmax_audit:rock2_BROAD_03728 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Exposure Audit: Revaprazan (`BROAD_03728`) vs. ROCK2 (`O75116`)

**Candidate:** `rock2_BROAD_03728` | **Drug:** Revaprazan (`YH1885`, `SB-641257`, *Revanex*)
**Target:** ROCK2 (UniProt `O75116`, `CHEMBL2973`; docking consensus `-9.852 kcal/mol`)
**Verdict:** **`PK_LOW_EXPOSURE`** *(secondary hepatic/DDI ceiling against dose escalation)*

## 1. Executive Summary

Revaprazan (`CHEMBL1618279`, DrugBank `DB16308`, CAS `199463-33-7`, `MW 362.45`, `C22H23FN4`, `ALogP 5.10`, `pKa 8.68`) is a first-generation pyrimidine potassium-competitive acid blocker (P-CAB) approved in South Korea (2005; launched 2007) and India (2007) at **200 mg PO QD** for gastritis and peptic ulcer disease (`PMID:41057541`, `PMID:40430518`), and is **not FDA/EMA approved** (OpenFDA: 404). No experimental ROCK2 binding or `IC50` data exist in ChEMBL or PubMed.

At 200 mg PO (fasted), revaprazan achieves **`Cmax,total = 361.4 ± 124.1 ng/mL` (`997.1 nM`)**, **`AUC = 1,343.1 ± 365.9 ng·h/mL` (`Cavg,0–24h = 154.4 nM`)**, and **`t1/2 = 2.2–2.4 h`** (QD `R_ac = 1.001`). Given high lipophilicity (`ALogP 5.10`) and extensive human serum albumin binding (`PMID:9737823`), plausible free plasma fractions (`fu = 0.01–0.05`) yield **`Cmax,u = 9.97–49.86 nM`** (`Cavg,u = 1.54–7.72 nM`). Free peak engagement vs. ROCK2 is **`0.10–0.50×` at 100 nM**, **`0.010–0.050×` at 1 µM**, and **`0.001–0.005×` at 10 µM**. Unlike gastric parietal canaliculi (`pH ~1`), where weak-base ion trapping compensates for weak `H+/K+-ATPase` potency (`IC50 = 350–950 nM`), cytosolic ROCK2 lacks acid-trapping enrichment. Solubility-limited absorption, class/post-marketing DILI caveats, and warfarin antagonism block dose escalation.

## 2. Identifiers, Regulatory Status & Pharmacology

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| ChEMBL / DrugBank / CAS | `CHEMBL1618279` (free base); `CHEMBL1257753` (HCl, `MW 398.91`); `DB16308`; CAS `199463-33-7` | ChEMBL, DrugBank |
| Formula / MW / Structure | `C22H23FN4` / `362.45 g/mol` (calc. `362.4524`); 1-methyl-tetrahydroisoquinoline core | ChEMBL, Task JSON |
| Physicochemistry | `ALogP 5.10` (1 Ro5 viol.), `TPSA 41.05 Å²`, `HBD 1`, `HBA 4`, `RTB 3`, `QED 0.70`, `pKa 8.68` | ChEMBL, `PMID:39145848` |
| Aqueous Solubility | `~5.3 µM` (limits absorption at high oral doses) | `PMID:11124230` |
| Canonical `H+/K+-ATPase` | `IC50 = 350 nM` (HCl), `950 nM` (free base), `1.0 µM` (`Ki 0.5 µM`, pH 6.5) | `PMID:20810280`, `PMID:27013393`, `PMID:38434709` |
| ROCK2 Bioactivity | **None reported** (fasudil `CHEMBL541388` benchmark: `IC50 = 508.8 nM`) | ChEMBL `CHEMBL2973` |
| Regulatory Status | **Korea (2005), India (2007)** (gastritis, GU, DU); **not FDA/EMA**. GERD stopped; 100 mg Korea SKU withdrawn (2020); 200 mg BE/PK trials active (`NCT06902818`, `NCT07385235`). | OpenFDA, `PMID:41057541`, ClinicalTrials.gov |

## 3. Clinical PK & ADME Parameter Table

| PK / ADME Parameter | Human Value (200 mg PO Unless Noted) | Source / Notes |
| :--- | :--- | :--- |
| Standard Regimen | **200 mg PO QD**, 30–60 min pre-meal (single doses tested `60–300 mg`) | `PMID:14681344`, `PMID:20880169`, `PMID:33131095` |
| Oral Bioavailability (`%F`) | **Human: NR.** Rat: **`~40%`** (`50–100 mg/kg`; lower at `200 mg/kg`). Dog: **`~43–59%`** (solubility-limited at `0.5–2 g/dog`). | `PMID:9840211` (~30% hepatic first-pass, ~15% gut first-pass, ~15% unabsorbed) |
| Absorption / Food Effect | Small-intestine absorption (saturable nucleobase transporter, `Km 1.47 µM`). Fasted in PK studies; pre-meal label for PD. No FDA/EMA fed-vs-fasted GMR. | `PMID:11124230`, `PMID:14681344`, `NCT06902818` |
| `Tmax` | **`2.1 ± 1.3 h`** (range `1.3–2.5 h`, linear to `200 mg`) | `PMID:14681344`, `PMID:39145848` |
| `Cmax,total` | **`361.4 ± 124.1 ng/mL`** = **`0.997 µM` (`997.1 nM`)** *(+1 SD: `485.5 ng/mL` = `1,339.5 nM`)* | 200 mg PO summary (cf. `PMID:29383028`) |
| `AUC` / `Cavg,0–24h` | **`1,343.1 ± 365.9 ng·h/mL`** → `Cavg,0–24h = 55.96 ng/mL` (**`154.4 nM`**) | 200 mg PO summary (cf. `PMID:29383028`) |
| `t1/2` / `ke` / `R_ac` | **`2.2–2.4 h`** (`2.4 ± 0.2 h`), monoexponential; `ke = 0.289 h⁻¹`; QD **`R_ac = 1.001`** (~10 `t1/2`/24 h) | `PMID:14681344`, `PMID:39145848`, `PMID:41057541` |
| Derived `CL/F` & `Vz/F` | `CL/F = 148.9 L/h` (`2,482 mL/min`); `Vz/F = 515.6 L` | `200 mg / AUC`; `CL/F / ke` |
| Plasma Protein Binding (`fu`) | **Extensive HSA binding**; exact clinical human `%PPB` NR in public labels/abstracts. Bracketed **`fu = 0.01–0.05`** (`PPB 95–99%`, secondary tables cite ~99%). | `PMID:9737823` |
| **`Cmax,u` (Free Peak)** | **`9.97 nM`** (`fu=0.01`); **`19.94 nM`** (`fu=0.02`); **`49.86 nM`** (`fu=0.05`) | Section 4 arithmetic |
| Metabolism & Clearance | Hepatic oxidation (mono-/di-hydroxylation, `N`-dealkylation; slower in HLM/S9 vs. rat/dog), mainly **CYP3A**; minimal **CYP2C19** polymorphism; UGT minor/NR. **0% unchanged in urine** (human/rat/dog). | `PMID:14681344`, `PMID:9840211`, `PMID:40697654` |
| BBB / Tissue Distribution | **No human CSF/`Kpuu,brain` data.** Low `TPSA 41 Å²` favors passive permeation, but `ALogP 5.10`, HSA binding & short `t1/2` limit free CNS exposure. Rat `logP(lung) = 1.34` (`CHEMBL1795228`). | ChEMBL, `PMID:38434709` |
| Key Clinical DDIs | **Itopride:** none (`GMR Cmax,ss 0.92`, `AUCτ,ss 0.96`). **Warfarin:** **73.3% (11/15)** had >30% anticoagulation drop / PT shortening (`R = -0.632, p < 0.05`). | `PMID:22858177` (`NCT01332890`), `PMID:21799301` |

*PD & solubility note:* 24-h gastric `pH > 4` holding time at 200 mg QD is `25.1%` (Day 1) / `25.3%` (Day 7) vs. tegoprazan 50 mg (`54.5%` / `68.2%`; `PMID:33131095`). Micelle/SNEDDS formulations boost rat `F` `2.8–5.3×` (`PMID:33633449`), but none are approved for human systemic exposure escalation.

## 4. Exact Unbound Math & ROCK2 Target-Engagement Ratios

With `MW = 362.45 g/mol` and `Cmax,total = 361.4 ng/mL`:
- `Cmax,total = (361.4 / 362.45) × 1,000 = 997.10 nM (0.9971 µM)`
- `Cavg,0–24h = (1,343.1 / 24) / 362.45 × 1,000 = 154.40 nM (0.1544 µM)`
- `Cmax,u = Cmax,total × fu`; `ke = ln(2)/2.4 = 0.2888 h⁻¹`; `R_ac = 1 / (1 − e^(−ke×24)) = 1.001`

| Scenario | `fu` | `Cmax,u` (nM / µM) | `Cavg,u` (nM) | `/100 nM` | `/1 µM` | `/10 µM` | Linear Dose for `Cmax,u=1 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **PPB 99%** | `0.01` | **`9.97 nM`** (`0.00997 µM`) | `1.54` | **`0.100×`** | **`0.010×`** | **`0.0010×`** | `~20,058 mg` |
| **PPB 98%** | `0.02` | **`19.94 nM`** (`0.01994 µM`) | `3.09` | **`0.199×`** | **`0.020×`** | **`0.0020×`** | `~10,029 mg` |
| **PPB 95%** | `0.05` | **`49.86 nM`** (`0.04986 µM`) | `7.72` | **`0.499×`** | **`0.050×`** | **`0.0050×`** | `~4,012 mg` |
| **Mean+1SD (99%)** | `0.01` | `13.40 nM` (`0.01340 µM`) | — | `0.134×` | `0.013×` | `0.0013×` | `~14,931 mg` |
| *Upper bound* | *`1.00`* | *`997.10 nM` (`0.997 µM`)* | *`154.4`* | *`9.971×`* | *`0.997×`* | *`0.100×`* | *—* |

At `fu = 0.01–0.05`, free concentrations **never exceed `100 nM`, `1 µM`, or `10 µM`** (even `10 nM` lasts `0 h` at `fu=0.01` and `5.56 h` at `fu=0.05`). Gastric efficacy works despite `Cmax,u / IC50(H+/K+-ATPase, 350 nM) = 0.029–0.142×` via parietal canalicular ion trapping (`pKa 8.68`), absent at cytosolic ROCK2. Local Caco-2/rat intestinal Rho-GTPase/MLC attenuation (`PMID:33075311`) and AGS Akt/COX-2 anti-inflammatory effects (`PMID:22962522`) reflect luminal/enterocyte exposure, not verified systemic ROCK2 inhibition.

## 5. ClinicalTrials.gov & Aging/Inflammation Relevance

All **5** ClinicalTrials.gov records for `revaprazan`/`YH1885` are GI/healthy PK studies (**0 trials in aging, longevity, fibrosis, neurodegeneration, CVD, or ROCK2**):

| NCT ID | Phase | Status | N / Ages | Condition / Regimen |
| :--- | :---: | :---: | :--- | :--- |
| `NCT07385235` | 1 | RECRUITING | 46, ≥19 yr | Gastric ulcer / fasted 200 mg PK: `AD-115A` vs. `AD-1151` (Addpharma, 2026) |
| `NCT06902818` | 1 | COMPLETED | 46, ≥19 yr | Gastric ulcer / fasted PK: `AD-115A` vs. `AD-1151` (Addpharma, 2025) |
| `NCT03378284` | 1 | COMPLETED | 16, 19–50 M | Healthy PD/safety: tegoprazan vs. revaprazan QD × 7 d (`PMID:33131095`) |
| `NCT01750437` | 2 | COMPLETED | 149, ≥20 yr | NERD: `YH1885L` vs. esomeprazole 20 mg vs. placebo (no results posted) |
| `NCT01332890` | 1 | COMPLETED | 30, 20–50 M | Healthy DDI: revaprazan 200 mg QD + itopride 50 mg TID (`PMID:22858177`) |

In older adults (`PMID:25473078`, *Gut Liver* 2015), 8 weeks of PPI elevated bone-resorption markers whereas revaprazan did not — indicating reduced bone-turnover liability vs. PPIs, not geroprotective efficacy.

## 6. Hepatic Safety Nuance & Verdict Rationale

- **Hepatotoxicity signal:** A 2026 real-world cohort paper (`PMID:42846181`, `PMC13642321`) links revaprazan to liver enzyme elevations/DILI and reports Korean withdrawal for hepatotoxicity. Slight `miR-122` rises occurred with both revaprazan and tegoprazan in a 7-day trial, with normal AST/ALT (`PMID:33131095`).
- **Counterbalance:** Controlled trials (`PMID:14681344`, `PMID:22858177`, `PMID:33131095`) showed good short-term tolerability. Review `PMID:39145848` (`PMC11401795`) attributes clinical hepatotoxicity halts primarily to **SCH-28080, linaprazan (AZD0865), soraprazan, CS526, and YH-4808**; Korea's 100 mg revaprazan SKU exit (2020) followed poor GERD efficacy/sales vs. newer P-CABs, and 200 mg PK trials (`NCT06902818`, `NCT07385235`) remain active.

**Why `PK_LOW_EXPOSURE`:** Standard 200 mg QD dosing is tolerated acutely (not strictly `PK_SAFETY_BLOCK`), yet free systemic exposure (`Cmax,u = 9.97–49.9 nM`, `Cavg,u = 1.54–7.72 nM`, `t1/2 = 2.4 h`) falls 2–1000× below `100 nM–10 µM` target thresholds (excluding `PK_PULSE_ONLY` and `PK_REACHABLE_CHRONIC`). Unproven ROCK2 potency, solubility limits, DILI risk, and warfarin antagonism preclude dose escalation.

**Verified Refs:** `PMID:9737823`, `PMID:9840211`, `PMID:11124230`, `PMID:14681344`, `PMID:20810280`, `PMID:20880169`, `PMID:21799301`, `PMID:22858177`, `PMID:22962522`, `PMID:25473078`, `PMID:27013393`, `PMID:29383028`, `PMID:33075311`, `PMID:33131095`, `PMID:33633449`, `PMID:38434709` (`PMC10904617`), `PMID:39145848` (`PMC11401795`), `PMID:40430518` (`PMC12115254`), `PMID:40697654` (`PMC12280725`), `PMID:41057541` (`PMC12680879`), `PMID:42846181` (`PMC13642321`).