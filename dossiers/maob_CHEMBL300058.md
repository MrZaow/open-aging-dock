# Tier 1 Primary Audit: Brequinar Sodium (`CHEMBL300058`) vs. MAO-B (`CHEMBL2039`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` geroprotective or CNS MAO-B repurposing).

Brequinar sodium (CAS `96201-88-6`, PubChem CID `23663964`, MW `397.3` Da, `QED = 0.5298`) is an investigational 4-quinolinecarboxylic acid derivative (`Phase 2` maximum clinical status; never FDA-approved and **not** commercially available as an OTC or prescription medicine, only as a research reagent). Although it scores favorably in primary docking against Monoamine oxidase B (`CHEMBL2039`, UniProt `P27338`) with a consensus score of `-11.366 kcal/mol` (Conf1 `-12.344`, Conf2 `-10.389 kcal/mol`), `13` contacts (`3` polar) at key pocket residues (`CYS172_A`, `FAD600_A`, `GLN206_A`, `ILE199_A`, `ILE316_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `PRO102_A`, `TYR326_A`), and low scaffold similarity (`max_tanimoto = 0.2881`), its clinical pharmacology and safety profile preclude further advancement.

---

## 2. Literature Novelty vs. Target (`MAO-B`)
- **PubMed Novelty:** `0` publications link brequinar to `MAO-B` / `P27338` (`pubmed_novelty = []`; direct literature searches confirmed no biochemical, structural, or clinical evidence of MAO-B inhibition by brequinar).
- **Primary Mechanism:** Brequinar is a canonical, nanomolar inhibitor of mitochondrial **dihydroorotate dehydrogenase (DHODH)** (`CHEMBL1966`, `Ki = 12.0 nM`, `pChEMBL = 7.92`; ADMET assay `CHEMBL612558`, `IC50 = 15.0 nM`, `pChEMBL = 7.82`), blocking *de novo* pyrimidine biosynthesis (`PMID:8132203`, `PMID:30663496`).

---

## 3. ChEMBL Pharmacology & Cytotoxic Off-Target Burden
- **Potent On-Target Cytotoxicity:** In ChEMBL (`86` nM records), brequinar exhibits sub-micromolar antiproliferative `GI50` values across NCI human tumor cell lines, including `ACHN` (`152.76 nM`, `CHEMBL614519`), `DU-145` (`262.42 nM`, `CHEMBL613508`), `SF-539` (`345.94 nM`, `CHEMBL614860`), and `HL-60` (`478.63 nM`, `CHEMBL383`).
- **Cellular & Mitochondrial Toxicity:** Recent human in vitro profiling in primary human hepatocytes (PHH) and renal proximal tubular cells (RPTEC/TERT1) demonstrated mitochondrial toxicity and activation of unfolded protein response, Nrf2, and p53 stress pathways (`0.3–100 uM`; `PMID:39900124`).
- **Selectivity Problem:** Because DHODH inhibition occurs at `Ki = 12.0 nM` (`pChEMBL = 7.92`), any systemic exposure sufficient to engage a putative off-target like MAO-B will inevitably induce profound systemic *de novo* pyrimidine depletion.

---

## 4. Human Pharmacokinetics, Oral Exposure & CNS Penetration
- **Oral Pharmacokinetics:** In Phase I single ascending oral dose studies (`0.5–4 mg/kg`) in transplant recipients (`PMID:9506007`), brequinar showed oral systemic absorption with low oral clearance (`12–19 mL/min`, compared to `~30 mL/min` in oncology patients) and a long terminal half-life (`t1/2 = 13–18 h`).
- **Plasma Protein Binding & Free Exposure:** Brequinar is `>98–99%` bound to human plasma albumin (free fraction `~0.4–1.6%`), severely restricting unbound `Cmax` relative to total plasma levels.
- **Poor BBB Penetration:** As an ionized carboxylate at physiological pH (`C(=O)[O-]`), brequinar exhibits poor blood-brain barrier penetration and fails to reach meaningful CNS exposure after systemic dosing—a fatal limitation for a central nervous system / neurodegeneration target such as MAO-B (`P27338`).

---

## 5. Clinical Safety & Trial Landscape
- **ClinicalTrials.gov (`4` trials):** Development in oncology and antivirals has stalled or failed—`NCT03760666` (relapsed/refractory AML, Phase 1/2, **TERMINATED**), `NCT05166876` (COVID-19 + dipyridamole, Phase 2, **TERMINATED**), alongside completed early COVID-19 studies `NCT04425252` (Phase 1/2) and `NCT04575038` (CRISIS2, Phase 2).
- **Dose-Limiting Toxicities (DLTs):** Phase I/II clinical trials documented a narrow therapeutic index dominated by **severe myelosuppression**—particularly acute **thrombocytopenia**, leukopenia, granulocytopenia, and anemia—correlated directly with prolonged leukocyte DHODH inhibition and plasma uridine depletion (`PMID:30663496`). Additional DLTs include **moderate-to-severe oral and gastrointestinal mucositis**, **desquamative maculopapular dermatitis**, gastrointestinal distress, and transaminase elevations (`PMID:8132203`, `PMID:30663496`).

## 6. Conclusion
Despite a clean computational docking pose (`-11.366 kcal/mol`) and structural novelty (`max_tanimoto = 0.2881`), **brequinar sodium (`CHEMBL300058`, CAS `96201-88-6`) is rejected for clinical safety**. Its `12.0 nM` DHODH inhibition drives severe myelosuppression and mucositis in humans, its `>98%` protein binding and poor BBB permeability prevent safe CNS MAO-B engagement, and its oncology/antiviral trials have largely been terminated or abandoned.