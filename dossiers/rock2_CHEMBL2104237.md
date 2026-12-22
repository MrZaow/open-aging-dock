# Primary Audit Dossier: BOLMANTALATE (`CHEMBL2104237`) vs. ROCK2 (`CHEMBL2973` / UniProt `O75116`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** *(evaluated against `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`; unsuitable for any longevity or intermittent dosing regimen)*

## 2. Compound Identity, Commercial Status & Novelty
- **Compound:** Bolmantalate (19-nortestosterone 17β-adamantoate; developmental code `LY-38851`)
- **Identifiers:** `CHEMBL2104237` | PubChem CID `11954312` | CAS `1491-81-2` | Formula: $\text{C}_{29}\text{H}_{40}\text{O}_3$ | MW: `436.6` g/mol | XLogP: `5.8` | QED: `0.4801` | Rotatable bonds: `3`
- **Development & Commercial Status:** Synthesized by Eli Lilly in 1965 as a long-acting injectable anabolic-androgenic steroid (AAS) ester of nandrolone, bolmantalate was **abandoned and never commercialized, approved, or marketed OTC** (`first_approval: null`, `oral: false`, `parenteral: false` in ChEMBL `max_phase: 2.0`; `0` trials in ClinicalTrials.gov).
- **Target Novelty (`ROCK2`, `CHEMBL2973`, UniProt `O75116`):**
  - Pre-fetched ChEMBL and PubMed searches show **0 experimental nM bioactivity records (`IC50`/`Ki`)** for bolmantalate against ROCK2 (`chembl_total_nM_records: 0`) and **0 PubMed hits** linking bolmantalate to ROCK2 or aging (`pubmed_novelty: []`, `pubmed_pk_safety: []`).
  - Docking yields `consensus_kcal = -9.877 kcal/mol` (`conf1 = -10.218`, `conf2 = -9.535`), corresponding to an unvalidated theoretical $K_d \approx 57\text{ nM}$ at 298 K, with low similarity to known ROCK2 ligands (`max_tanimoto = 0.1383`, `10` contacts / `2` polar contacts across `ILE98_A`–`ALA119_A`, `GLU170_A`, `ASP218_A`, `LEU221_A`, `ASP232_A`, and `md_verdict: null`).

## 3. ChEMBL Pharmacology & Off-Target Liability
- Although ChEMBL lists `mechanisms: []` and `drug_indications: []` for `CHEMBL2104237`, bolmantalate is pharmacologically established as a **17β-adamantane-1-carboxylate ester prodrug of nandrolone (19-nortestosterone)**, functioning as a potent **Androgen Receptor (AR) agonist** (analogous to approved injectable esters `CHEMBL1200946` [nandrolone decanoate] and `CHEMBL1200412` [nandrolone phenpropionate], and Phase 2 `CHEMBL2104906` [nandrolone cyclotate]).
- **Prodrug Cleavage Incompatibility:** The 17β-ester bond is designed to be cleaved by tissue/blood esterases to release free nandrolone rather than delivering intact bolmantalate to intracellular kinases such as ROCK2 (`O75116`).

## 4. Human Oral Bioavailability, PK & Exposure vs. Predicted Affinity
- **Oral Bioavailability (`%F`) & First-Pass Metabolism:** **Negligible / non-oral** (`oral: false` in ChEMBL). Like other non-17α-alkylated 19-nortestosterone esters, oral administration of nandrolone esters suffers extensive gut-wall and hepatic first-pass metabolism; clinically used nandrolone esters require **intramuscular (IM) oil-depot injection** (IM bioavailability of nandrolone decanoate is ~53–73%, with absorption-rate-limited terminal $t_{1/2}$ of 7–12 days; `PMID: 15713722`, `PMID: 9103484`).
- **Plasma $C_{\max}$ vs. Predicted Affinity:** Because bolmantalate has no human PK studies (`0` clinical trials), systemic exposure of the intact ester is uncharacterized and expected to be negligible due to slow oil-depot release and esterase hydrolysis. Using clinically approved nandrolone decanoate (`CHEMBL1200946`, 50–150 mg IM; `PMID: 15713722`) as the closest human comparator, peak total serum nandrolone $C_{\max}$ reaches only `2.14–5.16 ng/mL` (`~7.8–18.8 nM` total; low-nanomolar to sub-nanomolar unbound fraction), which is well below the unvalidated `~57 nM` docking estimate for intact bolmantalate and does not represent intact ester exposure.

## 5. Clinical Safety & Disqualifying Risks
- **Endocrine Toxicity:** Potent AR agonism suppresses the hypothalamic-pituitary-gonadal (HPG) axis (hypogonadism, testicular atrophy, impaired spermatogenesis) and causes virilization in females, fluid retention, and androgenic adverse effects.
- **Cardiovascular Toxicity:** AAS exposure causes atherogenic dyslipidemia (reduced HDL, elevated LDL), hypertension, left ventricular hypertrophy, and prothrombotic risk—directly contraindicating geroprotective ROCK2 targeting.
- **PK/Drug-Likeness Failure:** Abandoned unapproved compound (`CAS 1491-81-2`), no oral bioavailability, extreme lipophilicity (`XLogP: 5.8`), and prodrug ester hydrolysis eliminate any viable therapeutic window for ROCK2 modulation.