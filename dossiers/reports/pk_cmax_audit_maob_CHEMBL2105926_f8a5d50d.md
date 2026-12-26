<!-- task_key=pk_cmax_audit:maob_CHEMBL2105926 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical PK & Safety Audit: Belaperidone (`CHEMBL2105926`) for Monoamine Oxidase B (MAO-B)

**Verdict:** `PK_SAFETY_BLOCK`  
**Candidate:** Belaperidone (`LU-111995` / `LU111995`, PubChem CID `184841`, CAS `156862-51-0` / `208661-17-0`)  
**Target:** Monoamine oxidase B (MAO-B) | **Consensus Docking:** `-12.584 kcal/mol` (`STABLE_BINDER`)

---

## 1. Regulatory Status, Dosing & Bioavailability (`%F`)
- **Clinical Development:** Belaperidone was developed by Knoll AG / Abbott Laboratories as a clozapine-like atypical antipsychotic for schizophrenia and reached **Phase II clinical trials in Germany** before discontinuation (PMID: `16107943`).
- **Regulatory Labels & Human Dosing:** **No FDA or EMA label exists.** Because the program was discontinued early, **human clinical oral dose regimens (mg), human absolute oral bioavailability (`%F`), and terminal half-life (`t1/2`) are not publicly disclosed** in regulatory filings or PubMed literature.
- **Preclinical Oral Absorption & `%F`:** In preclinical animal studies (rats and dogs), belaperidone demonstrated rapid oral absorption with reported absolute oral bioavailability around **`~70%`**. In conscious dogs dosed at `1–15 mg/kg p.o.`, maximal electrophysiological effects occurred `4 h` after a `10 mg/kg` oral dose (PMID: `10381770`).

---

## 2. Human Plasma `Cmax`, Protein Binding (`fu`) & BBB Penetration
- **Human Total & Unbound `Cmax` / `fu`:** **Not reported / unavailable** in PubMed, ChEMBL, or public regulatory databases. No human PK dataset (`Cmax`, `AUC`, `fu`, `Vss`) has been published.
- **BBB / CNS Penetration:** High CNS penetration is supported qualitatively by both physicochemical properties and in vivo CNS pharmacodynamics:
  - **Physicochemistry (PubChem CID `184841` / ChEMBL2105926):** MW `379.44 g/mol`, XLogP `2.9` (ALogP `2.56`), TPSA `58.10 Å²`, HBD `1`, HBA `4`, rotatable bonds `4`, `0` Lipinski violations.
  - **Preclinical CNS Activity:** In rats, cumulative doses (`0.128–32.768 mg/kg`) reversed quinpirole-induced inhibition of substantia nigra dopaminergic firing (`ED50 = 1.66 mg/kg`, PMID: `16107943`) and reversed apomorphine- and isolation-rearing-induced prepulse inhibition deficits (PMID: `10411583`).

---

## 3. Target Potency (MAO-B vs. Primary Pharmacology) & ClinicalTrials.gov Check
- **MAO-B Potency:** ChEMBL (`CHEMBL2105926`) contains **`0` experimental bioactivity records** and **`0` curated mechanisms**. No experimental human MAO-B `IC50` or `Ki` has been reported in PubMed.
- **Primary Off-Target Pharmacology (PMID: `16107943`):** Belaperidone is a potent, high-affinity central monoamine receptor antagonist rather than an MAO inhibitor:
  - **Serotonin `5-HT2`:** `Ki = 3.3 nM`
  - **Dopamine `D4`:** `Ki = 3.1 nM`
  - **Dopamine `D2`:** `Ki = 105 nM`
  - **Muscarinic receptors:** `Ki > 200 nM`
- **Exposure Comparison:** Without human `Cmax`/`fu` or verified MAO-B `IC50`, unbound target coverage cannot be established. Crucially, achieving any CNS exposure sufficient for unverified MAO-B binding would strongly engage `5-HT2` and `D4` receptors (`Ki ~ 3.1–3.3 nM`), producing antipsychotic/neuroleptic CNS pharmacology.
- **ClinicalTrials.gov Audit:** **`0` registered trials** found for `belaperidone`, `LU-111995`, or `LU 111995` (including `0` aging or age-related trials).

---

## 4. Safety Liabilities & Audit Conclusion
- **Cardiac Electrophysiology / QT & EAD Risk (PMID: `10381770`):** In conscious dogs (`1–15 mg/kg p.o.`), LU111995 significantly **prolonged Q-T interval by `5–8%`** and ERP by `5–12%`. In vitro in canine Purkinje fibers and M cells (`0.1–10 µM`), it caused reverse use-dependent action potential duration (APD) lengthening (peaking at `1–3 µM`) and induced **early afterdepolarizations (EADs) in `50%` of M-cell preparations** at a `2000 ms` cycle length.
- **Conclusion (`PK_SAFETY_BLOCK`):** Belaperidone is a discontinued Phase II antipsychotic with **no published human PK (`Cmax`, `%F`, `fu`), no regulatory approval, `0` ClinicalTrials.gov records, and `0` experimental MAO-B inhibition data**. Combined with documented **QT prolongation and M-cell EADs** plus single-digit nanomolar **5-HT2 (`3.3 nM`) / D4 (`3.1 nM`)** antagonism, chronic repurposing for MAO-B inhibition is blocked on safety and clinical viability grounds.