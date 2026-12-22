# Tier 1 Primary Audit: MK-0773 (`BROAD_02805` / `CHEMBL3221237`) vs. Soluble Epoxide Hydrolase (`EPHX2`)

**Verdict & Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (Unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/sEH repurposing).

---

## 1. Compound & Target Identification
* **Compound:** MK-0773 (`PF-05314882`), **CAS `606101-58-0`**, PubChem `CID:11950726`, **`CHEMBL3221237`** (4-azasteroid Selective Androgen Receptor Modulator, SARM).
* **Physicochemical Profile:** Formula $\text{C}_{27}\text{H}_{34}\text{FN}_{5}\text{O}_{2}$, MW `479.60 Da`, `XLogP = 4.1` (`ALogP = 4.13`), `PSA = 90.98 Å²`, `HBD = 2`, `HBA = 4`, `3` rotatable bonds, `0` Lipinski Ro5 violations, `QED = 0.6927`.
* **Target:** Soluble epoxide hydrolase (**sEH / `EPHX2`**), **`CHEMBL2409`**, **UniProt `P34913`**.
* **In Silico Docking (Unvalidated):** `consensus_kcal = -12.192 kcal/mol` (`conf1 = -12.353`, `conf2 = -12.032 kcal/mol`; theoretical uncalibrated $K_d \approx 1.1\text{–}2.5\text{ nM}$ at 298–310 K), `11` contacts (`5` polar) engaging catalytic/active-site pocket residues (`ASP335_A`, `TYR383_A`, `TYR466_A`, `TRP336_A`, `GLN384_A`, `PHE267_A`, `PHE381_A`, `TRP525_A`, `MET339_A`, `LEU499_A`). Molecular dynamics (`md_verdict`) has **not** been performed (`null`).

---

## 2. PubMed Novelty & Target Validation
* **EPHX2 Novelty:** **Novel in silico hypothesis (`pubmed_novelty = []`).** Literature and database cross-checks reveal **zero** published biochemical, cellular, or preclinical studies linking MK-0773 to sEH (`EPHX2`, UniProt `P34913`). Structurally, MK-0773 has low similarity to known `CHEMBL2409` ligands (`max_tanimoto = 0.1961`).
* **Experimental Gap:** No enzymatic `IC50` or `Ki` against `EPHX2` exists; all target engagement claims rely solely on uncalibrated docking.

---

## 3. ChEMBL Pharmacology & Off-Target Burden
MK-0773 is a potent, high-affinity human **Androgen Receptor (`CHEMBL1871`)** partial agonist/SARM (`PMID:20356837`):
* **Human AR Potency (`CHEMBL1871`):**
  * `EC50 = 0.65 nM` (human AR modulation in COS cells; `CHEMBL5126525`, `PMID:35063736`).
  * `IC50 = 6.6 nM` ($[^{3}\text{H}]$-methyltrienolone displacement in MDA-MB-453 cells; `CHEMBL5137058`, `PMID:35786895`).
  * `EC50 = 144.0 nM` (ARE-luciferase in CV1 cells) and `IC50 = 196.0 nM` ($[^{3}\text{H}]$-mibolerone displacement in COS cells; `CHEMBL3217624`).
* **Endocrine & Metabolic Off-Targets:**
  * Identified in vitro as a moderate inhibitor of steroid **5α-reductase type 2 (`SRD5A2`)**, risking DHT depletion in reproductive tissues (`PMID:41722875`).
  * In orchidectomized rats (3–30 mg/kg SC), stimulated levator ani/prostate weight and upregulated hepatic `CPT1` (`2.0`-fold) and `HAO2` (`2.5`-fold) expression (`CHEMBL3217624`).
  * Inactive/negligible against `HDAC6` (`CHEMBL1865`, `-0.34%` to `-0.8%`) and SARS-CoV-2 (`CHEMBL4303835`/`CHEMBL4523582`, `-0.16%` to `14.77%` at 10–20 µM).
* **Selectivity Failure:** Because AR engagement occurs at **sub-nanomolar to low-nanomolar concentrations (`0.65–6.6 nM`)**, systemic dosing cannot selectively inhibit `EPHX2` without saturating AR and disrupting the hypothalamic-pituitary-gonadal (HPG) axis.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure Margin
* **Clinical Dosing:** Evaluated orally at **50 mg twice daily (`100 mg/day`)** in Phase 2a (`NCT00529659`, `PMID:23732550`) and in Phase 1 studies (`NCT01011725`, `NCT01017458`).
* **Bioavailability (`%F`) & `Cmax` Gap:** Designed as an orally bioavailable 4-azasteroid to overcome testosterone's poor oral `%F` and high first-pass hepatic extraction (`PMID:20356837`). However, quantitative human `%F`, plasma protein binding (`fu`), and unbound `Cmax` at 50 mg BID are **unpublished/proprietary** (`NCT01011725` and `NCT01017458` have no posted results). Thus, a free plasma `Cmax` vs. predicted `EPHX2` affinity margin cannot be established.

---

## 5. Clinical Safety, Efficacy & Regulatory/Commercial Status
* **Hepatotoxicity (DILI Signal) in Elderly Humans (`NCT00529659`, `PMID:23732550`):** In the 6-month randomized, double-blind, placebo-controlled Phase 2a trial in 170 sarcopenic women aged $\ge 65$ years (50 mg BID, `N=81` MK-0773 vs. `N=89` placebo):
  * **Serious Adverse Events (SAEs):** ALT increased `2/81` (`2.5%`) vs. `0/89`; AST increased `2/81` (`2.5%`) vs. `0/89`; transaminases increased `1/81` (`1.2%`) vs. `0/89`; congestive cardiac failure `1/81` vs. `0/89`. Drug-related transaminase SAEs forced treatment discontinuation (reversible post-cessation).
  * **Non-Serious Adverse Events:** ALT increased `8/81` (`9.9%`) vs. `1/89` (`1.1%`); AST increased `7/81` (`8.6%`) vs. `1/89` (`1.1%`); transaminases increased `2/81` (`2.5%`) vs. `1/89` (`1.1%`); hemoglobin increased `3/81` vs. `1/89`.
* **Lack of Functional Efficacy & Program Discontinuation:** Although lean body mass increased (`p < 0.001`), MK-0773 **failed** to improve muscle strength (`p = 0.269`) or physical performance over placebo (`PMID:23732550`, `PMID:39285652`). Merck and GTx terminated their SARM collaboration and discontinued development in 2010.
* **CAS & Commercial/OTC Availability:** **`CAS 606101-58-0`** is **not FDA/EMA-approved**, has **no legitimate OTC/supplement availability**, is banned in sport as a **WADA S1.2 Anabolic Agent** (`PMID:27419898`, `PMID:28137616`, `PMID:33383501`, `PMID:34814052`), and is supplied solely as a restricted laboratory reference chemical (e.g., Cayman, Sigma-Aldrich, MedChemExpress).

---

## 6. Regimen Fit Classification
**`REJECTED_CLINICAL_SAFETY`** — Discontinued oral SARM with clinically significant, treatment-limiting **hepatotoxicity (ALT/AST elevation)** in frail elderly patients (`NCT00529659`, `PMID:23732550`), sub-nanomolar **AR agonism** (`EC50 = 0.65 nM`, `CHEMBL1871`) and `SRD5A2` inhibition (`PMID:41722875`), unpublished human `%F`/`Cmax`, and zero experimental `EPHX2` validation. Neither chronic daily nor intermittent pulse dosing is justifiable.