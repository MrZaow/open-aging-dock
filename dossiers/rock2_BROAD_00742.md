## Executive Summary & Verdict
**Verdict:** `PROMISING_NOVEL` | **Regimen Classification:** `CHRONIC_DAILY_CANDIDATE` (via approved oral prodrug fostemsavir)

**BMS-626529 (Temsavir; `CHEMBL3301620`, PubChem CID `11317439`)** is the active moiety of the FDA-approved HIV-1 gp120 attachment inhibitor prodrug **fostemsavir** (`BMS-663068`, Rukobia). It shows strong predicted affinity (`-10.004 kcal/mol`) and stable binding (`STABLE_BINDER`, RMSD `1.388 Å`) to **Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`, UniProt `O75116`)** with high structural novelty (`max_tanimoto = 0.2247`) and zero prior literature linking it to ROCK2 or aging. Because clinical dosing of fostemsavir achieves sub-micromolar unbound human plasma `Cmax` (`~425–690 nM`) with a well-characterized chronic safety profile, BMS-626529 merits experimental biochemical validation against ROCK2.

---

## 1. Novelty & Structural Binding Analysis
- **PubMed & Literature Novelty:** Zero publications (`pubmed_novelty = 0`) associate BMS-626529/temsavir with `ROCK2` (`O75116`) or cellular senescence/aging pathways. Known literature (`PMID:29920093`, `PMID:26423650`) exclusively characterizes temsavir as an HIV-1 gp120 attachment inhibitor.
- **Structural Distinctness:** `max_tanimoto = 0.2247` relative to known ROCK2 actives, indicating a distinct chemotype (`MW = 473.5 Da`, `XLogP = 1.7`, `5` rotatable bonds, `QED = 0.3448`).
- **Docking & Molecular Dynamics:** Consensus Vina score of **`-10.004 kcal/mol`** (`-10.013` and `-9.995 kcal/mol`), corresponding to a theoretical `Kd ≈ 46 nM` at 298 K (noting standard docking overestimation caveats). MD confirms `STABLE_BINDER` behavior (`RMSD = 1.388 Å`, interaction energy `-20.59 kcal/mol`) with `11` contacts (`4` polar) spanning key ROCK2 ATP-cleft/catalytic residues (`ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `PHE103_A`, `LYS121_A`, `LEU123_A`, `PHE136_A`, DFG-motif `ASP218_A`, and `ASP232_A`).

---

## 2. ChEMBL Pharmacology & Off-Target Profile
- **Primary Viral Target (`CHEMBL378`):** Potent HIV-1 antiviral activity (`EC50 = 0.1–16.2 nM` across assays in `CHEMBL3301620`).
- **Kinome / Off-Targets:** No ROCK2 (`CHEMBL2973`) or human kinase `IC50`/`Ki` data are recorded in ChEMBL (`CHEMBL3301620`). Screening entries show negligible inhibition of HDAC6 (`1.82%–8.67%`, `CHEMBL1865`) and SARS-CoV-2 (`-0.09%–24.51%`, `CHEMBL4303835`).
- **Preclinical ADMET (`CHEMBL3301620`):** Low aqueous solubility (`22.0 µg/mL` for free temsavir), high liver microsome stability (`87%–97%`), low CYP inhibition (`CYP3A4` `CHEMBL340` and `CYP2C19` `CHEMBL3622` `IC50 > 25,000 nM`), and minimal HeLa cytotoxicity (`CC50 > 300,000 nM`).

---

## 3. Human Oral Bioavailability & Exposure Margin
- **Prodrug Requirement & %F:** Due to poor aqueous solubility of parent BMS-626529, oral clinical delivery relies on its phosphonooxymethyl prodrug **fostemsavir** (`BMS-663068`), hydrolyzed by intestinal alkaline phosphatases to circulating temsavir. From the approved `600 mg` extended-release tablet, absolute oral bioavailability of temsavir is **`~26.9%`** (high-fat meals increase AUC by ~81%).
- **Clinical Dose & Unbound Plasma `Cmax`:** At the standard therapeutic regimen of **600 mg twice daily (BID)** (`PMID:26902761`), geometric mean steady-state total plasma `Cmax` is **`1,770 ng/mL` (`3.74 µM` / `3,738 nM`)**. With moderate plasma protein binding (unbound fraction `fu = 0.12–0.18` in healthy humans; `0.185` in ChEMBL), **unbound `Cmax` is `~425–690 nM`**.
- **PK/PD Alignment:** Unbound human `Cmax` (`~425–690 nM`) exceeds the docking-predicted `Kd` (`~46 nM`) by ~9–15×, though real-world ROCK2 potency must be confirmed (`IC50`/`Ki` < `500 nM` needed for meaningful target engagement at clinical doses).

---

## 4. Clinical Safety & Commercial Availability
- **Cardiac / hERG Profile:** In vitro `hERG IC50 ≈ 27 µM` (~63–64× above unbound clinical `Cmax`). At `600 mg BID`, QTcF prolongation is clinically minimal (`~4.3 ms`), whereas supratherapeutic exposure (`2,400 mg BID`) produces `Cmax`-dependent QTc prolongation (90% CI upper bound `11.2–13.3 ms`). No black-box warning exists, though caution applies in pre-existing QT prolongation/Torsades risk.
- **Hepatic / Systemic Safety:** Phase 1/2/3 trials (`PMID:26423650`, `PMID:25870057`, `PMID:25394039`, `NCT02674581`, `NCT02467335`) establish an acceptable chronic tolerability profile; ALT/AST elevations occur mainly with HBV/HCV co-infection, and IRIS is an HIV-specific class warning.
- **CAS & Availability:** Temsavir (`CAS 701213-36-7`) and fostemsavir (`CAS 959977-21-0`) are **Rx-only** (marketed as Rukobia 600 mg ER tablets) and available as research chemicals; **not OTC**.

---

## 5. Recommended Next Steps
1. Perform biochemical enzymatic `IC50`/`Ki` assay of BMS-626529 against recombinant human `ROCK2` (`O75116`) and `ROCK1` selectivity.
2. Run a broader human kinome selectivity panel to confirm lack of off-target kinase liabilities prior to senomorphic/aging cellular assays.