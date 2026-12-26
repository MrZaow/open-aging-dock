<!-- task_key=pk_cmax_audit:nnmt_NNMT_W1_08 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 `pk_cmax_audit`: `NNMT_W1_08` (`nnmt_NNMT_W1_08`)

### 1. Candidate Identity & Regulatory Status
- **Molecule**: `NNMT_W1_08` — 6-chloro-2-(trifluoromethyl)-1H-indole-3-carboxamide
- **SMILES**: `NC(=O)c1c(C(F)(F)F)[nH]c2cc(Cl)ccc12`
- **Formula / MW**: `C10H6ClF3N2O`, `262.62 g/mol` (computed)
- **Development Phase**: `AI Design` (de novo computational hit; docking consensus `-9.644 kcal/mol`, `md_verdict: null`)
- **Database Verification**:
  - **PubChem**: Exact SMILES and IUPAC name queries return `HTTP 404 (PUGREST.NotFound)` / `CID: 0`. Only the uncarboxylated building block 6-chloro-2-(trifluoromethyl)-1H-indole is indexed (`CID 29919191`, `C9H5ClF3N`, MW `219.59`, `XLogP 3.6`, `TPSA 15.8`).
  - **ChEMBL**: Substructure/similarity search (≥70% Tanimoto to `NNMT_W1_08` SMILES) returned `0` molecules.
  - **FDA / EMA Labels**: None (not an approved drug, OTC supplement, or clinical candidate).

### 2. Human Pharmacokinetics & BBB Penetration
Because `NNMT_W1_08` is an uncharacterized AI-designed compound with no PubMed entries (`pubmed_novelty: []`, `pubmed_pk_safety: []`) and no preclinical or clinical ADME studies:
- **Human Oral / Clinical Dosing Regimen**: N/A (none established; never dosed in humans).
- **Oral Bioavailability (`%F`)**: N/A (unmeasured in humans or preclinical species).
- **Plasma Protein Binding (`fu`)**: N/A (unmeasured; the lipophilic 6-Cl-2-CF3-indole core [`XLogP 3.6` for `CID 29919191`] suggests substantial protein binding potential, but exact `fu` is unknown).
- **Peak Plasma `Cmax` (Total & Unbound)**: N/A / `0 nM` verified in humans (no PK data exist).
- **Half-Life (`t1/2`)**: N/A (unmeasured).
- **BBB Penetration**: Unverified. While low MW (`262.62 g/mol`) and modest estimated polar surface area (indole NH `15.8` plus primary amide) are consistent with passive membrane permeability in principle, in vivo CNS `Kp,uu`, P-gp efflux, and metabolic stability (e.g., amide hydrolysis or indole oxidation) are completely untested.

### 3. Potency vs. Unbound Cmax & ClinicalTrials.gov Audit
- **Target Potency (`IC50` / `Ki`)**: No experimental biochemical or cellular `IC50` against human NNMT has been measured for `NNMT_W1_08` (only in silico docking score `-9.644 kcal/mol`). Thus, `Cmax,u / IC50` cannot be demonstrated to exceed `1×`—human systemic exposure is unestablished (`0 nM` verified).
- **PubMed Context**: A targeted PubMed search (`"NNMT inhibitor pharmacokinetics human"`) returned 8 hits (top IDs `42893289`, `40221009`, `40209950`, `39997705`, `30446221`), consisting of reviews, preclinical turnover-inhibitor/rat aldehyde-oxidase studies, or OCT2 biomarker papers—none report human clinical PK of an NNMT inhibitor or reference `NNMT_W1_08`.
- **ClinicalTrials.gov**: Pre-fetched trial count is `0`, and a direct ClinicalTrials.gov v2 API search for `NNMT` returned only 2 unrelated studies (`NCT04052464`, Completed endometrial implantation window gene-expression study; `NCT01144169`, Terminated hydroxychloroquine renal cell carcinoma study). Zero interventional clinical trials exist for `NNMT_W1_08` or any small-molecule NNMT inhibitor in aging or age-related indications.

### 4. Verdict: `PK_LOW_EXPOSURE`
`NNMT_W1_08` has no FDA/EMA label, no clinical trials, no human dosing regimen, and zero measured human `%F`, `fu`, or plasma `Cmax` (`N/A` / `0 nM`). Without preclinical ADME/PK characterization and experimental NNMT `IC50` validation, human systemic and target-site exposure cannot be confirmed.