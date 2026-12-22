## Executive Summary & Verdict
- **Candidate:** Cipargamin (KAE609 / NITD609; `CHEMBL1082723`; PubChem `CID:44469321`; CAS `1193314-23-6`, `1252008-89-1`)
- **Target:** Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`; UniProt `O75116`)
- **Tier 1 Verdict:** `PROMISING_NOVEL`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY`

Cipargamin is a Phase 2 clinical spiroindolone antimalarial (`PfATP4` inhibitor) demonstrating strong consensus docking to the ROCK2 ATP-binding pocket (`-10.971 kcal/mol`), high scaffold novelty (`max_tanimoto = 0.1954`), zero prior literature linking it to ROCK2 or aging, and an acceptable short-course clinical safety profile (`PMID:34930267`). Because human clinical exposure is limited to 1–3 day acute regimens, plasma protein binding is very high (`>99.7%`), and early trials flagged transient asymptomatic transaminase elevations, it is classified as **`INTERMITTENT_PULSE_ONLY`** pending biochemical ROCK2 `IC50` verification, molecular dynamics (MD), and chronic toxicology evaluation.

---

## 1. Structural & Literature Novelty
- **Docking & Binding Mode:** Consensus affinity is `-10.971 kcal/mol` (`conf1 = -11.131 kcal/mol`, `conf2 = -10.811 kcal/mol`) with `14` total contacts and `3` polar interactions across canonical ROCK2 kinase cleft residues (`ALA119_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLU105_A`, `GLU170_A`, `GLY101_A`, `GLY104_A`, `GLY99_A`, `ILE98_A`). MD simulation has not yet been performed (`md_verdict: null`).
- **Chemical Novelty:** `max_tanimoto = 0.1954` relative to known ROCK2 ligands (`QED = 0.5349`, `MW = 390.24 g/mol`, `XLogP = 3.9`, `0` rotatable bonds).
- **PubMed & ChEMBL Novelty:** PubMed queries returned **0 articles** linking cipargamin/KAE609/NITD609 to `ROCK2`, `Rho-associated`, `aging`, `senescence`, or `longevity`. Across `307` bioactivity records for `CHEMBL1082723`, **0 kinase or ROCK2 (`CHEMBL2973`) assays** exist, confirming a wholly novel repurposing hypothesis.

---

## 2. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL1082723`)
- **Primary Pharmacology:** Potent *Plasmodium falciparum* (`CHEMBL364`) inhibition (`IC50 = 0.9 nM` in `CHEMBL1155453`; `~1–2.4 nM` in literature via PfATP4) and *Toxoplasma gondii* (`CHEMBL612888`, `IC50 = 1000 nM`).
- **Mammalian Off-Targets (`CHEMBL1240532`, `CHEMBL1155453`):**
  - `CYP2C9` (`CHEMBL3397`): `IC50 = 5420 nM` (`5.42 uM`)
  - Adenosine A3 receptor (`CHEMBL256`): `IC50 = 8300 nM` (`8.3 uM`)
  - `hERG` / `KCNH2` (`CHEMBL240`): `IC50 = 30440 nM` (`30.44 uM`; 52% inhibition)
  - Broad GPCR/ion-channel/enzyme panel (adrenergic, dopaminergic, serotonergic, muscarinic, opioid, COX-1/2, PDE3/4D, nuclear receptors): all `IC50 >= 10000–30000 nM` (`10–30 uM`).
- **In Vitro Cytotoxicity:** `THP-1` `CC50 = 14000 nM` (`14 uM`), `HepG2` `CC50 = 25000 nM` (`25 uM`), `Vero C1008` `CC50 = 33000 nM` (`33 uM`), `C6` `CC50 = 50000 nM` (`50 uM`).

---

## 3. Human Pharmacokinetics, Oral %F & Unbound Cmax vs. Affinity
- **Oral Bioavailability (%F) & Clearance:** Formal human absolute oral `%F` via mass-balance crossover is not published (preclinical `%F` is `85%` in rat and `68%` in dog; human IV SAD/MAD PK was recently evaluated in `NCT04321252`, `PMID:39058022`). Oral dosing in humans shows rapid absorption (`Tmax = 2–4 h`; high-fat meal lowers `Cmax` ~27% without altering AUC), negligible renal excretion (`<= 0.01%`), and an elimination half-life `T1/2 = 21–39 h` (mean ~24–35 h; accumulation ratio `1.4–2.4` over 3 daily doses). Aqueous solubility in ChEMBL is `39.0 ug/mL`.
- **Plasma Cmax & Unbound Exposure:**
  - Single oral `30 mg`: mean `Cmax ~356 ng/mL` (`0.91 uM`); `1–300 mg` single-dose range spans `14–2090 ng/mL` (`0.036–5.36 uM`).
  - Multiple oral `30 mg/day` x 3 days: mean `Cmax = 911 ng/mL` (`2.33 uM`, Day 1) to `1340 ng/mL` (`3.43 uM`, Day 3).
  - **Protein Binding Caveat:** Human plasma protein binding is **`>99.7%`** (`fu < 0.003`). Thus, unbound plasma `Cmax` at `30 mg/day` is **`<= 2.7–10.3 nM`** (and `<= 16 nM` at `300 mg`).
- **Exposure-Affinity Comparison:** Docking consensus `-10.971 kcal/mol` corresponds thermodynamically to `~9 nM` predicted `Kd`, which would sit near unbound human `Cmax` (`3–10 nM`). However, if experimental ROCK2 `IC50` is in the `0.1–10 uM` range, unbound systemic concentrations at standard clinical doses would be sub-therapeutic.

---

## 4. Clinical Safety, Commercial Status & Next Steps
- **Clinical Trials:** Phase 2 studies include `NCT01524341`, `NCT01860989`, `NCT04675931` (IV severe malaria), `NCT05750628`, and `NCT07811882` (plus IV FIH `NCT04321252`).
- **Hepatic & Cardiac Safety:** Earlier uncontrolled trials reported transient asymptomatic Grade 2–4 ALT/AST elevations, prompting a dedicated randomized, active-controlled Phase 2 trial (`PMID:34930267`; single doses `10–150 mg` or `10–50 mg/day` x 3 days; efficacy/PK in `PMID:34410358`). `>=2` CTCAE grade ALT/AST increases occurred in `2/135` (`1.5%`) cipargamin patients vs. `2/51` (`3.9%`) artemether-lumefantrine controls, with no Hy's Law signals on eDISH. No `QTcF > 500 ms` events occurred, consistent with `hERG` `IC50 = 30.44 uM`.
- **Availability:** Investigational Phase 2 candidate (non-approved, **non-OTC**); commercially available as a research reagent (`CAS 1193314-23-6` / `1252008-89-1`) from vendors such as MedChemExpress and Fisher Scientific.
- **Recommended Next Steps:** (1) Run Tier 2 MD simulation on the ROCK2 (`O75116`) complex; (2) measure biochemical ROCK2 `IC50`/`Ki` (plus ROCK1 selectivity); (3) retain `INTERMITTENT_PULSE_ONLY` unless chronic repeat-dose hepatotoxicity and free-drug exposure margins are established.