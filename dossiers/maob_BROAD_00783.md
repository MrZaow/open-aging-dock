# Tier 1 Primary Audit: Brequinar (`BROAD_00783`) for Monoamine Oxidase B (`CHEMBL2039`)

## 1. Executive Summary & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/CNS repurposing)
- **Compound:** Brequinar (`CHEMBL38434`; sodium salt `CHEMBL300058`; PubChem CID `57030`; CAS `96187-53-0`; MW `375.4` g/mol; XLogP `5.6`; QED `0.4883`; 3 rotatable bonds)
- **Target:** Human Monoamine Oxidase B / MAO-B (`CHEMBL2039`; UniProt `P27338` / `AOFB_HUMAN`)
- **Commercial / Regulatory Status:** Investigational Phase 2 small molecule (`max_phase = 2.0` in ChEMBL); **not FDA-approved and not available OTC** (sold strictly as a research chemical/API).

---

## 2. Computational Binding & Target Novelty
- **Docking & Molecular Dynamics:** Strong consensus docking affinity (`-11.907 kcal/mol`; conf1 `-12.572`, conf2 `-11.242`), 11 protein-ligand contacts (3 polar) spanning active-site/FAD-cavity residues (`CYS172_A`, `FAD600_A`, `GLN206_A`, `ILE199_A`, `ILE316_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `PRO102_A`, `TYR326_A`), low scaffold similarity to known MAO-B ligands (`max_tanimoto = 0.2982`), and MD `STABLE_BINDER` (`RMSD = 1.188 Å`, interaction energy `-46.24 kcal/mol`).
- **PubMed & ChEMBL Novelty:** Literature query `brequinar AND ("MAO-B" OR "MAOB" OR "monoamine oxidase")` returned **`0` PubMed records**, and ChEMBL holds **`0` bioactivity records** for `CHEMBL38434` against MAO-B (`CHEMBL2039`) or MAO-A (`CHEMBL1951`). The MAO-B hypothesis is computationally novel, but unvalidated experimentally.

---

## 3. Known Pharmacology & Potent Primary Target Liability
- **Potent hDHODH Inhibition (`CHEMBL1966`):** Brequinar is a canonical, low-nanomolar inhibitor of human mitochondrial **dihydroorotate dehydrogenase (hDHODH)**, the rate-limiting enzyme of *de novo* pyrimidine biosynthesis:
  - `IC50 = 3.0 nM` (`PMID:20153645`), `6.0–10.0 nM` (`PMID:23452331`), `8.0 nM` (`PMID:16246558`), and `Ki = 12.0 nM` (`CHEMBL1128771`).
  - Functional human lymphocyte proliferation suppression (MLR): `IC50 = 15.0 nM` (`CHEMBL612558`).
- **Selectivity Trap:** Because brequinar inhibits hDHODH at single-digit nanomolar concentrations, any systemic exposure capable of engaging MAO-B in vivo will cause near-complete *de novo* pyrimidine depletion in proliferating host tissues.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Unbound Cmax Analysis
- **Oral Bioavailability (`%F`) & Route:** ChEMBL records `oral: false` for `CHEMBL38434` because historical oncology development relied on IV infusion due to erratic absorption and a narrow therapeutic index (`PMID:9740540`). Preclinical oral bioavailability in C57 mice is `F = 72.0%` (`CHEMBL612558`), and oral dosing was evaluated in transplant (0.5–4 mg/kg) and COVID-19 Phase 2 trials (`NCT04575038` CRISIS2, 100 mg/day oral for 5 days; `NCT04425252`), though definitive human absolute `%F` is not established in public ChEMBL/registry data.
- **Human Cmax vs. Unbound Fraction (`Fu`):**
  - Human IV PK (`PMID:29727569` / `CHEMBL4219256`): at `8 mg/m²` and `16 mg/m²` (10-min IV infusion), total `Cmax = 4,795.27 nM` and `7,192.9 nM` (`AUC = 3,200–3,800 ng·hr/mL`; `t1/2 = 2.9–4.3 h`; `Vdss = 7.48–11.6 L/m²`; longer terminal `t1/2 ~ 8–15 h` reported in higher-dose oncology Phase I studies, `PMID:9740540`).
  - **Extreme Plasma Protein Binding:** Human serum protein binding is `PPB = 98.83%`, with unbound fraction `Fu = 0.0039` (`CHEMBL612558`; literature range ~0.4–1.6%).
  - **Free-Drug Concentration:** Even at low IV doses (`8–16 mg/m²`), unbound `Cmax` (`4,795–7,193 nM × 0.0039`) is **`~18.7–28.1 nM`**—already exceeding the `3–12 nM` `IC50`/`Ki` for hDHODH, while leaving limited free drug (`<30 nM`) and poor expected BBB penetration for an ionized carboxylic acid (`XLogP = 5.6`; `PMID:42119261` highlights the need to replace/modify brequinar-like carboxylates to achieve BBB permeability).

---

## 5. Clinical Safety & Toxicity Assessment
- **Dose-Limiting Toxicities (DLTs):** Phase I/II oncology trials established a narrow therapeutic window (`PMID:9740540`, `PMID:30663496`) dominated by **myelosuppression** (dose-dependent **thrombocytopenia** and **leukopenia/neutropenia**), **severe desquamative dermatitis/maculopapular rash**, **mucositis/stomatitis**, GI toxicity (diarrhea, nausea, vomiting), and reversible hepatic transaminase elevations.
- **Immunosuppression & Cytotoxicity:** Potent *de novo* pyrimidine starvation (`hDHODH IC50 = 3–10 nM`, `MLR IC50 = 15 nM`) suppresses bone marrow progenitors, mucosal epithelium, and immune cell proliferation; DHODH inhibitors also carry class embryotoxic/teratogenic risk.
- **Cardiotoxicity / Other:** No hERG (`CHEMBL240`) assay data are recorded in ChEMBL (`0` records).
- **Trial Outcomes:** Acute/refractory AML trial `NCT03760666` and COVID-19 dipyridamole trial `NCT05166876` were `TERMINATED`; outpatient COVID-19 Phase 2 `NCT04575038` (CRISIS2) failed to show clinical/virologic efficacy.

## 6. Conclusion
Despite novel computational MAO-B docking/MD scores, brequinar (`CHEMBL38434`, CAS `96187-53-0`) is **disqualified (`REJECTED_CLINICAL_SAFETY`)** for chronic or intermittent aging/MAO-B repurposing due to single-digit nanomolar hDHODH inhibition (`IC50 = 3–10 nM`), extreme plasma protein binding (`98.83%`, `Fu = 0.0039`), limited CNS access, and well-documented clinical myelosuppression, mucositis, and dermatologic toxicity.