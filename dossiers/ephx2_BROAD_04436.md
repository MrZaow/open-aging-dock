# OpenAgingLab Tier 1 Primary Audit: Tosufloxacin (`BROAD_04436`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## Executive Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** (unacceptable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` longevity regimens)
- **Summary:** Although **tosufloxacin** (`CHEMBL273348`, PubChem `CID 5517`) is a novel computational hit against human soluble epoxide hydrolase (`EPHX2`, UniProt `P34913`, `CHEMBL2409`) with a strong consensus docking score (`-11.169 kcal/mol`) and low structural similarity to known sEH inhibitors (`max_tanimoto = 0.1915`), it is a **broad-spectrum fluoroquinolone antibiotic** carrying severe clinical safety liabilities—specifically **crystal-forming tubulointerstitial nephritis / AKI**, **drug-induced thrombocytopenia**, **fluoroquinolone class Black Box toxicities** (tendon rupture, peripheral neuropathy, CNS toxicity in older adults), and **gut microbiome disruption / antimicrobial resistance (AMR)**.

---

## 1. PubMed Novelty & Target Engagement Assessment
- **Literature Novelty:** Pre-fetched PubMed novelty query (`0` hits) and targeted literature/ChEMBL checks confirm **no published evidence** of tosufloxacin inhibiting, binding, or modulating human sEH (`EPHX2`, UniProt `P34913`, `CHEMBL2409`), and `0` registered ClinicalTrials.gov studies for this target-drug pair. No experimental `IC50` or `Ki` against sEH/EPHX2 has been reported.
- **Known Primary Pharmacology:** Tosufloxacin (`CHEMBL273348`) is a third-generation fluoroquinolone (naphthyridone-core) antibacterial whose canonical targets are **bacterial DNA gyrase** and **topoisomerase IV**.
- **Docking & Structural Interpretation:**
  - Consensus score: **`-11.169 kcal/mol`** (`conf1: -11.425 kcal/mol`, `conf2: -10.913 kcal/mol`), `QED = 0.6929`, `13` total contacts (`6` polar).
  - Docked pose engages key C-terminal hydrolase pocket residues including the catalytic nucleophile **`ASP335_A`** and right-hand hydrophobic sub-pocket **`TRP525_A`**, alongside `PHE267_A`, `PRO268_A`, `PHE387_A`, `LEU408_A`, `LEU417_A`, `MET419_A`, `LEU428_A`, and `LEU499_A`.
  - **Caveat:** `md_verdict` is `null` (no molecular dynamics stability or MM-PBSA validation performed). Docking energies (`-11.169 kcal/mol`, nominally equivalent to `~6–7 nM` theoretical `Kd` at 298 K) frequently overestimate affinity for polar, zwitterionic quinolones and require biochemical `IC50` verification.

---

## 2. Oral Bioavailability, Clinical PK & Dose Realism
- **Physicochemical Profile (PubChem `CID 5517`):** MW = `404.3 g/mol`, `XLogP = 0.4`, `3` rotatable bonds.
- **Human Oral Absorption & Formulation:** Marketed orally in Japan as **tosufloxacin tosilate** (prodrug/salt; 300 mg tosilate ≈ 204 mg active base). Rapid GI absorption occurs without extensive first-pass glucuronidation/sulfation, though **bioavailability is sharply reduced via chelation** when co-administered with divalent/trivalent metal cations (`Al3+`, `Mg2+`, `Ca2+` antacids or supplements). No phytosome/liposomal delivery is required for acute dosing, though cation separation is mandatory.
- **Clinical PK vs. Predicted Affinity (`PMID: 11957114`):**
  - Single oral `300 mg` tosufloxacin tosilate yields total plasma **`Cmax` = `0.88 ± 0.28 mg/L` (`~2.18 uM`)**; standard `150 mg` dosing yields `<= 0.5 ug/mL` (`~1.24 uM`).
  - Terminal elimination half-life (`t1/2`): **`3–4 hours`**.
  - Plasma protein binding: **`~20–30%`**, giving an estimated **unbound plasma `Cmax` of `~1.5–1.7 uM`** at `300 mg` (`~0.8–0.9 uM` at `150 mg`).
  - While unbound clinical exposure (`~1–1.7 uM`) would comfortably exceed a true nanomolar `IC50`/`Ki`, systemic dosing at antibacterial levels triggers prohibitive organ and microbiome toxicities.

---

## 3. Clinical Safety & Regimen Fit (`REJECTED_CLINICAL_SAFETY`)
Tosufloxacin fails clinical safety screening for both chronic daily and intermittent pulse anti-aging repurposing:
1. **Crystal-Forming Nephrotoxicity & AKI:** Uniquely documented to precipitate as intratubular and intracellular crystals in renal parenchyma, causing acute and chronic **tubulointerstitial nephritis and acute kidney injury (AKI)** (`PMID: 15538671`, `PMID: 38865660`, `PMID: 38760773`).
2. **Hematologic Toxicity:** Documented risk of drug-induced **thrombocytopenia** and thrombocytopenic purpura (`PMID: 17584324`).
3. **Fluoroquinolone Class Black Box Liabilities:** Carries class-wide risks of **disabling, potentially irreversible tendinitis/tendon rupture**, **peripheral neuropathy**, and **CNS toxicity** (GABA-A antagonism/seizures)—risks that are **disproportionately elevated in older adults**, the core population for sEH/aging interventions.
4. **Microbiome & AMR Liability:** Chronic or repeated systemic use of a potent broad-spectrum bactericidal fluoroquinolone devastates commensal gut flora and selects for multidrug-resistant pathogens.

---

## 4. CAS Verification, Regulatory Status & Commercial Access
- **Verified CAS Numbers:** `100490-36-6` (tosufloxacin free base); `108138-46-1` (tosufloxacin tosilate hydrate).
- **Regulatory & OTC Status:** **Not OTC** and **not FDA-approved** in the United States. Approved solely as a **prescription antibiotic in Japan** (e.g., *Ozex*, launched ~1990, oral and ophthalmic formulations).
- **Lab Access:** Available as a research-grade reference standard from commercial chemical suppliers, but **clinical translation is blocked** by safety/regulatory liabilities unless non-antibacterial, non-crystal-forming chemical scaffolds were developed de novo.