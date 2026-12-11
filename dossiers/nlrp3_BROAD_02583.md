## Target & Candidate Overview
- **Target**: `nlrp3` (NACHT, LRR and PYD domains-containing protein 3, `CHEMBL1741208`).
- **Candidate**: `BROAD_02583` — **Lumacaftor**, `CHEMBL2103870`, PubChem CID `16678941`, CAS `936727-05-8`, Launched (`max_phase = 4.0`, oral).
- **Docking Summary**: Ensemble Vina `-10.530 kcal/mol`, `max_tanimoto=0.1951`, QED `0.5801`, 14 contacts / 5 polar contacts (`ARG578_A`, `ASP662_A`).

## Verified ChEMBL Pharmacology, PK & Novelty
- **ChEMBL Profile**: `CFTR EC50 = 80 nM`, **`PXR (NR1I2) AC50 = 200 nM`** (strong clinical CYP3A4/2C inducer!), `hERG AC50 > 30,000 nM`, `0 / 445` active PubChem assays.
- **PubMed Check**: `2` hits (`PMID 32118580`, `34299226`) showing CFTR modulator combinations reduce NLRP3/IL-1beta inflammation in cystic fibrosis monocytes **indirectly via CFTR correction** — direct NLRP3 NACHT binding is untested.
- **Oral PK & Protein Binding Trap**: Oral absorption yields high total `Cmax` (`~55 uM` at 400 mg q12h), but human plasma protein binding is **`>= 99.97%` (`fu <= 0.0003`)**, giving **unbound `Cmax,u ~ 16 nM`**. Strong `CYP3A4` induction causes major drug-drug interactions, plus Orkambi LFT/respiratory warnings.

## Regimen Classification & Verdict
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY`** -> **`UNCERTAIN_NEEDS_DATA`**. Advance to OpenMM MD and cell-free recombinant NLRP3 ATPase IC50 (must be `<= 20 nM` to match `Cmax,u ~ 16 nM`, plus PXR/CYP3A4 DDI caution).