# Tier 1 Primary Audit: Gepotidacin (`BROAD_01951`) vs. Soluble Epoxide Hydrolase (`EPHX2` / sEH)

## 1. Executive Summary & Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor viable `INTERMITTENT_PULSE_ONLY` for aging indications)
- **Target:** Soluble epoxide hydrolase (`EPHX2` / sEH; `CHEMBL2409`, UniProt `P34913`)
- **Candidate:** Gepotidacin (GSK2140944; brand name Blujepa; `CHEMBL3317856`, mesylate `CHEMBL3545364`, PubChem CID `25101874`, CAS `1075236-89-3`)
- **Commercial / OTC Status:** Prescription-only FDA-approved antibacterial (Blujepa, `1,500 mg` PO BID × 5 days for uncomplicated UTI); **not OTC**; chemical reagent available under CAS `1075236-89-3`.

Although gepotidacin is chemically novel relative to known sEH ligands (`max_tanimoto = 0.1648`, 0 PubMed hits linking it to `EPHX2`) and shows strong *in silico* binding, clinical repurposing for aging-related `EPHX2` inhibition is blocked by FDA-labeled **QTc prolongation**, **reversible acetylcholinesterase (AChE) inhibition** (`IC50 = 10.7 µM`) overlapping clinical unbound plasma `Cmax` (`~8.3–10.5 µM`), and **potent broad-spectrum antibacterial activity** driving microbiome dysbiosis, *Clostridioides difficile* colitis, and antimicrobial resistance (AMR).

---

## 2. Computational Binding & Novelty Assessment
- **PubMed Novelty:** `0` publications in PubMed linking gepotidacin to `EPHX2`, sEH, or aging biology (novelty query returned `[]`; existing clinical literature covers antibacterial use only, e.g., `PMID:43159750`, `PMID:43137235`, `PMID:43085766`, `PMID:42809288`).
- **Scaffold Novelty & Physicochemical Profile:** `max_tanimoto = 0.1648`; `QED = 0.6244`; `MW = 448.5` g/mol; `XLogP = 0.1`; `RotatableBondCount = 5`.
- **Docking & Molecular Dynamics:**
  - Consensus affinity: `-11.583 kcal/mol` (`conf1 = -11.429 kcal/mol`, `conf2 = -11.737 kcal/mol`).
  - Binding interface: `14` total contacts (`5` polar) engaging the `EPHX2` catalytic pocket (`ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LYS495_A`, `MET339_A`, `MET419_A`, `PHE497_A`, `SER412_A`, `TRP336_A`).
  - MD stability: `STABLE_BINDER`, `md_rmsd_mean_A = 1.233 Å`, `md_interaction_kcal = -44.81 kcal/mol`.
- **Experimental Gap:** Zero biochemical or cellular `EPHX2` `IC50`/`Ki` measurements exist in ChEMBL (`CHEMBL3317856`, 161 total activity records) or PubMed.

---

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL3317856`)
- **Primary Antibacterial Targets:** First-in-class triazaacenaphthylene novel bacterial topoisomerase inhibitor (NBTI) targeting bacterial DNA gyrase (`CHEMBL3038482`, `IC50 = 47.0 nM`) and topoisomerase IV (`CHEMBL3038508`, `IC50 = 600.0 nM`; `CHEMBL4373693`), with low MICs against Gram-positive pathogens (*Staphylococcus aureus* `CHEMBL352`, `MIC90 = 0.5 µg/mL`; *Streptococcus pneumoniae* `CHEMBL347`, `MIC90 = 0.25 µg/mL`).
- **Human Acetylcholinesterase (AChE) Inhibition:** FDA prescribing information identifies gepotidacin as a **reversible AChE inhibitor** with an *in vitro* `IC50 = 10.7 µM`.
- **hERG (`CHEMBL240` / KCNH2) & Cardiac Electrophysiology:** *In vitro* hERG `IC50` is high (`588.0 µg/mL` / `1,400,000 nM` in `CHEMBL3352417` and `CHEMBL4033742`), yet human Thorough QT (TQT) studies (`6.3–13.6 µg/mL` exposures) demonstrated statistically significant, concentration-dependent QTc prolongation (`ΔΔQTcF`), triggering a formal FDA label warning.

---

## 4. Human Pharmacokinetics vs. Predicted Affinity
Verified from FDA Blujepa prescribing information, Phase 1 PK trials (`NCT02202187`, `NCT01934205`, `NCT02000765`, `NCT05271799`), and ChEMBL (`CHEMBL4033742`):
- **Approved Oral Dose:** `1,500 mg` PO twice daily × 5 days (administered after a meal to mitigate GI intolerance).
- **Oral Bioavailability (`%F`):** `~45%`.
- **Plasma Protein Binding (PPB):** `25%–41%` (`fu ≈ 0.59–0.75`, predominantly bound to alpha-1-acid glycoprotein).
- **Total Human `Cmax`:** `6.3 µg/mL` (`~14.05 µM`; ChEMBL `CHEMBL4033742` records `15,606.54 nM` / `15.6 µM`).
- **Unbound Plasma `Cmax`:** `~8.3–10.5 µM` (`8,300–10,500 nM`).
- **PK/Safety Interpretation:** While unbound `Cmax` exceeds typical nanomolar target-engagement thresholds, it sits directly at the human **AChE `IC50` (`10.7 µM`)** and within the **clinical QTc-prolongation window**, leaving no safe chronic therapeutic margin.

---

## 5. Clinical Safety & Geriatric Repurposing Risk
- **Boxed Warning:** None on the FDA Blujepa label.
- **FDA Warnings & Precautions (Prohibitive for Aging Cohorts):**
  1. **QTc Prolongation / Torsades de Pointes:** Concentration-dependent QTc prolongation; contraindicated/avoided in patients with QTc prolongation history, pre-existing cardiac disease, concurrent QTc-prolonging drugs, severe renal impairment (`eGFR < 30 mL/min`), severe hepatic impairment (Child-Pugh Class C), or strong CYP3A4 inhibitors—comorbidities highly prevalent in older adults.
  2. **Acetylcholinesterase Inhibition:** Cholinergic adverse events (`≥1%` GI symptoms including diarrhea, nausea, vomiting, abdominal pain; dysarthria, dizziness, syncope) with theoretical severe risks of bradycardia, atrioventricular (AV) block, and bronchospasm.
  3. **Antimicrobial Stewardship & Microbiome Toxicity:** Potent broad-spectrum DNA gyrase inhibition (`IC50 = 47.0 nM`) carries a labeled warning for *Clostridioides difficile*-associated diarrhea (CDAD) and precludes both chronic daily dosing (required for sustained `EPHX2` anti-inflammatory EET elevation) and sub-therapeutic pulsing (which accelerates AMR selection).