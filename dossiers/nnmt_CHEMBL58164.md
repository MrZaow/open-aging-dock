## Target & Candidate Overview
- **Target**: `nnmt` (Nicotinamide N-methyltransferase, `CHEMBL2346486`).
- **Candidate**: `CHEMBL58164` (5-chloro-4-oxo-1,2,3,4-tetrahydroquinoline-2-carboxylic acid), PubChem CID `15168452`, MW `225.63`, ALogP `1.79`, PSA `66.40`, RotB `1`, QED `0.7649`.
- **Docking Summary**: Ensemble Vina `-8.671 kcal/mol` (`conf1=-8.354`, `conf2=-8.988`, LE ~`0.58`), `max_tanimoto=0.2143`, 12 contacts / **6 polar contacts** (`SAH301_A`, `ASP167_A`, `ASP197_A`, `SER213_A`, `TYR20_A`, `TYR204_A`).

## Verified ChEMBL / PubChem / PubMed Audit
- **ChEMBL & PubChem**: Only 1 weak record (`rat NMDA receptor IC50 = 6,960 nM`, `CHEMBL1126052`); `0 / 7` active PubChem assays; `0` PubMed NNMT hits.
- **Next Steps**: Zero structural alerts and strong SAH-adjacent polar anchoring; advance to **OpenMM MD** and explore fragment-growing analogs (no registered CAS, easy 2–3 step aza-Michael/cyclization synthesis).