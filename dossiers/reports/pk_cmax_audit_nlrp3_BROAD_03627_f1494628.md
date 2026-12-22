<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03627 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PTC-028 -> NLRP3 (`nlrp3_BROAD_03627`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status and PK Data Availability
- **Identity & Status**: Unapproved preclinical benzimidazolyl-pyrazinamine (`BROAD_03627`, PubChem `CID 73427235`, `JEZGPBWIZWPDHP-UHFFFAOYSA-N`, CAS `1782970-28-8`), absent from ChEMBL (`0` records by InChIKey or name). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **Physicochemical & PK Gaps**: PubChem reports `MW 405.3`, `XLogP 4.7`, `TPSA 55.6 Å²`, `HBD 1`, `HBA 9`. Although described qualitatively as orally bioavailable in mice (`PMID:29158468`), **zero human PK (`Cmax`, `%F`, `fu`, `t1/2`, CSF) and zero numerical ChEMBL PK/ADME data** exist across all queried APIs.

## 2. Mechanism and Severe Cytotoxic Safety Blockers
- **Targets vs. NLRP3**: Zero experimental `NLRP3` bioactivity (`-10.252 kcal/mol` docking only, `md_verdict: null`).
- **Safety Blockers (Anti-Mitotic / Cytotoxic)**:
  1. **Tubulin Polymerization & G2/M Mitotic Arrest (`PMID:33037737`, `PMID:32232850`)**: Structural analog of `PTC596` (unesbulin); directly disrupts microtubule dynamics, causing **G2/M mitotic arrest**, **`MCL-1`/`BCL2` downregulation**, `AKT`/`MYC` suppression, `p53` pathway activation (`PMID:40594589`), and apoptosis across MDS, myeloma, neuroblastoma, endometrial, and ovarian models (`PMID:29158468`, `PMID:30026381`).
  2. **Mitochondrial / Bioenergetic Collapse (`PMID:29158468`)**: Triggers BMI-1 hyperphosphorylation depletion with concurrent **ATP depletion, compromised mitochondrial redox balance, and caspase-dependent apoptosis**.
  3. **Normal Immune / Hematopoietic Cytotoxicity (`PMID:37799772`)**: Depleted splenic and bone-marrow antibody-secreting plasma cells in mice and **reduced ex vivo survival of plasma cells from healthy human donors**, demonstrating non-oncology hematologic toxicity.

## 3. Conclusion
- Anti-mitotic tubulin disruption, mitochondrial ATP collapse, cytotoxicity to healthy human plasma cells, and zero human PK or `NLRP3` data dictate `PK_SAFETY_BLOCK`.