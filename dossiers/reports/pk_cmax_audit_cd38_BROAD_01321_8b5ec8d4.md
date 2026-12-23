<!-- task_key=pk_cmax_audit:cd38_BROAD_01321 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: D-4476 -> CD38 (`cd38_BROAD_01321`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical kinase tool compound (`max_phase=null` in `CHEMBL410456`; `0` CT.gov trials for `D-4476`/`D4476`; OpenFDA `404`; note `Bulevirtide` was excluded as an unrelated ChEMBL text-search artifact).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or quantitative in vivo BBB/PK data** are published in EuropePMC, ChEMBL, or CT.gov. Physicochemical properties (`MW 398.42`, `ALogP 3.68`, `PSA 103.12 A^2`, `HBD 2`) include high polar surface area (`>100 A^2`), disfavoring CNS penetration, and cell-culture studies routinely require `10–62.5 uM` concentrations (`PMID:22415086`, `PMID:41986173`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL410456`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.55`, `0` hERG records.
- **Targets vs. CD38**: Multi-isoform **Casein Kinase 1 (`CK1`) and `ALK5` inhibitor**: **`CSNK1E` (`CHEMBL4937`, `IC50 = 88.0–338 nM`)**, **`CSNK1D` (`CHEMBL2828`, `IC50 = 157–300 nM`)**, **`CSNK1A1` (`CHEMBL2793`, `IC50 = 300–321 nM`)**, **`ALK5`/`TGFBR1` (`CHEMBL4439`, `IC50 = 500 nM`)**, and `p38-alpha` (`IC50 = 4,154 nM`; `PMID:14710188`, `PMID:17850214`). Zero experimental `CD38` bioactivity (`19` potent ChEMBL records); docking `-10.581 kcal/mol` (`STABLE_BINDER`, `1.651 A` RMSD).
- **Safety / Cytotoxicity**: ChEMBL HEK293T multiplex toxicity profiling records `38%` apoptotic cells and `23%` pyknotic nuclei; `D-4476` induces p53/Mdm2 activation, G0/G1 and G2/M arrest, and apoptosis in myeloma/AML/prostate cancer cells (`PMID:19759023`, `PMID:24962017`, `PMID:41986173`) and disorganizes keratin/desmosomes (`PMID:27222304`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Complete absence of human and in vivo PK (`Cmax`/`%F`/`fu`), `PSA 103.12 A^2`, `88–500 nM` `CK1/ALK5` polypharmacology, and cellular apoptosis/cytotoxicity confirm `PK_LOW_EXPOSURE`.