# Primary Audit: Benzetimide (`CHEMBL10272`) vs. 15-PGDH (`CHEMBL1293255`)

## Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (evaluated against `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`; unsuitable for either chronic or pulsed systemic administration in aging populations).

Despite strong *in silico* docking (`-10.965 kcal/mol`), stable MD binding (`RMSD = 1.112 Å`, `-31.16 kcal/mol`), and structural novelty (`max_tanimoto = 0.1944`), benzetimide is an **ultra-potent, BBB-penetrant muscarinic acetylcholine receptor (mAChR) antagonist** (`IC50 < 1.0 nM` at M1/M2/M3) that is **unapproved for human systemic therapy** (commercialized mainly as the veterinary livestock antispasmodic *Spasmental* / *Spasmentral*) and lacks documented human oral pharmacokinetics. Any systemic exposure achieving target engagement on 15-PGDH would cause severe central and peripheral anticholinergic toxicity, particularly hazardous in aged patients.

---

## 1. Target Rationale & PubMed Novelty
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`; `CHEMBL1293255`; UniProt `P15428`). Pharmacological inhibition of 15-PGDH restores tissue $\text{PGE}_2$ signaling and rejuvenates aged skeletal muscle mass and strength (`PMID:33303615`).
- **Computational Fit:** Consensus Vina/docking score `-10.965 kcal/mol` (`conf1: -10.747`, `conf2: -11.182 kcal/mol`), 17 contacts (2 polar) spanning `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`, MD verdict `STABLE_BINDER` (`RMSD mean = 1.112 Å`, interaction energy `-31.16 kcal/mol`), `QED = 0.8495`.
- **PubMed Novelty:** **Novel (`0` PubMed hits)** — NCBI PubMed queries combining `(15-PGDH OR HPGD OR "15-hydroxyprostaglandin dehydrogenase") AND (benzetimide OR dexetimide)` returned 0 publications (out of 187 total `benzetimide` records).

---

## 2. ChEMBL Pharmacology & Off-Target Liability
Benzetimide (`CHEMBL10272`) is the racemic mixture of active (+)-dexetimide (`CHEMBL1908364`) and (-)-levetimide. Its primary pharmacology is **non-selective competitive antagonism of muscarinic acetylcholine receptors**, creating an insurmountable off-target barrier:

| Target | ChEMBL ID | Assay / Metric | Value | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Muscarinic acetylcholine receptor (pan) | `CHEMBL1907609` | `IC50` | **`15.0 nM`** (`pChEMBL = 7.82`) | Primary high-affinity target |
| Muscarinic receptor M1 | `CHEMBL216` | `IC50` | **`< 1.0 nM`** | Sub-nanomolar CNS/cognitive liability (`>10000 nM` also logged for inactive isomer/screen) |
| Muscarinic receptor M2 | `CHEMBL211` | `IC50` | **`< 1.0 nM`** | Cardiac vagal blockade / tachycardia risk |
| Muscarinic receptor M3 | `CHEMBL245` | `IC50` | **`< 1.0 nM`** | Exocrine, GI ileus, urinary retention, mydriasis |
| mAChR (via (+)-dexetimide `CHEMBL1908364`) | `CHEMBL2097162` | `IC50` | **`3.3 nM`** (`pChEMBL = 8.48`) | Active enantiomer drives potency |
| Histone-lysine N-methyltransferase EHMT2 | `CHEMBL6032` | `Potency` | `891.3 nM` | Secondary epigenetic off-target |
| *Plasmodium falciparum* | `CHEMBL364` | `Potency` | `2685.5 nM` | Weak antiparasitic screen hit |
| C-X-C chemokine receptor type 3 (CXCR3) | `CHEMBL4441` | `IC50` | `> 10000 nM` | Benzetimide scaffold explored for CXCR3 SAR (`PMID:18922694`) |
| SARS-CoV-2 | `CHEMBL4303835` | `IC50` | `> 19952.62 nM` | Inactive |

---

## 3. Clinical Status, PK (`%F`, `Cmax`), & Commercial Availability
- **CAS & Chemical Identity:** PubChem CID `21847`; CAS free base `14051-33-3` / `119391-55-8`; hydrochloride salt CAS `5633-14-7`; `MW = 362.47 g/mol`, `ALogP = 3.27` (`XLogP = 3.1`), `PSA = 49.41 Å²`, `HBD = 1`, `HBA = 3`, `4` rotatable bonds (`0` Ro5 violations).
- **Commercial / Regulatory Status:** **Not OTC and not FDA/EMA-approved for human therapeutic use.** ChEMBL `CHEMBL10272` reports `max_phase = 2.0`, `withdrawn_flag = false`, `oral = false`, `availability_type = null`, and `0` curated human mechanisms or indications. Historically developed by Janssen (`R 4929`), benzetimide HCl is commercially marketed as a **veterinary injectable antispasmodic/antidiarrheal** (*Spasmental* / *Spasmentral*) for livestock, and as a chemical research probe. Its (+)-enantiomer dexetimide (*Tremblex*) saw historical European use for neuroleptic-induced parkinsonism but has been largely discontinued/superseded in human medicine; radiolabeled analogs (`[18F]fluorobenzyl-dexetimide`, `PMID:34399286`, `PMID:32533449`; `[123I]iododexetimide`, `PMID:25593117`) are used strictly as PET/SPECT imaging tracers.
- **ClinicalTrials.gov Audit:** Although 5 records appear in ClinicalTrials.gov keyword queries (`NCT01364649`, `NCT00074815`, `NCT00109044`, `NCT00532519`, `NCT00628914`), all 5 evaluate SSRIs/antidepressants (vortioxetine, OCD pediatrics, escitalopram, citalopram, insomnia) rather than benzetimide itself.
- **Human Oral Bioavailability (`%F`) & `Cmax` vs. Affinity:** Quantitative human oral `%F`, plasma protein binding, `t1/2`, and `Cmax` values for racemic benzetimide are **absent from PubMed and standard clinical compendia**. Given its low MW (`362.5`), lipophilicity (`ALogP = 3.27`), and low PSA (`49.41 Å²`), passive oral absorption and BBB penetration are expected to be substantial alongside hepatic CYP first-pass metabolism. Even low-milligram or sub-milligram systemic dosing would yield low-nanomolar unbound plasma/brain concentrations that **completely saturate M1–M3 muscarinic receptors (`IC50 < 1–15 nM`)** well before achieving safe selective 15-PGDH inhibition.

---

## 4. Clinical Safety & Geroscience Risk Assessment
- **Acute & Chronic Anticholinergic Toxidrome:** Competitive central and peripheral mAChR blockade causes delirium, confusion, hallucinations, ataxia, seizures, sinus tachycardia, xerostomia, anhidrosis/hyperthermia, cycloplegia/mydriasis (acute angle-closure glaucoma risk), urinary retention, and paralytic ileus.
- **Aged-Cohort Contraindication:** 15-PGDH inhibition targets older adults (e.g., sarcopenia/frailty, `PMID:33303615`). Strong centrally penetrant anticholinergics are strictly avoided in geriatric medicine (Beers Criteria) due to acute delirium and accelerated cognitive decline/dementia risk.
- **Missing Drug-Safety Package:** No modern human GLP tox, hERG, or DILI clinical safety dossier exists to support repurposing benzetimide beyond veterinary/tracer use. **Conclusion:** `REJECTED_CLINICAL_SAFETY`.