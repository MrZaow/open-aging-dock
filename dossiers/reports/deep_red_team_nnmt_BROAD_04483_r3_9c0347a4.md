<!-- task_key=deep_red_team:nnmt_BROAD_04483:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Tier 6 Deep Red-Team Review: Triflusal (`BROAD_04483`) vs. NNMT (`CHEMBL2346486`)

### Verdict: `DOWNGRADE_RISK`
Triflusal (`CHEMBL1332032`, CID `9458`, CAS `322-79-2`) shows zero experimental validation on NNMT, no FTO patent block, and low acute organ toxicity, **but faces a severe pharmacokinetic/prodrug mismatch**: intact triflusal (the docked ligand at `-9.5 kcal/mol`) is rapidly cleaved in vivo (`t1/2 = 0.35–0.65 h`) to **HTB** (`CHEMBL3244577`, 2-hydroxy-4-trifluoromethylbenzoic acid), while ~99% plasma protein binding restricts unbound parent `Cmax,u` to `~0.56 µM` even at a 900 mg dose. Combined with irreversible platelet COX-1 bleeding liability and Rx-only status, advancement requires testing HTB directly against NNMT and counter-screening COX-1.

---

### 1. Patent / Freedom-to-Operate (FTO) & PubMed Novelty
- **PubMed / Literature Novelty**: Pre-fetched `pubmed_novelty` returned `[]`, and web/EuropePMC searches confirmed **no published studies or patent claims** linking triflusal or HTB to NNMT inhibition or modulation (`CHEMBL2346486` has 593 ChEMBL bioactivity records, none for triflusal or HTB). Known NNMT inhibitor IP covers distinct scaffolds (tricyclics, triazolone-piperidines, tetrahydroisoquinoline-triazoles).
- **FTO & Prior-Art Caveat**: Triflusal is an off-patent antiplatelet salicylate (*Disgren*, *Grendis*, *Aflen*, *Triflux*). However, `NCT00162799` (*Efficacy Pilot Study of Triflusal in the Attenuation of Insulin Resistance in Human Obesity*, Phase 2, COMPLETED) and `NCT02904109` (*Cognitive Functions Under Chronic Stress*, Phase 2, COMPLETED) already explored metabolic/NF-κB and CNS effects of triflusal/HTB. **No `PATENT_BLOCK` exists for NNMT**, though any future metabolic/aging method-of-use claim must explicitly distinguish NNMT modulation from prior salicylate/NF-κB disclosures.

---

### 2. ChEMBL Close-Analog Selectivity & Off-Target Profile
- **Tanimoto `>= 0.70` Neighborhood**: Querying ChEMBL at `>= 70%` Tanimoto similarity against triflusal (`CC(=O)Oc1cc(C(F)(F)F)ccc1C(=O)O`) returned **only triflusal itself** (`CHEMBL1332032`, 100%, Phase 3). Querying its metabolite HTB (`CHEMBL3244577`) at `>= 70%` likewise returned only `CHEMBL3244577` (100%). Relaxing to `>= 55%` surfaced only `CHEMBL2107423` (flufosal, 61.5%, Phase 2), `CHEMBL1359021` (61.1%), and `CHEMBL3244577` (HTB, 55.6%). Thus, **no close-analog SAR series validates NNMT activity**.
- **ChEMBL Bioactivity Flags (`CHEMBL1332032`, 55 records)**:
  - **CYP2C19 (`CHEMBL3622`)**: Weak Tox21/HTS potency/`AC50 = 3,981.1 nM` (~4.0 µM) — monitor for drug-drug interactions.
  - **Other low-µM HTS hits**: USP2 (`CHEMBL1293227`, `5,011.9 nM`), HADH2 (`CHEMBL4159`, `12,589.3 nM`), 15-PGDH (`CHEMBL1293255`, `14,125.4 nM`), KDM4E (`CHEMBL1293226`, `15,848.9 nM`), ALDH1A1 (`CHEMBL3577`, `15,848.9 nM`).
  - **Broad Safety Panel**: `AC50 = 30,000 nM` (>30 µM) across 25+ GPCRs, transporters, nuclear receptors, PDE3A/4A, and `COX-1` (`CHEMBL221`) in cell-free/screening assays, though **clinically triflusal acts as an irreversible platelet COX-1 inhibitor** and HTB inhibits cyclic AMP phosphodiesterase.

---

### 3. Clinical PK, Bioavailability & Unbound `Cmax` Realism
- **Oral Absorption & First-Pass Prodrug Cleavage**: Oral absorption is high (`%F ≈ 83–100%`), but triflusal undergoes **rapid first-pass and systemic esterase deacetylation** to **HTB** (`PMID: 24105106`, `PMID: 25546165`).
  - **Parent Triflusal**: `Tmax = 0.55–0.92 h`, `t1/2 = 0.35–0.65 h` (~21–39 min; undetectable after ~4 h). At `900 mg` fasting (`PMID: 25546165`), mean total `Cmax = 13.96 µg/mL` (`56.3 µM` at MW `248.15`); fed `Cmax = 9.55 µg/mL` (`38.5 µM`). At standard `600 mg/day` maintenance (`PMID: 24105106`), total `Cmax` is proportionally ~`37 µM`.
  - **Active Metabolite HTB**: `Tmax = 2.35–5.0 h`, `t1/2 = 34–65.6 h` (52.5–65.6 h in `PMID: 24105106`). At `900 mg` fasting (`PMID: 25546165`), total `Cmax = 110.2 µg/mL` (`534.6 µM` at MW `206.12`).
- **Protein Binding & Unbound Exposure vs. `-9.5 kcal/mol` Affinity**:
  - Both triflusal and HTB are **~99% bound to plasma proteins** (albumin, `fu ≈ 0.01`).
  - **Estimated unbound `Cmax,u` (900 mg)**: **~`0.56 µM`** for transient parent triflusal (half-life <40 min) and **~`5.3 µM`** for sustained HTB.
  - **Delivery & Modeling Gap**: Poor oral absorption is *not* the bottleneck (phytosome/liposomal formulation won't stop systemic esterases). The critical gap is that docking (`-9.5 kcal/mol`) evaluated **acetylated triflusal**, which vanishes within minutes in vivo. Either **HTB** must retain NNMT inhibition at `<= 1–5 µM`, or a non-hydrolyzable ester/amide derivative is required.

---

### 4. Safety Liabilities, Counter-Screens & Regimen Classification
- **AMES / hERG / DILI / QT**: Preclinical Ames tests for triflusal and HTB are non-mutagenic; clinical ECG assessments (`PMID: 24105106`, `PMID: 25546165`) and ChEMBL data show **no hERG/QT prolongation** or prominent **DILI** signals.
- **Primary-Target Counter-Screen & Bleeding Liability**: Chronic daily use (600–900 mg/day) causes **irreversible platelet COX-1 inhibition** and bleeding risk (epistaxis, conjunctival/GI hemorrhage), plus GI intolerance (mitigated by enteric coating, `PMID: 22098139`). Even though bleeding is lower than with aspirin (`PMID: 33756460`, `PMID: 29866011`), systemic antiplatelet therapy in healthy aging cohorts is a serious liability.
- **Regimen Classification**: **`INTERMITTENT_PULSE_ONLY`** (borderline; **not** a safe `CHRONIC_DAILY_CANDIDATE` for healthy geroprotection due to antiplatelet bleeding risk and HTB's `34–65.6 h` accumulation, though not `REJECTED_CLINICAL_SAFETY`).
- **Lab & OTC Access**: CAS `322-79-2` (`CID: 9458`) is widely available from chemical vendors and as a cheap generic **Rx** drug outside the US (*Disgren*, etc.), **not FDA-approved** and **not OTC**.

### Recommended Next Steps Before Advancement
1. Dock/MD **HTB (`CHEMBL3244577`)** in `CHEMBL2346486` (NNMT) to check whether the acetyl group is essential.
2. Run biochemical NNMT `IC50` assays for both **triflusal** and **HTB** (`0.01–100 µM`) alongside a **COX-1 / platelet aggregation counter-screen**.