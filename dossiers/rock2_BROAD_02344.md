# Tier 1 Primary Audit: JNJ-42165279 (`BROAD_02344`) on ROCK2 (`CHEMBL2973` / `O75116`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification:** `INTERMITTENT_PULSE_ONLY` *(conditional on biochemical target validation; not `CHRONIC_DAILY_CANDIDATE` due to constitutive FAAH saturation and elderly working-memory signal, and not `REJECTED_CLINICAL_SAFETY` given acceptable Phase 1/2 tolerability)*

---

## 1. Compound & Target Identification
- **Candidate:** JNJ-42165279 (`CHEMBL4297294`, PubChem `CID:54576693`, CAS `1346528-50-4`), MW `410.8 g/mol`, `XLogP = 2.6`, `3` rotatable bonds, `QED = 0.8396`, max clinical phase **Phase 2**.
- **SMILES:** `O=C(Nc1cnccc1Cl)N1CCN(Cc2ccc3c(c2)OC(F)(F)O3)CC1` (aryl piperazinyl urea).
- **Commercial / OTC Availability:** Investigational drug (Janssen); **not OTC / not FDA- or EMA-approved**. Commercially available only as a laboratory research reagent (CAS `1346528-50-4`; e.g., MedChemExpress `HY-19636`, Selleckchem `S0497`, Cayman Chemical `19987`, Sigma-Aldrich).
- **Proposed Aging Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **In Silico Docking:** Consensus `-10.053 kcal/mol` (Conf1 `-9.964`, Conf2 `-10.143 kcal/mol`), `14` contacts (`1` polar) across `ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `ALA119_A`, `LEU123_A`, `GLU170_A`, `ALA231_A`, `ASP232_A`; `max_tanimoto = 0.2088`; `md_verdict = null`.

---

## 2. PubMed Novelty & ChEMBL Pharmacology
- **PubMed Novelty:** **Zero** publications link `JNJ-42165279` to `ROCK2` (`O75116`), Rho-kinase signaling, cellular senescence, or aging. Any ROCK2 modulation is a completely untested hypothesis.
- **Primary Mechanism (`CHEMBL4297294`):** Covalent, slowly reversible inhibitor of **fatty acid amide hydrolase 1 (`FAAH`, `CHEMBL2243`)** (`PMID:26713105`, `PMID:29575526`, `PMID:33070154`), with human `FAAH` `IC50 = 70–75 nM` (ChEMBL `CHEMBL5725361` lists `75.0 nM` and `320.0 nM`; rat `FAAH` `IC50 = 313 nM`).
- **Off-Target & Screening Profile (ChEMBL, 24 records):** Reported as highly selective (`PMID:26713105`). Measured non-FAAH activities are weak/micromolar: `CYP2D6` (`CHEMBL289`) `IC50 = 11,000–24,000 nM` (`11–24 uM`), `HepG2` cytotoxicity (`CHEMBL395`) relative `IC50 = 11,900 nM` (`11.9 uM`), `SARS-CoV-2` (`CHEMBL4303835`) `IC50 = 19.95–20.0 uM`, and `HDAC6` (`CHEMBL1865`) inactive (`-9.92%` to `3.84%` inhibition). **No experimental ROCK2 (`CHEMBL2973`) bioassay data exist.** Structurally, the aryl piperazinyl urea is engineered to carbamoylate the FAAH catalytic serine rather than act as a canonical kinase hinge binder.

---

## 3. Human Oral Bioavailability, PK & Unbound Exposure vs. Predicted Affinity
- **Oral Bioavailability (`%F`):** Absolute human `%F` is not explicitly reported in open-access Phase 1/2 papers; rat oral bioavailability is `~32%`, with rapid oral absorption in humans (`PMID:29575526` / `PMC6039207`).
- **Human Clinical Dosing & PK (`PMID:29575526`, `PMID:33070154`, `PMID:39414987`, `PMID:40382500`, `PMID:41616640`):**
  - Evaluated at `10–100 mg` QD (`NCT01650597`, `NCT01964651`, `NCT01826786`), `25 mg` QD (Social Anxiety Disorder; MDD), and `25 mg` BID (Autism `NCT03664232`; PTSD).
  - Terminal plasma `t1/2 = 8.14–14.1 h`; Day 10 accumulation ratios across `10–100 mg` QD are `~98–156%` (`Cmax`) and `~144–337%` (`AUC`).
- **Unbound Plasma `Cmax` vs. Docking Affinity:** Human plasma unbound fraction `fu = 6.4–7.5%` (`92.5–93.6%` protein bound; `PMC6039207`). Day 7 mean CSF concentrations were `2.67 ng/mL` (Cohort E), `8.95 ng/mL` (Cohort A), and `31.8 ng/mL` (Cohort D, men), corresponding to `>3%` of Day 10 plasma `Cmax`. Using that reported `~3%` CSF/plasma `Cmax` ratio (`MW = 410.8 g/mol`), implied total plasma `Cmax` spans `~89–1,060 ng/mL` (`~0.22–2.58 uM`), yielding estimated unbound `Cmax,u ~ 14–194 nM` (`6.5–77.4 nM` directly measured in CSF)—which straddles the docking-implied affinity (`-10.053 kcal/mol` ≈ `43 nM` at `298 K`). However, exact per-cohort plasma `Cmax` values lie in Supplemental Table S2 of `PMID:29575526` and require direct verification, and **real ROCK2 `IC50`/`Ki` is unknown**.
- **On-Target Confounding:** `[11C]MK3168` PET shows `96–98%` brain FAAH saturation at single oral doses `>=10 mg` (`>80%` at 24 h trough) and `41–77`-fold CSF anandamide elevation (`PMID:29575526`). Any regimen achieving putative ROCK2 exposure will fully ablate systemic and CNS FAAH.

---

## 4. Clinical Safety & Regimen Fit Assessment
- **Human Safety (`NCT01650597`, `NCT01964651`, `NCT02065739`, `NCT03664232`):** Generally well tolerated in healthy volunteers (including elderly, `PMID:29575526`) and Phase 2 psychiatric cohorts up to 12 weeks at `25 mg` BID (`PMID:39414987`, `PMID:40382500`). **No deaths, no serious/severe TEAEs, and no clinically significant vital sign or ECG/QTc abnormalities** (`PMID:29575526`, `PMID:39414987`). Most common TEAEs: mild-to-moderate headache, back pain, fatigue.
- **Hepatic / Cytotoxicity:** Mild transient transaminase elevations (`1–2x ULN`) occurred in 1–2 subjects each in `10 mg`, `100 mg`, and pooled placebo groups in MAD (`PMID:29575526`), resolving post-dosing; `0%` ALT elevation vs `6.7%` placebo in Phase 2 ASD (`PMID:39414987`). `HepG2` `IC50 = 11.9 uM` (`CHEMBL395`).
- **Aging-Relevant CNS & Preclinical Flags:** Elderly volunteers on `100 mg` QD showed a statistically significant negative effect on **quality of working memory (QWM)** (`P <= 0.05`; treatment-by-visit `P <= 0.01`, `PMID:29575526`). Rat embryo-fetal development studies showed exacerbation of fetal lens hypertrophy and postnatal nuclear cataracts at suprapharmacological doses (`PMID:34128434`). Trials were briefly paused in 2016 after the `BIA 10-2474` fatality (`PMID:31901141`), then cleared to resume due to distinct scaffold selectivity. No black-box warning or hERG liability is reported, though dedicated hERG `IC50` and carcinogenicity datasets are unindexed.
- **Regimen Classification (`INTERMITTENT_PULSE_ONLY`):** Not suitable as a `CHRONIC_DAILY_CANDIDATE` for longevity/ROCK2 repurposing because daily dosing causes sustained `>80–98%` covalent FAAH blockade, `144–337%` AUC accumulation, and working-memory impairment in elderly subjects at `100 mg`. If biochemical `ROCK2` inhibition (`IC50 < 200 nM`) is demonstrated, only **intermittent pulse dosing** (`INTERMITTENT_PULSE_ONLY`) would be rational, pending MD simulation and kinase selectivity profiling.

---

## 5. Required Verification Next Steps
1. Run biochemical `ROCK2` (`O75116`) `IC50`/`Ki` assay + kinome selectivity panel + MD simulation (`md_verdict` currently `null`).
2. Confirm exact per-dose human plasma `Cmax` and `%F` from Supplemental Table S2 (`PMID:29575526`) and `NCT01650597`.