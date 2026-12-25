<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL97238 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## 1. Identity & RDKit Physicochemical Profile
- **Candidate ID**: `nlrp3_CHEMBL97238` | **Target**: `nlrp3` | **ChEMBL ID**: `CHEMBL97238` (pref_name: `None`, max_phase: `null (preclinical/catalog)`, oral/parenteral/topical: `False/False/False`)
- **PubChem CID**: `279527` | **InChIKey**: `TWCRDMVGDPFTHE-UHFFFAOYSA-N` | **Synonyms (sample)**: NSC130226, CHEMBL97238, 3-chloro-4-[2-[2-chloro-4-(4,6-diamino-2,2-dimethyl-1,3,5-triazin-1-yl)phenyl]ethyl]benzenesulfonyl fluoride, 3-chloro-4-{2-[2-chloro-4-(4,6-diamino-2,2-dimethyl-1,3,5-triazin-1(2H)-yl)phenyl]ethyl}benzenesulfonyl fluoride
- **SMILES**: `CC1(C)N=C(N)N=C(N)N1c1ccc(CCc2ccc(S(=O)(=O)F)cc2Cl)c(Cl)c1`
- **RDKit Descriptors**: MW = `472.37` Da, ALogP = `3.62`, TPSA = `114.14` A^2, HBD = `2`, HBA = `7`, RotB = `5`, Ro5 violations = `0`, QED = `0.6456`
- **RDKit Structural Alerts**: PAINS = 0 (none); Brenk = 0 (none)

## 2. Human Clinical & PK Evidence (Live HTTP Audit)
- **ClinicalTrials.gov v2**: `0` studies found for query `"CHEMBL97238"`.
- **OpenFDA**: drug/label HTTP `404` (`0` hits); drug/event HTTP `404` (`0` hits).
- **ChEMBL Clinical Data**: `0` mechanisms (`chembl_mechanisms=0`), `0` drug indications (`chembl_indications=0`), `0` FDA drug warnings (`chembl_warnings=0`), `first_approval=null`.
- **EuropePMC**: Literature hits linked/retrieved: PMID:1895302.
- **Human PK Parameters**: `0` human PK records available (no human Cmax, fu, %F, AUC, or half-life reported).

## 3. ChEMBL Bioactivity & Safety Gate Assessment
- **ChEMBL Activities (`1` total, `CHEMBL1125208`, `PMID:1895302`, 1991)**:
  - `CHEMBL4564` (`Dihydrofolate reductase`, *Mus musculus* L1210 leukemia tumors, assay `CHEMBL668842`): `Log 1/C = 8.33` (`standard_units: null`).
- **Structural Reactivity Alert**:
  - PubChem CID `279527` (`NSC130226`). While RDKit PAINS and Brenk catalogs return `0` matches, the SMILES explicitly carries a reactive electrophilic benzenesulfonyl fluoride (`S(=O)(=O)F`) covalent warhead.
- **PK & Safety Conclusion**: Potent DHFR antifolate inhibition (`Log 1/C = 8.33`) plus reactive `-SO2F` warhead and `0` human PK/Cmax/fu/%F data (`PK_SAFETY_BLOCK`).