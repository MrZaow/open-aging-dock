<!-- task_key=pk_cmax_audit:cd38_BROAD_00202 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: Adapalene (`BROAD_00202`) vs. CD38

## 1. Candidate & Target Context
* **Compound:** Adapalene (`BROAD_00202`, PubChem CID `60164`, CAS `106685-40-9`, `CHEMBL1265`)
* **Physicochemical Profile:** MW `412.5 g/mol`, `XLogP 7.7`, 4 rotatable bonds, carboxylic acid retinoid (third-generation RAR agonist).
* **Target:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`) — in silico `consensus_kcal = -10.685`, MD verdict `STABLE_BINDER`.
* **Audit Verdict:** **`PK_LOW_EXPOSURE`**

---

## 2. Human Dosing Regimen & Oral Bioavailability (`%F`)
* **Approved Clinical Regimen:** Strictly **topical** (not approved for oral, ophthalmic, or intravaginal administration). Marketed as `0.1%` OTC gel/cream/lotion and `0.3%` Rx gel (Differin, FDA NDA `021753`), applied once daily as a thin film (~1–2 g/day to face/trunk).
* **Oral Bioavailability (`%F`):** **Not applicable / uncharacterized in humans** (never dosed orally in clinical practice due to systemic retinoid class toxicity/teratogenicity; oral doses ≥25 mg/kg/day caused skeletal and visceral malformations in rats and rabbits). Preclinical rodent PK reviews indicate low oral bioavailability (`<10%`) driven by poor aqueous solubility and high lipophilicity (`XLogP 7.7`).

---

## 3. Human Systemic PK, Protein Binding & BBB Penetration
* **Total Peak Plasma Concentration (`Cmax`):**
  * **Maximal-Use Topical (`0.3%` Gel, FDA NDA `021753`):** In 16 acne patients applying 2 g/day to face, chest, and back for 10 days (LOQ `0.1 ng/mL`), Day 10 mean `Cmax` was **`0.553 ± 0.466 ng/mL`** (**`1.34 ± 1.13 nM`**, `0.00134 µM`), with `AUC0-24h = 8.37 ± 8.46 ng·h/mL`.
  * **Standard Topical Use (12 weeks, 1 g/day of `0.1%` or `0.3%` gel):** `206/209` samples were below LOD (`0.15 ng/mL` / `<0.36 nM`), with 3 trace samples `<0.25 ng/mL` (`<0.61 nM`).
  * **Adapalene `0.1%` / Benzoyl Peroxide `2.5%` Gel (2.3 g/day × 4 weeks):** Mean `Cmax` = `0.16 ± 0.08 ng/mL` (`0.39 nM`; max `0.35 ng/mL` / `0.85 nM`).
* **Plasma Protein Binding & Unbound Fraction (`fu`):**
  * FDA pharmacology reviews report **`>99%` protein binding** (`fu < 0.01`) predominantly to albumin and lipoproteins.
  * ChEMBL ADMET (`CHEMBL1265` / `CHEMBL4190387`) records **`fu = 0.0001`** (`99.99%` bound).
* **Unbound Peak Plasma Concentration (`Cmax,u`):**
  * Under maximal-use `0.3%` topical dosing (`1.34 nM` total): **`Cmax,u ≈ 0.134 pM` (`0.000134 nM`)** using `fu = 0.0001`, or **`<13.4 pM` (`<0.0134 nM`)** using conservative `fu < 0.01`.
  * Under standard OTC `0.1%` usage: **`<0.04–3.6 pM`**.
* **Half-Life & Elimination:** Terminal apparent `t1/2` = **7 to 51 hours** (mean `17.2 ± 10.2 hours`), cleared mainly via the **biliary/fecal route**.
* **BBB Penetration:** **Negligible.** No CNS clinical data exist; extreme protein binding (`fu = 0.0001` to `<0.01`), carboxylate polarity, high MW/lipophilicity, and sub-nanomolar total plasma levels preclude meaningful free brain exposure.

---

## 4. Target Potency Comparison & ClinicalTrials.gov Check
* **CD38 Potency vs. Unbound `Cmax`:** `CHEMBL1265` contains 250 bioactivity records with **0 experimental assays against CD38** (primary known targets are nuclear `RARβ` `Ki = 34 nM / EC50 = 2.0 nM`, `RARγ` `Ki = 130 nM / EC50 = 3.1 nM`, and `RARα` `Ki = 1100 nM / EC50 = 22 nM`). Even assuming an optimistic `10 nM–1 µM` CD38 IC50 for this `-10.685 kcal/mol` binder, unbound human plasma `Cmax,u` (`~0.134 pM`, max `<13.4 pM`) yields **`Cmax,u / IC50 < 10^-3` to `10^-6`**—insufficient for systemic CD38 engagement (only local epidermal tissue reaches µM levels).
* **ClinicalTrials.gov Findings:** Trials are almost exclusively topical acne studies (e.g., `NCT00469755`, `NCT06336603`, `NCT00441415`; note `NCT02709876` involves CD271+ stem cells rather than adapalene/CD271). Two completed topical dermatologic **photoaging** trials exist (`NCT00647556`, `NCT01406080` vs. tretinoin), with **zero** systemic aging, longevity, or CD38 trials.

---

## 5. Conclusion
Adapalene fails systemic pharmacokinetic reachability for CD38 (`PK_LOW_EXPOSURE`). Without an approved or safe oral systemic regimen and with sub-picomolar to low-picomolar unbound plasma `Cmax,u` (`0.134 pM` to `<13.4 pM`) after maximal topical application, systemic and CNS CD38 inhibition is unachievable clinically.