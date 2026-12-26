<!-- task_key=pk_cmax_audit:nnmt_GRAS_5352899 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: 3-Butylidenephthalide (`nnmt_GRAS_5352899`)

## 1. Compound & Regulatory Profile
* **Name / Identifiers:** 3-Butylidenephthalide (*n*-butylidenephthalide; PubChem CID `5352899`; CAS `551-08-6`, `76681-73-7`; FEMA GRAS `3333`; JECFA `1170`; EFSA FLAVIS `10.024`).
* **Physicochemical Properties:** MW `188.22 g/mol`, XLogP `3.2`, 2 rotatable bonds (`CCC/C=C1/OC(=O)c2ccccc21`).
* **Phase & Regulatory Status:** `OTC/Nutra` flavoring substance (EFSA Group 11 lactone evaluation, `PMID: 42111982`) and natural constituent of *Angelica sinensis* and *Ligusticum* spp. (`PMID: 27729283`). Investigated clinically as `HK-001` / `EF-API-001` (oral soft capsule) and `Cerebraca Wafer` (intracranial polymer wafer). **No FDA/EMA approved drug label exists.**

---

## 2. Dosing Regimen, Oral Bioavailability (%F), and Human/Preclinical PK
* **Human Oral Dosing & Bioavailability (%F):**
  * **Clinical (HK-001):** Phase I MTD/PK study `NCT03651349` (*Healthy Volunteers*, status `ACTIVE_NOT_RECRUITING`) has **not publicly disclosed** human MTD, `%F`, or `Cmax` data.
  * **OTC / Herbal / Dietary:** Dietary GRAS flavoring intake is in the µg–low mg range. Herbal *Ligusticum* / *Angelica* decoctions deliver low mg-scale phthalide exposure.
  * **Oral %F:** **Unquantified in humans.** Published pharmacological reviews describe **low systemic oral bioavailability** driven by chemical instability (aqueous/peroxide degradation), extensive hepatic first-pass metabolism, and rapid systemic clearance, despite moderate-to-good *in silico* intestinal absorption estimates (≥30–50% theoretical fraction absorbed before first-pass loss).
* **Plasma Cmax, Protein Binding (`fu`), Half-Life, and BBB Penetration:**
  * **Human Plasma Protein Binding (PPB):** Measured at **`94 ± 3%`** in human plasma (`89 ± 3%` to HSA; `83 ± 4%` in rat plasma) by ultrafiltration/GC-MS, corresponding to **`fu ≈ 0.06`** (6%, range 3–9%). *In silico* models predict up to `98.8%` PPB (`fu ≈ 0.012`).
  * **Preclinical Herbal Extract Oral PK (Rat):** Complex oral herbal granules/decoctions yield total plasma `Cmax` of **`0.8–38 ng/mL`** (`4.3–202 nM` total). Applying human `fu ≈ 0.06` yields an extrapolated **unbound `Cmax` of `~0.26–12.1 nM`** (or `~0.05–2.4 nM` if `fu = 0.012`).
  * **Preclinical Pure Oral PK (Rat, 20 mg/kg):** Rapid absorption (`Tmax = 0.22 ± 0.06 h`), total `Cmax = 3 ± 1 µg/mL` (`~15.9 ± 5.3 µM`), `AUC = 32 ± 6 h·µg/mL`, and short elimination half-life (`T1/2 ~≤1 h`). Applying `fu ≈ 0.06` yields `~0.96 µM` (`~956 nM`) unbound (`~191 nM` at `fu = 0.012`), but **20 mg/kg** corresponds to a ~190–225 mg human-equivalent pharmacological dose whose human tolerability and oral `%F` remain undisclosed.
  * **BBB Penetration:** Lipophilic (`XLogP 3.2`, MW `188.22`), crosses the BBB rapidly in rodents into cerebellum/brain tissue, though rapid systemic clearance limits sustained free brain exposure without advanced delivery systems (e.g., Pluronic F127 nanogels in `PMID: 40356861`, LPPC liposomes, or local brain wafers).

---

## 3. Target Potency Comparison (NNMT) & ClinicalTrials.gov Audit
* **NNMT Binding vs. Unbound Exposure:**
  * Consensus docking score of **`-9.037 kcal/mol`** (`STABLE_BINDER`) translates thermodynamically (298–310 K) to an idealized $K_d \approx 230\text{–}420\text{ nM}$, with typical biochemical `IC50` likely **`~0.2–5 µM`** (no experimental NNMT `IC50` reported).
  * Extrapolated OTC/herbal **unbound `Cmax` (`~0.26–12 nM`)** is **~20- to >1,000-fold below** the predicted sub-micromolar-to-micromolar target potency, and rapid clearance (`T1/2 ~≤1 h`) precludes sustained chronic NNMT engagement via standard oral/nutraceutical dosing.
* **ClinicalTrials.gov Check (3 trials, none for aging/NNMT):**
  * `NCT03234595` (Phase I/IIa, `COMPLETED`): Cerebraca Wafer + temozolomide in recurrent high-grade glioma (local intracranial delivery).
  * `NCT07349693` (Phase II/III, `NOT_YET_RECRUITING`): Cerebraca Wafer + temozolomide vs. temozolomide alone in recurrent glioblastoma.
  * `NCT03651349` (Phase I, `ACTIVE_NOT_RECRUITING`): Oral `HK-001` MTD/PK in healthy volunteers (ALS program; results unpublished).

---

## 4. Verdict: `PK_LOW_EXPOSURE`
Standard OTC/nutraceutical oral dosing of 3-butylidenephthalide suffers from **unconfirmed human oral PK (`NCT03651349` undisclosed)**, **low systemic oral bioavailability**, **short half-life (`≤1 h`)**, and **high human plasma protein binding (`94%`, `fu ≈ 0.06`)**, yielding extrapolated unbound plasma levels (`~0.26–12 nM`) well below the predicted `-9.037 kcal/mol` (`~230–420 nM+`) NNMT target potency. Meaningful chronic exposure would require dedicated solubilizing/stabilizing formulations (e.g., lipid/softgel `HK-001` or nanogel/liposomal carriers) and disclosure of human Phase I PK/MTD data.