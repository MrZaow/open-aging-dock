# Primary Audit Dossier: Ropitoin (`CHEMBL2110713`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (Disqualified for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging regimens)
- **Summary Rationale:** Although Ropitoin shows favorable consensus docking to ROCK2 (`-10.368 kcal/mol`) and high scaffold novelty (`max_tanimoto = 0.1978`), it is an unapproved, abandoned experimental Class I antiarrhythmic whose established primary pharmacology is myocardial voltage-gated sodium channel ($Na_v$) blockade at `0.5–3 µM` (`PMID:3393234`, `PMID:2481194`). It lacks any published human PK (`%F`, $C_{max}$, dose), clinical trial data (`0` ClinicalTrials.gov entries), or experimental ROCK2 bioactivity (`0` ChEMBL records), and poses severe proarrhythmic/cardiac conduction toxicity risks incompatible with geroscience repurposing.

---

## 2. Compound Identity & Commercial Status
- **Name / Synonyms:** Ropitoin; TR 2985; TR-2985; 5-(4-methoxyphenyl)-5-phenyl-3-[3-(4-phenylpiperidin-1-yl)propyl]imidazolidine-2,4-dione
- **Identifiers:** `CHEMBL2110713` | PubChem `CID 41738` | CAS `56079-81-3`
- **SMILES:** `COc1ccc(C2(c3ccccc3)NC(=O)N(CCCN3CCC(c4ccccc4)CC3)C2=O)cc1`
- **Physicochemical Profile:** Formula `C30H33N3O3`; MW `483.61 g/mol`; `XLogP = 4.9` (ChEMBL `ALogP = 4.76`); TPSA `61.88 Å²`; HBD `1`, HBA `4`; Rotatable bonds `8`; Lipinski violations `0`; `QED = 0.4695`.
- **Clinical & Commercial Availability:** ChEMBL37-Clinical annotates `max_phase = 2.0`, but `first_approval = null`, `dosed_ingredient = false`, and `clinical_trials_count = 0`. Ropitoin is **not an approved prescription or OTC drug**; it is commercially available strictly as a **research-use-only (RUO)** reagent (e.g., MedChemExpress `HY-U00274`, TargetMol).

---

## 3. Target Novelty & Structural Binding Assessment
- **Target:** Rho-associated protein kinase 2 (`ROCK2`), `CHEMBL2973`, `UniProt:O75116` (*Homo sapiens*).
- **Aging Target Relevance:** ROCK2/Rho-kinase signaling is implicated in cellular senescence, SASP modulation, fibrotic kidney senescence, and adipose tissue aging (`PMID:41033616`, `PMID:41839244`, `PMID:40960571`, `PMID:38197701`, `PMID:31914704`).
- **Literature Novelty:** PubMed/EuropePMC searches return **0 publications** linking Ropitoin (`TR 2985`, `CAS 56079-81-3`) to ROCK2, Rho-kinase, or aging/longevity (the only recent oncology hit, `PMID:37288708`, is an *in silico* screen against HPV NFX1-123).
- **Docking & Scaffold Novelty:** Consensus docking score `-10.368 kcal/mol` (`conf1 = -10.876 kcal/mol`, `conf2 = -9.86 kcal/mol`; `12` contacts, `3` polar contacts) engaging ATP-site/P-loop and DFG-region residues (`ILE98_A, GLY99_A, ARG100_A, GLY101_A, PHE103_A, LYS121_A, PHE136_A, ASP218_A, LEU221_A, ASP232_A`). `max_tanimoto = 0.1978` confirms high structural novelty relative to known ROCK2 ligands.
- **Validation Gap:** Molecular dynamics validation is absent (`md_verdict = null`), and ChEMBL contains `0` bioactivity records (`chembl_total_nM_records = 0`) or curated mechanism-of-action entries (`0`) for `CHEMBL2110713`, meaning ROCK2 binding/inhibition ($IC_{50}$/$K_i$) is entirely unverified experimentally.

---

## 4. Pharmacology, Off-Targets & Human PK vs. Predicted Affinity
- **Known Pharmacology & Off-Targets:** Preclinical literature establishes Ropitoin as a diphenylhydantoin-derived **Class I-type antiarrhythmic** and **use-dependent myocardial voltage-gated sodium channel ($Na_v$) blocker** (`PMID:7378162`, `PMID:3763601`).
  - In isolated guinea-pig atrial/ventricular muscle (`1–3 µM`) and canine Purkinje fibers (`0.5–1.0 µM`), Ropitoin depressed maximum action potential upstroke velocity ($V_{max}$) frequency-dependently and shifted the resting membrane potential–$V_{max}$ curve by `-9 mV` at `3 µM` (`PMID:3393234`).
  - In guinea-pig papillary muscle (`1 µM`), Ropitoin induced exponential use-dependent $V_{max}$ blockade (`PMID:2481194`).
  - In canine myocardial infarction models, it reduced spontaneous ventricular arrhythmias at 48 h post-MI but failed to significantly raise the ventricular fibrillation threshold or prevent electrically inducible arrhythmias 4–7 days post-MI (`PMID:3707667`).
- **Human Oral Bioavailability (`%F`), Dose & Unbound $C_{max}$:** **No published human PK data exist** (`%F`, hepatic first-pass clearance, $f_u$, clinical dose, $t_{1/2}$, and human unbound $C_{max}$ are undocumented in PubMed/EuropePMC, ChEMBL, and ClinicalTrials.gov). Because unbound human $C_{max}$ cannot be established—and high lipophilicity (`XLogP = 4.9`) plus a basic 4-phenylpiperidine amine strongly favors extensive plasma protein binding and hepatic CYP first-pass metabolism—there is no credible PK basis to achieve selective ROCK2 engagement below the `0.5–3 µM` cardiac $Na_v$-blocking concentration window.

---

## 5. Clinical Safety & Developability Risks
- **Cardiotoxicity / Proarrhythmia:** Direct frequency-dependent myocardial $Na_v$ channel blockade at `0.5–3 µM` (`PMID:3393234`, `PMID:2481194`) carries Class I antiarrhythmic risks of QRS widening, impaired intraventricular conduction, negative inotropy, and proarrhythmia—especially hazardous in older adults with subclinical ischemic or structural heart disease.
- **hERG & Ion-Channel Promiscuity Risk:** Although quantitative hERG $IC_{50}$ data are absent in ChEMBL/PubMed, the combination of a lipophilic diphenylhydantoin core (`XLogP = 4.9`) linked via a propyl spacer to a basic 4-phenylpiperidine matches a classic hERG/cardiac ion-channel liability motif.
- **Other Toxicities & Regulatory Status:** ChEMBL records `black_box_warning = 0` solely because Ropitoin never achieved regulatory approval (`first_approval = null`). Quantitative DILI, carcinogenicity, endocrine, and Phase 2 human safety datasets are unavailable in public repositories, and development was discontinued before approval.

---

## 6. Conclusion
Ropitoin (`CHEMBL2110713`, `CAS 56079-81-3`) is **rejected** (`REJECTED_CLINICAL_SAFETY`) as a ROCK2 aging/longevity repurposing candidate. Its unverified *in silico* ROCK2 affinity is superseded by confirmed sub-micromolar-to-low-micromolar cardiac $Na_v$ blockade (`0.5–3 µM`), unapproved RUO-only status, absence of human `%F`/$C_{max}$ PK data, and unacceptable proarrhythmic risk.