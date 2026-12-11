## Target & Candidate Overview
- **Target**: `nlrp3` (NACHT, LRR and PYD domains-containing protein 3, `CHEMBL1741208`).
- **Candidate**: `BROAD_02316` — **ITI-214 (Lenrispodun)**, `CHEMBL3769414`, PubChem CID `42639643`, CAS `1160521-50-5`, Phase 1/2.
- **Docking Summary**: Ensemble Vina `-10.890 kcal/mol` (`conf1=-11.346`, `conf2=-10.435`), `max_tanimoto=0.1863`, QED `0.3823`, 11 contacts / 2 polar contacts (`ALA227_A`, `ALA228_A`, `ARG578_A`, `ASP662_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `LEU413_A`, `MET661_A`, `PHE410_A`).

## Verified ChEMBL Pharmacology & Selectivity
- **Primary Pharmacology**: Ultra-potent selective **PDE1 inhibitor** (`PDE1A Ki ~ 0.033–0.15 nM`; `PDE4A Ki = 62 nM`, high selectivity over PDE4D). PubChem assays: `0 / 17` active. Direct NLRP3 ChEMBL data: **0**.
- **Mechanistic Synergy Caveat**: PDE1 inhibition elevates cAMP/cGMP and suppresses neuroinflammation/microglial activation (PMID `31770590`), so cell-based inflammasome assays must distinguish direct NLRP3 NACHT binding from indirect PKA/PKG-mediated NLRP3 phosphorylation.

## PubMed Novelty & Clinical PK/Safety
- **PubMed Novelty**: `"ITI214" AND NLRP3` returned **0 hits**.
- **Clinical Safety & PK**: Oral BBB-penetrant clinical agent evaluated in Phase 1/2a trials (healthy volunteers, Parkinson disease, HFrEF at 30–90 mg oral doses) with **favorable safety and tolerability**, dose-proportional oral `Cmax`, and modest arterial vasodilation without dose-limiting hemodynamic or organ toxicity. High plasma protein binding requires confirming direct NLRP3 IC50 relative to unbound brain/plasma `Cmax,u`.

## Regimen Classification & Verdict
- **Regimen Fit**: **`CHRONIC_DAILY_CANDIDATE`** based on Phase 1/2 oral safety profile -> **`PROMISING_NOVEL`**. Advance to OpenMM MD and run recombinant NLRP3 ATPase binding assay (vs MCC950 control) alongside cell-based IL-1beta counter-screen with PDE1/PKA controls. Available via CAS `1160521-50-5`.