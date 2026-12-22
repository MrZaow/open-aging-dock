# Tier 1 Primary Audit: Clesacostat (`CHEMBL4567446`) vs. ROCK2 (`CHEMBL2973`)

## Executive Summary & Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(conditional — unvalidated for ROCK2; chronic daily monotherapy at `>=40 mg/day` causes mechanism-based hypertriglyceridemia and thrombocytopenia, while lower tolerated doses yield only `~16 nM` unbound plasma `Cmax` due to hepatoselective partitioning)*
- **Key Takeaway:** Clesacostat (`PF-05221304`) is a Phase 2, liver-targeted dual ACC1/ACC2 inhibitor with zero biochemical evidence of ROCK2 (`CHEMBL2973`) inhibition, unfavorable hepatoselective systemic exposure (`fu = 0.006`), and dose-limiting ACC1/ACC2 liabilities (`hypertriglyceridemia` at `>=40 mg/day`, `platelet declines` at `>=60 mg/day`).

---

## 1. Novelty & Target Alignment (`ROCK2`, `CHEMBL2973`)
- **Literature Novelty:** EuropePMC/PubMed queries (`PMID:42719321`, `PMID:37061196`, `PMID:34564899`) return zero experimental studies linking clesacostat (`PF-05221304`) to ROCK2 (`CHEMBL2973`); co-mentions occur exclusively in MASH/MASLD reviews discussing ACC inhibitors and ROCK2 inhibitors as distinct therapeutic classes.
- **ChEMBL Target Evidence:** Across 89 bioactivity records for `CHEMBL4567446`, **0 records** test `CHEMBL2973` (ROCK2) or any serine/threonine kinase.
- **In Silico Docking & Structural Novelty:** Consensus Vina score is strong (`-10.168 kcal/mol`; `conf1 = -10.405`, `conf2 = -9.931 kcal/mol`), with `max_tanimoto = 0.2424` (novel spiro-pyrazolocyclohexanone carboxylic acid scaffold, `QED = 0.5536`) and `16` contacts (`2` polar) spanning P-loop/DFG residues (`GLY99_A`, `GLY101_A`, `GLY104_A`, `GLU105_A`, `ASP218_A`, `ALA231_A`, `ASP232_A`). However, `md_verdict` is `null` (no MD stability confirmation) and sparse polar contacts (`2`) for a negatively charged carboxylate-bearing scaffold warrant caution against non-specific docking inflation.

---

## 2. ChEMBL Pharmacology & Off-Target Profile
- **Primary On-Target Potency (ACC1/ACC2):**
  - Human ACC1 (`CHEMBL3351`): `IC50 = 12.4 nM` (uncompetitive), `31.0–33.0 nM` (recombinant assay).
  - Human ACC2 (`CHEMBL4829`): `IC50 = 8.66 nM` (uncompetitive), `25.12–30.0 nM` (recombinant assay).
  - Rat ACC1 (`CHEMBL2397`) `IC50 = 7.53 nM`; rat hepatic de novo lipogenesis (DNL) `EC50 = 5.4 nM` (`CHEMBL612545`).
- **Hepatoselective Transporter Uptake:** Active substrate for hepatic OATP/NTCP uptake transporters—OATP2B1 (`CHEMBL1743124`, ratio `7.0`), OATP1B1 (`CHEMBL1697668`, ratio `3.5`; inhibition `IC50 = 11,700 nM`), NTCP (`CHEMBL5287`, ratio `3.2`), and OATP1B3 (`CHEMBL1743121`, ratio `2.5`; inhibition `IC50 = 137,000 nM`)—yielding a `132.0` unbound liver-to-plasma ratio (`Kp = 78.0`; `24,600 ng/mL` liver vs. `314 ng/mL` plasma at `10 mg/kg PO` in rat, `CHEMBL612558`).
- **Clean Off-Target & Metabolic Panel:** No meaningful inhibition (`IC50 > 20,000–94,000 nM`) across BSEP (`CHEMBL6020`, `94,000 nM`), ABCG2 (`CHEMBL5393`, `68,000 nM`), MRP1 (`CHEMBL3004`, `39,000 nM`), OCT2/OAT3/OAT1 (`>30,000 nM`), UGT1A4/1A6/1A9/2B7/2B15 (`>20,000 nM`), or CYPs 1A2/2B6/2C8/2C9/2C19/2D6/3A4 (`>50,000 nM` reversible; weak in vitro CYP3A TDI without clinical DDI at `15 mg BID`, `PMID:38362827`).

---

## 3. Human Oral PK, Bioavailability & Unbound Exposure vs. Predicted Affinity
- **Oral Absorption & Disposition (`PMID:35382680`):** Following a `50 mg` oral `[14C]` dose in humans, `89.9%` was recovered (`81.7%` feces, `8.2%` urine; `35.6%` unchanged parent in feces), indicating `~64%` oral absorption (`fa`). Unchanged parent accounts for `96.1%` of circulating plasma radioactivity, with `t1/2 = 14–18 h` (`PMID:32065514`) and minimal food effect.
- **Unbound Plasma `Cmax` vs. Target Affinity:** At the Phase 2 clinical dose of `15 mg BID` (`30 mg/day`), Day 7 steady-state geometric mean total `Cmax` is `1,337 ng/mL` (`2,660 nM` at MW `502.6`, `PMID:38362827` / `PMC10870243`). Using human plasma `fu = 0.006` (`CHEMBL612558`), unbound systemic `Cmax,u` is **`~16.0 nM`**.
- **Translational Mismatch:** While `16.0 nM` unbound (amplified `~132x` in hepatocytes) potently engages ACC1/ACC2 (`IC50 = 8.7–33 nM`), **extrahepatic ROCK2 engagement is severely PK-limited**. Unless clesacostat possesses unverified single-digit-nanomolar ROCK2 affinity—which is improbable without kinase hinge pharmacophore validation—potent ACC1/ACC2 inhibition would occur well below any systemic ROCK2-active exposure.

---

## 4. Clinical Safety, CAS & Commercial Availability
- **Clinical Safety (`PMID:32065514`, `PMID:38362827`, `PMID:40753985`, `PMID:40996355`):**
  - Evaluated in Phase 1 (`NCT02871037`, `NCT03309202`, `NCT03871439`) and Phase 2 MASH trials (`NCT03248882`, `NCT03776175`, `NCT04321031` MIRNA).
  - **Negative genetic/cardiac red flags:** Ames test (`TA98/100/1535/1537`) and micronucleus assays (`CHO`, `TK6`) are negative; `hERG` (`CHEMBL240`) was assayed at `100 uM` without a flagged `IC50` liability.
  - **Mechanism-based & hepatic toxicities:** Repeat dosing yielding `>=90%` DNL inhibition causes **asymptomatic hypertriglyceridemia (`>=40 mg/day`)** and **reversible platelet count reductions (`>=60 mg/day`)** (`PMID:32065514`, mirrored in cynomolgus monkey at `>=30 mg/kg PO`, `CHEMBL612558`), necessitating co-administration with the DGAT2 inhibitor ervogastat in Phase 2 (`PMID:40753985`). One healthy subject (`1/7`) on `15 mg BID` discontinued for reversible ALT/AST/GGT elevation (`PMID:38362827`). In hepatic impairment (`25 mg`), unbound AUC rises `70%` (mild), `83%` (moderate), and `166%` (severe) (`PMID:40996355`).
- **CAS & Commercial Availability:** Verified CAS `1370448-25-1` (also `2248008-98-0`; `PubChem CID: 57496611`). Unapproved investigational Pfizer agent—**not commercially approved or OTC** (available only as a research reagent).

---

## 5. Recommended Next Steps
1. Run biochemical `TR-FRET` / `ADP-Glo` `IC50` for clesacostat against human ROCK2 (`CHEMBL2973`) and ROCK1, plus a kinome panel.
2. Perform explicit-solvent MD (`>=100 ns`) on the docked ROCK2 complex to test hinge-binding stability.
3. Deprioritize for systemic ROCK2 aging repurposing unless sub-10 nM ROCK2 selectivity over ACC1/ACC2 is demonstrated (unlikely given hepatoselective OATP/carboxylate design).