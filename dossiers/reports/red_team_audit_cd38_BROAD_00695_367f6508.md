<!-- task_key=red_team_audit:cd38_BROAD_00695 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification
- **Compound**: Bictegravir (`CHEMBL3989866`, PubChem CID `90311989`, CAS `1611493-60-7`), Launched HIV-1 integrase strand transfer inhibitor (`EC50 = 1.0–5.0 nM`), OpenMM `STABLE_BINDER` (`RMSD 1.974 A`).
- **PubMed Novelty Check**: `"bictegravir" AND CD38` returned 1 hit (PMID `42953116`, DEBATE HIV trial), where CD38 was measured solely as a monocyte activation biomarker — **zero evidence of direct CD38 enzymatic inhibition**.
- **PK & Cmax Realism**: Plasma protein binding is **>99%** (`fu ~ 0.0025`). At 50 mg QD (`Cmax ~ 6,150 ng/mL` = ~13.7 uM), unbound `Cmax,u` is **~34–41 nM**. ChEMBL confirms `OCT2 (SLC22A2) IC50 = 487 nM` (benign serum creatinine rise); `0 / 24` PubChem active assays.
- **Regimen & Required Counter-Screens**: Safe `CHRONIC_DAILY_CANDIDATE` profile in HIV-negative cohorts (never give as monotherapy to HIV+ individuals), but its hydroxy-pyridone carbamoyl **Mg2+/Zn2+ two-metal chelator** core may cause assay interference or non-selective metalloenzyme binding.
- **Verdict**: **`NEEDS_COUNTER_SCREEN`** — run recombinant CD38 NADase IC50 (vs 78c) with EDTA/cation-buffered controls to test whether potency reaches `<= 40 nM` (`Cmax,u`).