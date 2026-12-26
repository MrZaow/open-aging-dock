<!-- task_key=pk_cmax_audit:ephx2_BROAD_01194 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: CM-4620 (`ephx2_BROAD_01194`)

### 1. Compound Identity & Physicochemical Profile
* **Name / Synonyms:** CM-4620, CM4620, zegocractin, Auxora (CM4620-IE, intravenous lipid nanoemulsion)
* **Identifiers:** PubChem CID `122507647` | CAS `1713240-67-5` | ChEMBL `CHEMBL4753998` (Max Clinical Phase: 2)
* **Physicochemical Properties:** MW `421.8 g/mol` (`421.76 g/mol`, formula $\text{C}_{19}\text{H}_{11}\text{ClF}_3\text{N}_3\text{O}_3$), XLogP `4.3` (ChEMBL ALogP `4.82`), PSA `73.34 Å²`, HBD `1`, HBA `5`, rotatable bonds `3`, Lipinski Ro5 violations `0`.
* **Formulation Constraint:** Due to very poor aqueous solubility, CM-4620 is formulated clinically exclusively as a sterile **intravenous (IV) lipid nanoemulsion** (`1.6 mg/mL` API in egg phospholipids, medium-chain triglycerides, glycerin, EDTA, NaOH, and water for injection; `NCT04681066`).

---

### 2. Dosing Regimen & Bioavailability (`%F`)
* **Oral Dosing & `%F`:** **None established.** No human oral formulation or oral PK data exist in FDA/EMA labels, PubMed, or ClinicalTrials.gov. Oral bioavailability (`%F`) is **N/A (not developed orally)**; IV infusion provides **`100%`** systemic bioavailability by route.
* **Clinical IV Dosing Regimens (4-hour infusions, acute 1–5 day courses):**
  * **`NCT03709342` (Phase 2 PK/PD, Acute Pancreatitis):** Single 4-hour IV infusion on Day 1 at `≤ 2.08 mg/kg` (`N=7`).
  * **`NCT03401190` (Phase 2, AP + SIRS):** Low dose `1.0 mg/kg` Day 1 then `1.4 mg/kg` Days 2–4; High dose `2.08 mg/kg` Days 1–2 then `1.6 mg/kg` Days 3–4 (`PMID:33939666`).
  * **`NCT04345614` (CARDEA Phase 2, Severe COVID-19):** `2.0 mg/kg` Day 1, then `1.6 mg/kg` Days 2–3 (`PMID:35395943`, `PMID:32795330`).
  * **`NCT04681066` (CARPO Phase 2b, AP + SIRS):** Dose-ranging `0.5`, `1.0`, and `2.0 mg/kg` IV over 4 hours.
  * **`NCT06374797` (KOURAGE Phase 2, AKI + AHRF, terminated):** Up to 5 daily IV doses (`PMID:40489964`).

---

### 3. Human Plasma $C_{\max}$, Protein Binding ($f_u$), Elimination & BBB Penetration
* **Observed Total Human Plasma $C_{\max}$ (`NCT03709342`, `≤ 2.08 mg/kg` 4-hr IV):**
  * **Day 1 (30 min post-infusion):** **`791 ± 47 ng/mL`** = **`1,875 nM`** (`1.88 µM`).
  * **Day 2 (20 h post-infusion):** **`109 ± 49 ng/mL`** = **`258 nM`** (~7.3-fold drop from peak).
  * **Day 10 / Discharge:** **`76 ± 46 ng/mL`** = **`180 nM`**.
  * **Day 30:** **`56 ± 32 ng/mL`** = **`133 nM`** (prolonged low-level terminal tail).
  * **Multi-dose Reference (`NCT04345614`, CARDEA Part 2, `n=71`):** Geometric mean plasma concentration at 72 h (following `2.0 mg/kg` D1 + `1.6 mg/kg` D2–D3) was **`165.2 ng/mL`** (`392 nM`).
* **Compartmental PK & Distribution:** Population PK modeling describes CM-4620 via a **3-compartment model** with first-order elimination from the central compartment; systemic inflammation/SIRS increases volume of distribution ($V_d$) by ~2–3× relative to healthy volunteers.
* **Plasma Protein Binding ($f_u$) & Unbound $C_{\max}$:** Experimental human plasma $f_u$ is **not publicly disclosed** in open literature or ClinicalTrials.gov. Given its lipophilic biarylamide scaffold (`XLogP 4.3`, `ALogP 4.82`), high protein binding is expected (estimated conservative range **`fu ≈ 0.01–0.05`**, i.e., `95–99%` bound). Applying this range to the total $C_{\max}$ of `1,875 nM` yields an **estimated unbound human $C_{\max}$ of `~18.8–93.8 nM`** (`0.019–0.094 µM`), falling to `~2.6–12.9 nM` unbound at 20 hours post-infusion.
* **BBB Penetration:** No human CSF or quantitative brain-to-plasma $K_{p,uu}$ data exist. Physicochemical properties (`MW 421.8`, `PSA 73.34 Å²`, `HBD 1`) allow passive membrane permeability, and preclinical rodent models report central neuroinflammatory activity (microglial Orai1 modulation in male mouse neuropathic pain, `PMID:36706180`; neonatal rat HIE mast-cell neuroinflammation after IP dosing, `PMID:40394799`). However, human CNS exposure remains unquantified.

---

### 4. Target Potency vs. Unbound Exposure & ClinicalTrials.gov Status
* **Target Selectivity Gap (CRAC/Orai1 vs. EPHX2):**
  * CM-4620 is a potent, selective **CRAC/Orai1** channel inhibitor (**Orai1/STIM1 $\text{IC}_{50} \approx 119\text{–}120\text{ nM}$**; **Orai2/STIM1 $\text{IC}_{50} \approx 850\text{–}895\text{ nM}$**; `PMID:38261554`, `PMID:31050811`) with protective effects in acinar cells at `1–100 nM` (`PMID:38984998`).
  * **No biochemical EPHX2 (sEH) inhibition data** exist for CM-4620 in ChEMBL (`CHEMBL4753998`) or PubMed despite favorable docking (`-11.847 kcal/mol`, `STABLE_BINDER`). Benchmark selective sEH inhibitors (e.g., TPPU) operate at $\text{IC}_{50} \approx 3.7\text{ nM}$.
  * Even if CM-4620 exhibited unverified mid-nanomolar EPHX2 potency (`10–100 nM`), estimated unbound human $C_{\max}$ (`~19–94 nM`) would only transiently bracket this threshold during acute IV infusion while engaging **on-target Orai1 blockade**—which suppresses CD8+ effector T-cell and NK-cell cytotoxic programs (`PMID:41690207`) and inhibits platelet aggregation (`PMID:39986091`).
* **ClinicalTrials.gov Aging / Age-Related Trials:** **0 aging/geroscience trials.** All 8 registered trials (`NCT03709342`, `NCT03401190`, `NCT04681066`, `NCT04195347`, `NCT04345614`, `NCT04661540`, `NCT05171920`, `NCT06374797`) target acute critical-care inflammatory conditions (acute pancreatitis/SIRS, COVID-19 pneumonia, AKI+AHRF) with short-course IV therapy. Acute 30–60 day safety in hospitalized cohorts was acceptable (`NCT04345614` Part 2 SAEs `24.1%` vs `35.0%` placebo; `NCT03709342` SAEs `1/7`, `0` deaths), but chronic outpatient tolerability and immunosuppression risks remain untested.

---

### 5. Final Verdict: `PK_PULSE_ONLY`
CM-4620 (Auxora) achieves nanomolar estimated unbound plasma exposure (`~19–94 nM`; total $C_{\max}$ `791 ng/mL` / `1,875 nM`) **only via short-term (1–5 day) 4-hour IV lipid nanoemulsion infusions** in acute hospital settings, with a rapid ~7-fold decline by 20 hours (`109 ng/mL`) and no oral formulation or oral `%F` data. Combined with unvalidated biochemical EPHX2 potency and potent primary Orai1 immunosuppressive/antiplatelet pharmacology (`IC50 ~119 nM`), it is unsuitable for chronic oral sEH-targeted aging intervention without reformulation and biochemical EPHX2 validation.