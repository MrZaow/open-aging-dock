# Tier 1 Primary Audit: PF-04457845 (`15pgdh_BROAD_03341`)

- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`)
- **Candidate:** PF-04457845 (Redafamdastat, `BROAD_03341`, `CHEMBL1651534`, PubChem `CID 24771824`, CAS `1020315-31-4`)
- **SMILES:** `O=C(Nc1cccnn1)N1CCC(=Cc2cccc(Oc3ccc(C(F)(F)F)cn3)c2)CC1` (MW `455.4 g/mol`, XLogP `3.3`, QED `0.5703`)
- **Verdict:** `PROMISING_NOVEL` (advance to Tier 2 recombinant 15-PGDH enzymatic validation with FAAH1 counter-screen)
- **Regimen & Safety Classification:** **`CHRONIC_DAILY_CANDIDATE`** (clean Phase 1/2 safety up to 12 weeks at 4 mg/day; concurrent irreversible FAAH1 blockade must be accounted for)

---

## 1. Computational Binding & Target Novelty
- **PubMed Novelty:** **100% novel for 15-PGDH.** PubMed novelty queries returned `0` publications linking PF-04457845 to 15-PGDH or `HPGD` (`max_tanimoto = 0.236` against known 15-PGDH inhibitors).
- **Docking & MD Stability:** Strong consensus docking score of **`-10.536 kcal/mol`** (`conf1_kcal = -10.226`, `conf2_kcal = -10.845`; ~19 nM implied $K_d$ at 298 K) with `13` protein-ligand contacts (`5` polar) across `ALA140_A, ASN95_A, GLN147_A, GLN148_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`, adjacent to the SDR catalytic region. MD simulation confirmed **`STABLE_BINDER`** (`md_rmsd_mean_A = 2.254 Å`, `md_interaction_kcal = -36.93 kcal/mol`).

## 2. ChEMBL Pharmacology & Off-Target Profile
- **Primary Mechanism (`CHEMBL1651534`):** PF-04457845 is a potent, irreversible covalent inhibitor of **fatty acid amide hydrolase-1 (FAAH1)** (`CHEMBL2243` human $k_{\text{inact}}/K_i = 40,300\text{ M}^{-1}\text{s}^{-1}$, $\text{IC}_{50} \approx 7.2\text{ nM}$; `CHEMBL3229` rat $32,400\text{ M}^{-1}\text{s}^{-1}$, $\text{IC}_{50} \approx 7.4\text{ nM}$) via carbamylation of catalytic $\text{Ser}^{241}$ by its pyridazin-3-yl urea warhead.
- **Selectivity:** Activity-based protein profiling (ABPP) across the serine hydrolase superfamily demonstrated high FAAH1 selectivity without significant $\text{CB}_1/\text{CB}_2$, vanilloid, or major CYP450 off-target activity. Unlike BIA 10-2474 (`PMID:31901141`), PF-04457845 has no neurotoxic promiscuous lipase/hydrolase signature and no significant hERG liability.
- **Key Experimental Question:** Whether the pyridazin-3-yl urea engages 15-PGDH purely non-covalently or reacts covalently with catalytic residues (`Ser138`/`Tyr151`) has not been tested experimentally.

## 3. Oral Bioavailability, Clinical PK & Dose Realism
- **Absorption & Delivery:** Rapid oral absorption in humans ($t_{\max} = 0.5\text{–}1.2\text{ h}$, food-independent, `PMID:22044402`), high MDCK permeability (`20.2 × 10^-6 cm/s`, efflux ratio `1.33`, `CHEMBL614068`), and preclinical oral bioavailability of `88%` (rat) and `58%` (dog). Renal excretion of unchanged drug is `<0.1%`. **No specialized delivery system (liposomal/phytosome/sublingual) is required.**
- **Plasma Exposure vs. Predicted Affinity:**
  - In Phase 1 SRD/MRD trials (`NCT00836082`, `PMID:22044402`), PF-04457845 was dosed at `0.1–40 mg` single and `0.5–8 mg` once daily for 14 days (steady state by Day 7, 2–3× accumulation). Phase 2 trials (`NCT00981357`, `NCT01618656`) used **`4 mg` once daily**.
  - Human total $C_{\max}$ spans ~`3.5 ng/mL` (~`7.7 nM`) at lower mg doses to ~`90–100+ ng/mL` (~`198–220+ nM`) at higher doses (`10–40 mg`). Given `90.0%` plasma protein binding ($f_u \approx 0.10$, `CHEMBL613373`), **unbound $C_{\max,u}$** is ~`0.8–22 nM` across `1–40 mg` (likely ~`1–3 nM` unbound at `4 mg/day`).
  - **PK Realism Caveat:** Predicted non-covalent affinity (~`19 nM`) is within reach of higher clinical exposures (`10–40 mg`) and borderline at `4 mg/day` unless covalent engagement or tighter binding occurs. Furthermore, `>97%` leukocyte FAAH1 inhibition (`PMID:22044402`) and central brain FAAH blockade (`[11C]CURB` PET, `PMID:26082009`) already saturate at $\ge 0.3\text{–}0.5\text{ mg/day}$, so any 15-PGDH-targeted regimen will concomitantly elevate anandamide and related fatty acid amides.

## 4. Clinical Safety & Regimen Fit (`CHRONIC_DAILY_CANDIDATE`)
- **Human Trial Record (5 completed trials):**
  - `NCT00981357` (Phase 2, knee osteoarthritis pain, `PMID:22727500`): `4 mg/day` was safe and well tolerated (failed analgesia vs. placebo).
  - `NCT01618656` (Phase 2, cannabis withdrawal/dependence, `PMID:30528676`): `4 mg/day` was safe, well tolerated, and met efficacy endpoints.
  - `NCT00836082` (Phase 1 MRD, `PMID:22044402`), `NCT01092845` (Phase 1 sleep), `NCT01665573` (Early Phase 1 fear response).
- **Safety Verdict:** No hERG, DILI, cytotoxic, or black-box flags observed in humans up to `40 mg` single / `8 mg/day × 14d` / `4 mg/day × 12w`. Classified as **`CHRONIC_DAILY_CANDIDATE`** for further repurposing investigation.

## 5. Commercial & Lab Access
- **CAS:** `1020315-31-4` (verified).
- **Availability:** Investigational Phase 2 asset (not OTC / not an approved generic), but **readily available for lab validation** from major vendors including Selleck Chemicals (`S2421`), MedChemExpress (`HY-14376`), Cayman Chemical (`19306`), Sigma-Aldrich, and Tocris.
- **Recommended Next Step:** Measure recombinant human 15-PGDH (`P15428`) $\text{IC}_{50}$ (with time-dependent pre-incubation to check for covalent carbamylation) and confirm PGE2 rescue in aged myoblasts/tissues alongside a FAAH1-null or orthogonal 15-PGDH control.