# Tier 1 Primary Audit: Alogabat (`CHEMBL5095259`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** (conditional on experimental ROCK2 validation; **not** `CHRONIC_DAILY_CANDIDATE` for peripheral anti-aging due to potent CNS GABAergic off-target activity at therapeutic exposure, and **not** `REJECTED_CLINICAL_SAFETY` given benign 12-week Phase 2 tolerability in `NCT04299464`).

---

## 2. Structural & Computational Repurposing Profile
- **Candidate:** **Alogabat** (`CHEMBL5095259`; synonyms `RO7017773`, `RG7816`; CAS `2230009-48-8`; PubChem CID `134588268`).
- **Physicochemical Properties:** MW `409.4` Da, XLogP `1.5`, 6 rotatable bonds, QED `0.6612`, SMILES `Cc1ccc(-c2noc(C)c2COc2ccc(C(=O)NC3CCOCC3)nn2)cn1`.
- **Target:** Human Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116`).
- **Docking & Novelty Signal:** Consensus score `-10.115 kcal/mol` (`conf1`: `-10.168 kcal/mol`, `conf2`: `-10.062 kcal/mol`), `18` contacts (`3` polar) engaging `ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `GLU105_A`, `ALA119_A`, `GLU170_A`, `ASP218_A`, and `ASP232_A`. Scaffold similarity to known ROCK2 ligands is low (`max_tanimoto = 0.2143`).
- **Critical Data Gap:** Molecular dynamics validation is absent (`md_verdict = null`, `md_rmsd_mean_A = null`, `md_interaction_kcal = null`), and no biochemical `IC50` or `Ki` against ROCK2 exists.

---

## 3. PubMed Literature Novelty & ChEMBL Pharmacology
- **Literature Novelty:** EuropePMC/PubMed searches across all 17 indexed records for Alogabat / `RO7017773` / `RG7816` (including `PMID:40761395` [2025] and `PMID:41707438` [2026]) yield **0 hits** linking alogabat to ROCK2, Rho-associated kinases, fibrosis, or cellular senescence. Thus, ROCK2 repurposing is **100% novel** in literature, though completely unvalidated experimentally.
- **Known Primary Pharmacology & Off-Target Liability:** Alogabat is an investigational Roche **GABA_A-alpha5 positive allosteric modulator (PAM)** developed for neurodevelopmental disorders (`PMID:40761395`). ChEMBL records quantitative sub-100 nM binding at GABA_A subunit alpha-1 (`CHEMBL1962`: `Ki = 8.7 nM`, `pChEMBL = 8.06`; `Ki = 79.0 nM`, `pChEMBL = 7.10`), while `PMID:40761395` characterizes functional selectivity for `alpha5-beta3-gamma2` GABA_A receptors in vitro and in vivo (`>50%` to `>=80%` brain receptor occupancy in `PMID:40761395`, `PMID:41707438`). Using a brain-penetrant `alpha5-GABA_A` PAM chronically for systemic ROCK2 inhibition introduces unavoidable CNS pharmacodynamic modulation and potential cognitive interference at high occupancy (`>75%` occupancy impaired wildtype rat cognition in `PMID:40761395`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Oral Delivery & First-Pass Metabolism:** Administered orally (`PO QD`) across five completed Roche trials (`NCT03507569`, `NCT03774576`, `NCT03847987`, `NCT04299464`, `NCT05630066`). In `NCT03774576`, co-administration with strong CYP3A inhibitor itraconazole raised single-dose `Cmax` modestly from `458 ng/mL` to `516 ng/mL` (+12.7%), indicating limited CYP3A-mediated first-pass clearance. A `[14C]`/`[13C]` absolute bioavailability/mass-balance study and tablet/food-effect trial (`NCT03847987`) were completed, but exact numeric `%F` and human plasma protein binding (`fu,p`) are undisclosed in public results.
- **Human Total `Cmax` at Clinical Doses:**
  - `NCT03774576` (healthy adults, single dose): `458 ng/mL` (~`1.12 uM` at MW `409.4` Da).
  - `NCT03847987` (healthy adults, capsule/tablet formulations): `1,120–1,570 ng/mL` (~`2.74–3.83 uM`).
  - `NCT05630066` (Phase 2a Angelman syndrome, `20–100 mg PO QD`, 12 weeks): `Tmax = 1.00–1.38 h`; `Cmax` reached `416–480 ng/mL` (~`1.02–1.17 uM`) at `20 mg`, `700–1,000 ng/mL` (~`1.71–2.44 uM`) at `60 mg` (15–17 y), and `1,880 ng/mL` (~`4.59 uM`) at `100 mg` (10–17 y), with steady-state `Ctrough` of `57.1–438 ng/mL` (~`0.14–1.07 uM`).
- **Unbound Exposure vs. Affinity:** Because human `fu,p` is unverified in public datasets, exact unbound `Cmax,u` cannot be computed. Assuming typical moderate-to-high binding (`fu,p ~ 0.05–0.20`), total `Cmax` of `1.0–4.6 uM` yields estimated unbound concentrations (~`50–920 nM`) that already saturate `GABA_A` binding (`Ki = 8.7–79.0 nM`, `CHEMBL1962`). Whether unbound exposure exceeds true ROCK2 `IC50`/`Ki` is unknown without wet-lab assay data.

---

## 5. Clinical Safety & Commercial Availability
- **Clinical Safety:** No FDA/EMA black-box warnings, hERG/QT signals, or DILI flags are reported across the five completed trials. In the 12-week randomized Phase 2a ASD study (`NCT04299464`, `20 mg` and `60 mg PO QD`), serious adverse events (SAEs) were `0/34` (placebo), `0/34` (20 mg), and `0/36` (60 mg), with non-serious AEs balanced across arms (`16/34`, `20/34`, `17/36`). In pediatric/adolescent Angelman syndrome (`NCT05630066`, 12 weeks), 3 SAEs occurred (`Seizure`, `Status epilepticus`, and `Sudden onset of sleep`), reflecting underlying epilepsy in AS alongside potential CNS GABAergic somnolence.
- **Commercial / OTC Status:** Investigational Roche Phase 2 asset (`max_phase = 2.0`), **not** approved and **not** available OTC; available only as a chemical research reagent under CAS `2230009-48-8`.

---

## 6. Recommended Next Steps
1. Run MD stability (`100 ns`) and biochemical TR-FRET/kinase `IC50` assay against recombinant human ROCK2 (`O75116`).
2. Determine human plasma protein binding (`fu,p`) and absolute oral `%F` to establish the ROCK2 vs. `GABA_A-alpha5` selectivity margin.