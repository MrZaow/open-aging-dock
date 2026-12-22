# Tier 1 Primary Audit: BMS-833923 (XL139) vs. NLRP3

## 1. Executive Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`).
- **Summary:** BMS-833923 (`CHEMBL3545403`, CAS `1059734-66-5`) is a discontinued, unapproved Phase 2 oncology antagonist of Smoothened (`SMO`, `CHEMBL5971`, `IC50 = 5.5 nM`). Although in silico docking/MD suggests stable binding to NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`), repurposing it for inflammaging is precluded by potent on-target Hedgehog pathway blockade (`IC50 = 5.5 nM`), a terminal half-life exceeding 7 days causing multi-week systemic accumulation, clinical pancreatitis/lipase elevation, osteogenic stem-cell suppression (`PMID:31871467`), mammalian cytotoxicity (`CC50 = 3.09 uM`), and failed clinical dose optimization (`NCT01357655` terminated).

---

## 2. Compound Identity & Commercial Availability
- **Identifiers:** BMS-833923 / XL139 | ChEMBL: `CHEMBL3545403` | PubChem CID: `57662985` | CAS: `1059734-66-5`.
- **Physicochemical Properties:** Formula `C30H27N5O`, MW `473.58 Da`, `XLogP = 5.7` (`ALogP = 6.32`), `PSA = 78.94 Å²`, HBD `3`, HBA `5`, rotatable bonds `7`, 1 Lipinski Ro5 violation (`QED = 0.2578`).
- **Approval & OTC Status:** Not FDA/EMA-approved; not available OTC. Clinical development (Exelixis / Bristol-Myers Squibb) reached Phase 2 (`max_phase = 2.0`) and was halted. Currently sold strictly as a preclinical chemical probe/research reagent.

---

## 3. Target Novelty & In Silico Binding Assessment (NLRP3)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`).
- **Literature Novelty:** Zero peer-reviewed publications or PubMed/EuropePMC records link BMS-833923/XL139 to direct NLRP3 inflammasome inhibition (`pubmed_novelty = []`).
- **Structural Novelty & Modeling:** Low scaffold similarity to known NLRP3 ligands (`max_tanimoto = 0.2361`). Consensus docking score is `-9.431 kcal/mol` (`conf1 = -9.479 kcal/mol`, `conf2 = -9.383 kcal/mol`) with 14 contacts (3 polar) across `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, ILE411_A, LEU413_A, LEU628_A, MET661_A, PHE410_A`. Molecular dynamics classifies it as `STABLE_BINDER` (`RMSD = 2.064 Å`, interaction energy `-39.78 kcal/mol`).
- **Translational Gap:** Despite favorable docking/MD metrics, predicted sub-micromolar NLRP3 affinity is confounded by much stronger primary pharmacology at SMO (`IC50 = 5.5 nM`) and non-specific membrane partitioning driven by high lipophilicity (`XLogP = 5.7`).

---

## 4. ChEMBL Pharmacology & Off-Target Profile
- **Primary Target (`CHEMBL5971`, Smoothened homolog):** Potent SMO antagonist; inhibits Hedgehog/Gli-luciferase signaling in mouse NIH3T3 cells with `IC50 = 5.5 nM` (ChEMBL activity record; ~`21 nM` in cyclopamine-displacement assays).
- **Secondary / Off-Target ChEMBL Activities:**
  - Mammalian Vero C1008 cell cytotoxicity (`CHEMBL4303840`): `CC50 = 3090 nM` (`3.09 uM`, `pCC50 = 5.51`).
  - SARS-CoV-2 cytopathic assays (`CHEMBL4303835`): `IC50 = 2950 nM` to `>100,000 nM` (narrow/absent window over Vero `CC50`).
  - *Schistosoma mansoni* (`CHEMBL612893`): `IC50 = 2500–3500 nM`.
  - HDAC6 (`CHEMBL1865`): inactive (`-7.66%` to `-3.15%` inhibition).
- **Non-Specific Membrane Liability:** Repurposing screens identified BMS-833923 as a phosphatidylglycerol-selective, membrane-disruptive colistin adjuvant against ESKAPE pathogens (`PMID:37328075`), reflecting amphiphilic/cationic membrane perturbation risk at micromolar concentrations.

---

## 5. Human Pharmacokinetics, Bioavailability & Cmax vs. Affinity
- **Oral Bioavailability (%F) & PK:** Orally active across 5 Phase 1/2 oncology trials (`NCT00670189`, `NCT01413906`, `NCT01218477`, `NCT00927875`, `NCT01357655`) evaluated at oral doses of `30–240 mg/day` (Siu et al., *J Clin Oncol* 2010; 28:15s, abstr 2501). However, exact human absolute `%F`, unbound fraction ($f_{u,p}$), and peer-reviewed quantitative human plasma $C_{max}$ values remain undisclosed in published full-text literature.
- **Half-Life & Exposure Risk:** Clinical PK analyses demonstrated dose-proportionality across `30–240 mg` and an **unusually prolonged terminal plasma half-life ($t_{1/2} > 7$ days)**. Combined with `XLogP = 5.7` (predicting high protein binding and hepatic/CYP metabolism), chronic or even intermittent pulsing would produce sustained multi-week systemic drug accumulation and continuous SMO blockade (`IC50 = 5.5 nM`), leaving no therapeutic window for selective NLRP3 modulation.

---

## 6. Clinical Safety & Geroprotective Suitability
1. **Failed Phase 2 Dose Determination:** `NCT01357655` (Phase 2 dasatinib + BMS-833923 in CML, `n = 70`) was **TERMINATED** because *"a recommended phase 2 dose was not determined by a different, concurrently-run trial"*, halting further clinical advancement.
2. **Pancreatitis & Class-Specific Toxicities:** In Phase 1 (`NCT00670189`, `n = 53`), BMS-833923 produced class-typical Hedgehog inhibitor toxicities—**dysgeusia, muscle spasms/cramps, fatigue, nausea**—and **Grade 2 pancreatitis with lipase elevation** at `240 mg/day`, necessitating pancreatitis exclusions in follow-on protocols.
3. **Teratogenicity & Adult Stem-Cell / Bone Toxicity:** Hedgehog/SMO inhibition carries severe teratogenic/embryo-fetal toxicity risk (boxed-warning class liability for SMO inhibitors) and impairs adult tissue repair and stem cell homeostasis (`PMID:43177446`). Specifically, BMS-833923 suppresses osteoblast differentiation and mineralization of human skeletal mesenchymal stem cells (`PMID:31871467`), an unacceptable liability for an aging population prone to osteoporosis and frailty.

**Conclusion:** BMS-833923 fails Tier 1 safety and pharmacokinetic criteria for aging/NLRP3 repurposing (`REJECTED_CLINICAL_SAFETY`).