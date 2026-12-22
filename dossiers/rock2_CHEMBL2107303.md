# Tier 1 Primary Audit: Oxogestone Phenpropionate (`CHEMBL2107303`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging repurposing).
- **Compound:** Oxogestone phenpropionate (xinogestone; 20β-hydroxy-19-norprogesterone 20β-(3-phenylpropionate)), **CAS `16915-80-3`**, PubChem **CID `20055360`**, **ChEMBL `CHEMBL2107303`** (Max Phase 2; discontinued).
- **Target:** Rho-associated protein kinase 2 (**ROCK2**, **`CHEMBL2973`**, **UniProt `O75116`**).

Although oxogestone phenpropionate achieved a strong consensus docking score (`-10.509 kcal/mol`; `conf1 = -10.946 kcal/mol`, `conf2 = -10.073 kcal/mol`; `13` contacts, `1` polar contact; `max_tanimoto = 0.1954`) in the ROCK2 ATP-binding pocket (`ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LEU123_A`, `GLU170_A`, `ASP218_A`, `ASP232_A`), it fails clinical-translational gating on **endocrine toxicity**, **non-oral depot ester prodrug PK**, and **discontinued unapproved status**.

---

## 2. Novelty & Target Biology (`ROCK2` / `O75116`)
- **Target Aging Rationale:** ROCK2 (`UniProt O75116`) drives actin cytoskeletal signaling, tissue fibrosis, and cellular senescence (`PMID:41839244`, `PMID:42312904`), and selective ROCK2 inhibition (e.g., belumosudil) is clinically validated for anti-fibrotic/immunomodulatory therapy.
- **PubMed & ChEMBL Novelty:** `0` PubMed co-mentions link oxogestone (or `16915-80-3`) to ROCK2, aging, or longevity (`pubmed_novelty = []`). ChEMBL records **`0` bioactivity measurements** (`chembl_total_nM_records = 0`, no reported `IC50` or `Ki` at nM/uM scale) and `0` annotated mechanisms/indications for `CHEMBL2107303`.

---

## 3. Pharmacokinetics, Oral Bioavailability (%F) & Exposure vs. Predicted Affinity
- **Physicochemical Profile:** MW `434.62 g/mol` (`C29H38O3`), XLogP `6.2` (ChEMBL ALogP `6.31`, 1 Ro5 violation), PSA `43.37 Å²`, HBD `0`, HBA `3`, `QED = 0.5102`, rotatable bonds `6` (PubChem) / `5` (ChEMBL).
- **Route & Oral %F:** ChEMBL flags `oral: false`. Historically, oxogestone phenpropionate was formulated exclusively as a lipophilic **monthly intramuscular (IM) depot injectable contraceptive** (`50–75 mg` IM; `PMID:4679651`, `PMID:7373592`). **No human oral bioavailability (`%F`) or oral `Cmax` data exist.**
- **Prodrug Ester Liability & Unbound Plasma `Cmax`:** As a 20β-phenylpropionate steroid ester, oral administration would suffer extensive presystemic GI/hepatic first-pass metabolism and rapid esterase cleavage to free oxogestone. Consequently, unbound plasma `Cmax` of the intact docked ester (`CHEMBL2107303`) at any realistic oral dose would be negligible compared to a putative sub-micromolar/nM kinase affinity, and cleavage of the phenpropionate moiety eliminates a major steric/hydrophobic component of the docked pose.

---

## 4. Clinical Safety, Endocrine Toxicity & Commercial Availability
- **Endocrine & Reproductive Toxicity:** Oxogestone phenpropionate is a synthetic **19-norprogesterone progestin (progesterone receptor agonist)** (`PMID:4679651`, `PMID:7373592`). Systemic exposure induces potent hypothalamic-pituitary-gonadal (HPG) axis suppression, menstrual cycle disruption/metrorrhagia (`PMID:4679651`, `PMID:7373592`), body weight/fluid changes (`PMID:7373592`), mood alterations, and class-wide progestin risks (thromboembolic events, cholestatic/hepatic enzyme effects, and hormone-sensitive tissue proliferation concerns). Chronic or pulsed use in an aging/longevity population for off-target ROCK2 inhibition is clinically unacceptable.
- **Commercial / Regulatory Status:** CAS `16915-80-3` was evaluated in Phase 2 trials in the 1970s (`PMID:4679651`) and **discontinued** due to suboptimal contraceptive efficacy; it has **0 active/historical ClinicalTrials.gov entries** (`clinical_trials_count = 0`), is **never marketed**, and has **no approved clinical or OTC availability**. Although ChEMBL shows `black_box_warning: 0` and `withdrawn_flag: false` (reflecting lack of marketing approval rather than post-market safety), the combination of steroidal endocrine toxicity, discontinued status, and lack of oral PK mandates rejection.