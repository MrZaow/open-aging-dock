# Tier 1 Primary Audit: Algestone Acetophenide (`BROAD_00262`) vs. NLRP3 (`nlrp3_BROAD_00262`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/longevity regimens)*

Although algestone acetophenide (dihydroxyprogesterone acetophenide, DHPA; `CHEMBL3989742`, CAS `24356-94-3`, PubChem CID `5284538`) displays strong *in silico* binding to human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`), it is a **potent synthetic steroidal progestin** that is **orally inactive** due to extensive first-pass metabolism, requires **monthly intramuscular (IM) depot injection** (`t1/2 ~24 days`), lacks any experimental NLRP3 `IC50`/`Ki` validation, and carries **endocrine toxicity and historical preclinical carcinogenicity/hyperplasia flags** that preclude systemic geroprotective repurposing.

---

## 2. Computational Hit & Structural Profile
- **Target:** Human NACHT, LRR and PYD domains-containing protein 3 (NLRP3; `CHEMBL1741208`, UniProt `Q96P20`).
- **Ligand Properties:** MW `448.6` Da, `XLogP 4.6`, `2` rotatable bonds, `QED 0.5785` (PubChem CID `5284538`).
- **Docking & MD Stability:** Consensus score `-10.05 kcal/mol` (`conf1`: `-10.247 kcal/mol`; `conf2`: `-9.853 kcal/mol`), `max_tanimoto = 0.1842` (chemically distinct from known NLRP3 scaffolds). Forms `8` contacts (`2` polar) with `ALA227_A, ASP662_A, GLN624_A, GLY226_A, LEU628_A, PHE410_A, PRO352_A, SER626_A, TYR632_A, VAL353_A`. MD classifies the pose as `STABLE_BINDER` (mean RMSD `1.64 Å`, interaction energy `-30.4 kcal/mol`).

---

## 3. PubMed Novelty & ChEMBL Pharmacology
- **PubMed Novelty:** **Novel for NLRP3.** Literature searches return `0` PubMed studies and `0` ClinicalTrials.gov trials linking algestone acetophenide/DHPA to NLRP3, inflammasome inhibition, caspase-1, or IL-1β.
- **ChEMBL Pharmacology (`CHEMBL3989742`):** Only `1` bioactivity entry is curated (`CHEMBL4303122`: SARS-CoV-2 screening hit score `0.1273` on `CHEMBL4303835`), with **no experimental NLRP3 `IC50` or `Ki` values** (`nM`/`uM`) and `max_phase: -1.0`, `oral: False`, `parenteral: False` in ChEMBL (reflecting lack of US FDA approval).
- **Known On-Target Action:** Selective nuclear progesterone receptor (PR) agonist (17α-hydroxyprogesterone acetophenide derivative) clinically deployed exclusively in combination with estradiol enanthate (`90 mg / 6 mg` or `150 mg / 10 mg` IM once monthly; *Perlutal*, *Topasel*, formerly *Deladroxate*) for ovulation suppression (`PMID:8313486`, `PMID:10899484`).

---

## 4. Oral Bioavailability, PK & Dose Realism
- **Oral Bioavailability (`%F`) & First-Pass Metabolism:** **Orally inactive / negligible `%F`.** Algestone acetophenide undergoes extensive gastrointestinal and hepatic first-pass metabolism when taken orally, preventing therapeutic systemic exposure via oral dosing without parenteral or specialized lipid/sublingual reformulation.
- **Clinical Route & PK:** Administered strictly as an **intramuscular oil-based depot** (`75–150 mg` monthly with estradiol enanthate), yielding slow release and a prolonged elimination half-life of **~24 days**.
- **PK vs. Predicted Affinity:** No human oral unbound plasma `Cmax` exists. Even if the `-10.05 kcal/mol` docking score translated to low-`nM` potency (`IC50`/`Ki` unverified), achieving systemic NLRP3 engagement via parenteral depot dosing would unavoidably saturate progesterone receptors for weeks per dose, causing profound endocrine disruption.

---

## 5. Clinical Safety, Toxicology & Access
- **Historical Withdrawal & Animal Toxicology:** U.S. clinical development of *Deladroxate* (DHPA + estradiol enanthate) was abandoned in the late 1960s after chronic animal toxicity studies revealed **mammary gland tumors/nodules in beagle dogs** and **pituitary hyperplasia in rats**, alongside estrogen/progestin accumulation concerns.
- **WHO & Clinical Safety Warnings:** WHO and peer-reviewed evaluations explicitly note that DHPA/estradiol enanthate formulations (*Perlutal*/*Topasel*) *"require in-depth re-evaluation of [their] toxicological hazards"* and possible long-term accumulation (`PMID:8013216`, `PMID:8013220`), while breast and cervical neoplasia risks from monthly injectables remain unresolved (`PMID:8045130`). Clinical use produces frequent menstrual irregularities (`~30–50%` of users) and weight gain (`PMID:10899484`), and combined hormonal regimens carry progestogenic/coagulation considerations (`PMID:31001334`).
- **Lab & OTC Access:** CAS `24356-94-3` is available from laboratory chemical vendors (e.g., Sigma-Aldrich, TargetMol, CymitQuimica) as a hazardous API requiring endocrine PPE. It is **not available OTC** in the US/EU (unapproved by FDA; restricted to prescription/pharmacy-administered IM contraceptive formulations in Latin America and select regions, `PMID:8045130`).