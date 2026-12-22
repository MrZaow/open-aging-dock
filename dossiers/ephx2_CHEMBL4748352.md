# Primary Audit: LXE-408 (`CHEMBL4748352`) vs. Human sEH / EPHX2 (`CHEMBL2409` / UniProt `P34913`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(conditional on experimental sEH validation and full human PK/safety disclosure; insufficient chronic toxicology to support `CHRONIC_DAILY_CANDIDATE`, and no disqualifying toxicity for `REJECTED_CLINICAL_SAFETY`)*

LXE-408 (Galeflaprit; `CHEMBL4748352`; PubChem CID `118162630`; CAS `1799330-15-6`) is an investigational Phase 2 oral kinetoplastid-selective 20S proteasome inhibitor co-developed by Novartis and DNDi for visceral/cutaneous leishmaniasis and Chagas disease (`PMID:32667203`, `PMID:42875406`). While consensus docking predicts strong binding to human soluble epoxide hydrolase (**EPHX2**, `CHEMBL2409`, UniProt `P34913`), **zero experimental EPHX2 bioactivity data** exist, molecular dynamics (`md_verdict`) has not been run, and peer-reviewed human Phase 1/2 PK exposure ($C_{max}$, $F\%$) remains unpublished.

---

## 2. Computational Docking & Target Novelty
- **Docking & Pocket Interactions:** Consensus docking score of **-11.637 kcal/mol** (`conf1_kcal`: -11.732, `conf2_kcal`: -11.542) with **14 total contacts** and **4 polar contacts** across `ASP335_A` (catalytic pocket), `GLN384_A`, `THR360_A`, `PHE267_A`, `PHE381_A`, `PHE497_A`, `MET339_A`, `MET419_A`, `LEU408_A`, and `LEU499_A`.
- **Structural & Literature Novelty:** `max_tanimoto` to known EPHX2 ligands is **0.1744**, reflecting high scaffold novelty (triazolopyrimidine-carboxamide vs. canonical disubstituted urea sEH inhibitors). PubMed searches (`pubmed_novelty: []`; 7 total PubMed records for LXE408 including `PMID:32667203`, `PMID:35220857`, `PMID:39095914`, `PMID:40980123`, `PMID:42875406`) show **zero prior links** to `EPHX2`, epoxide hydrolase, or aging/longevity pathways.
- **Physicochemical Profile:** MW **443.4 g/mol**, XLogP **3.2**, 4 rotatable bonds, QED **0.4439**; ChEMBL kinetic/thermodynamic solubility entries (`CHEMBL2362975`) report **17,000 nM** (17 µM) and **73,000 nM** (73 µM).

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Pharmacology:** Potent antiparasitic proteasome inhibitor with *Leishmania donovani* (`CHEMBL367`) $\text{EC}_{50} = 40.0\text{ nM}$ (`pchembl_value: 7.40`) and ChEMBL activity records (`CHEMBL612545`) of $\text{IC}_{50} = 40.0\text{ nM}$ (`pchembl_value: 7.40`) and $\text{IC}_{50} = 4,250.0\text{ nM}$ (`pchembl_value: 5.37`) (`PMID:32667203`).
- **EPHX2 Experimental Gap:** No ChEMBL `IC50` or `Ki` records exist for human `CHEMBL2409` (`P34913`), leaving true human sEH potency unverified.
- **Cardiac / Off-Target Screening:** Human hERG channel (`CHEMBL240`, KCNH2) $\text{IC}_{50} > 30,000\text{ nM}$ ($>30\text{ }\mu\text{M}$), indicating low QT-prolongation risk.

---

## 4. Human Oral Bioavailability, PK Exposure & Clinical Status
- **Preclinical Oral PK (`PMID:32667203`):** Oral bioavailability ($F$) in suspension formulations ranges from **27% to 67%** across species (46% mouse, 67% rat, 44% dog, 27% cynomolgus monkey), with IV terminal $t_{1/2}$ of **3–10 hours** and low CNS penetration (mouse brain-to-plasma AUC ratio ~0.03). Dose-normalized oral $C_{max}$ in preclinical species is **0.3–1.0 µM** (300–1,000 nM).
- **Protein Binding & Unbound Exposure Gap:** Reported human plasma protein binding (PPB) is **~92%** ($f_u \approx 0.08$; mouse PPB ~94.4%), which would yield ~24–80 nM unbound $C_{max}$ at preclinical 1 mg/kg-normalized exposures. Human clinical studies include a 300 mg $^{14}\text{C}$-ADME oral dose and Phase 1/2 oral tablet regimens (14-day QD or 14/28-day BID; `NCT07809919`, `NCT05593666`, `NCT05957978`, `NCT06632600`, `NCT06997159`), but **quantitative human clinical $C_{max}$ and $F\%$ are not yet published** (`pubmed_pk_safety: []`). Consequently, $C_{max,\text{unbound}}$ vs. actual human EPHX2 $\text{IC}_{50}/\text{K}_i$ cannot be verified.

---

## 5. Clinical Safety & Commercial Availability
- **Safety Profile:** Completed Phase 1 FIH healthy volunteer testing (`NCT07809919`) and two Phase 2 visceral leishmaniasis studies (`NCT05593666`, `NCT05957978`) with two ongoing Phase 2 trials (`NCT06632600`, `NCT06997159`). Negative in vitro Ames and in vivo rat micronucleus assays, clean hERG ($\text{IC}_{50} > 30\text{ }\mu\text{M}$), and low brain penetration support short-term tolerability. However, **chronic daily safety (>28 days)** and long-term host proteasome margin are unproven, justifying `INTERMITTENT_PULSE_ONLY` rather than `CHRONIC_DAILY_CANDIDATE`.
- **CAS & Availability:** CAS **`1799330-15-6`** verified (`CID 118162630`). **Not OTC or FDA/EMA-approved**; investigational Novartis/DNDi clinical drug available commercially only as a research reagent.

## 6. Recommended Next Steps
1. Run molecular dynamics (`md_verdict`) on the `ASP335_A`-engaging pose in `P34913`.
2. Perform a recombinant human EPHX2 enzymatic `IC50`/`Ki` assay to test whether activity falls within realistic unbound human exposure.
3. Monitor `NCT07809919` / `NCT05593666` readouts for human $C_{max,\text{unbound}}$ and chronic safety data.