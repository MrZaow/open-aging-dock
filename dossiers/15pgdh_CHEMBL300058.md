# Primary Audit: BREQUINAR SODIUM (`CHEMBL300058`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict & Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`**

---

## 1. Executive Summary & Target-Safety Paradox
Although **brequinar sodium** (`CHEMBL300058`; CAS `96201-88-6`; PubChem CID `23663964`) demonstrates strong *in silico* binding to **15-hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH, `CHEMBL1293255`)** with a consensus docking score of **-10.264 kcal/mol** (`-10.792` / `-9.735 kcal/mol`), stable molecular dynamics (**`STABLE_BINDER`**, mean RMSD `2.698 Å`, interaction energy `-21.66 kcal/mol`), and high scaffold novelty (`max_tanimoto = 0.1786`), it is **unsuitable for aging/regenerative repurposing**. Brequinar is an ultra-potent, clinical-stage **dihydroorotate dehydrogenase (DHODH, `CHEMBL1966`)** inhibitor (`Ki = 12.0 nM`) whose mechanism causes systemic pyrimidine depletion, antiproliferative cytotoxicity, myelosuppression, and mucositis. Inhibiting DHODH directly counteracts the tissue-regenerative rationale of 15-PGDH inhibition.

---

## 2. In Silico Binding & PubMed Novelty
- **Computational Profile:** Consensus score `-10.264 kcal/mol` (`QED = 0.5298`), forming **15 contacts** (2 polar) across active-site and cofactor-adjacent residues (`GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A, PRO183_A, SER138_A`).
- **PubMed Novelty:** **Novel for 15-PGDH.** Pre-fetched PubMed novelty queries returned `0` hits, and literature searches confirm brequinar has not been published as a 15-PGDH (`HPGD`) inhibitor or modulator; its established pharmacology is selective DHODH blockade.

---

## 3. ChEMBL Pharmacology & Off-Target Cytotoxicity
ChEMBL37 records (`86` nM-range entries) highlight severe on-target potency against DHODH and broad antiproliferative cytotoxicity across human tumor cell lines:
- **Primary Target (`CHEMBL1966`, mitochondrial DHODH):** `Ki = 12.0 nM` (`pChEMBL = 7.92`).
- **ADMET / Potency Record (`CHEMBL612558`):** `IC50 = 15.0 nM` (`pChEMBL = 7.82`).
- **Cytotoxic / Antiproliferative Cell-Line `GI50` Values:**
  - `CHEMBL614519` (ACHN renal): `152.76 nM`
  - `CHEMBL613508` (DU-145 prostate): `262.42 nM`
  - `CHEMBL614860` (SF-539 CNS): `345.94 nM`
  - `CHEMBL383` (HL-60 leukemia): `478.63 nM`
  - `CHEMBL614078` (MDA-N melanoma): `630.96 nM`
  - `CHEMBL614388` (UO-31 renal): `1,135.01 nM`

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Protein Binding
- **Plasma Protein Binding:** Brequinar is heavily bound to human plasma proteins, predominantly human serum albumin, at **`>98%` to `>99%`** (`PMID: 1216340`), leaving an unbound fraction (`fu`) below `0.02`.
- **Route, Bioavailability & Dosing Realism:**
  - Historical Phase I/II oncology trials administered brequinar **intravenously** (`36–300 mg/m²/day` × 5 days, `PMID: 2743343`; or `1,200–1,800 mg/m²` RP2D / `2,250 mg/m²` MTD every 3 weeks, `PMID: 2682431`).
  - More recent repurposing trials (Clear Creek Bio) evaluated **oral** regimens (e.g., `100 mg` once daily for 5 days in outpatient COVID-19, `NCT04575038`, `NCT04425252`), indicating sufficient oral absorption for acute short-course dosing; however, exact human absolute oral bioavailability (`%F`) and unbound clinical `Cmax` values from these oral Phase 2 studies are not publicly detailed.
  - Critically, because DHODH inhibition occurs at `Ki = 12.0 nM`, any systemic unbound concentration required to meaningfully engage an off-target like 15-PGDH would be pharmacologically indistinguishable from—or well above—cytotoxic DHODH-inhibiting exposure.

---

## 5. Clinical Safety, Trials & Regimen Fit
- **Dose-Limiting Toxicities (DLTs):** Phase I/II human clinical studies (`PMID: 2743343`, `PMID: 2591433`, `PMID: 2682431`) established a narrow therapeutic index dominated by:
  1. **Myelosuppression:** Rapid-onset **thrombocytopenia** (correlating with plasma AUC), leukopenia, neutropenia, and anemia.
  2. **Mucositis / Stomatitis:** Moderate-to-severe oral and gastrointestinal mucositis correlating with `Cmax` and AUC.
  3. **Dermatologic & Hepatic Toxicity:** Severe maculopapular rash / desquamative dermatitis, nausea/vomiting/diarrhea, and transient liver transaminase elevations.
- **Clinical Trial Landscape:** Of 4 registered trials (`NCT04575038` Phase 2 COVID-19 completed; `NCT04425252` Phase 1/2 COVID-19 completed; `NCT05166876` Phase 2 COVID-19 + dipyridamole **terminated**; `NCT03760666` Phase 1/2 relapsed/refractory AML **terminated** for lack of efficacy), none support chronic administration.
- **Mechanistic Contradiction:** 15-PGDH inhibition for aging/sarcopenia aims to preserve PGE2 to drive tissue stem-cell proliferation and repair, whereas DHODH blockade (`Ki = 12 nM`) halts *de novo* pyrimidine synthesis and impairs proliferating progenitors.
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unacceptable myelosuppressive, mucosal, and antiproliferative toxicity; contraindicated for chronic or regenerative geroprotection).

---

## 6. CAS & Commercial / OTC Access
- **CAS Number:** `96201-88-6` (PubChem CID `23663964`, MW `397.3 g/mol`).
- **Availability:** Investigational Phase 2 drug; **not FDA-approved**, **not available OTC**, and **not an inexpensive generic**. Available solely as a specialized research chemical from laboratory suppliers (e.g., Sigma-Aldrich, Selleckchem).