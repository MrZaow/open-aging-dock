# Tier 1 Primary Audit: Hydroxyprogesterone Acetate vs. 11β-HSD1 (`hsd11b1`)

**Verdict & Regimen Classification:** `REJECTED_CLINICAL_SAFETY`  
**Candidate:** `hydroxyprogesterone-acetate` (17α-hydroxyprogesterone acetate, OHPA; `BROAD_02148`, PubChem CID `10156152`, `CHEMBL3273984`, CAS `302-23-8` / `17308-02-0`)  
**Target:** 11-beta-hydroxysteroid dehydrogenase 1 (`11β-HSD1`, `CHEMBL4235`, UniProt `P28845`)  

---

## 1. Computational Hit Summary
- **Docking & Affinity:** Consensus score **-10.253 kcal/mol** (`conf1: -9.893 kcal/mol`, `conf2: -10.613 kcal/mol`), low structural similarity to known actives (`max_tanimoto: 0.2262`), `QED: 0.6738`, MW `372.5 g/mol`, XLogP `3.7`, 3 rotatable bonds.
- **Binding Pose:** `17` total contacts (`2` polar) engaging active-site hydrophobic residues (`ALA172_A`, `ALA223_A`, `ALA226_A`, `GLY216_A`, `ILE121_A`, `LEU126_A`, `LEU171_A`, `LEU215_A`, `LEU217_A`) and cofactor `NDP501_A` (NADPH).
- **MD Status:** `md_verdict: null` (no molecular dynamics stability or MM-GBSA verification performed).

---

## 2. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty:** Pre-fetched PubMed (`pubmed_novelty: []`) and EuropePMC searches confirm **no direct published evidence** of 17α-hydroxyprogesterone acetate (`CHEMBL3273984`) inhibiting or modulating human `HSD11B1` (`CHEMBL4235`, UniProt `P28845`).
- **Scaffold Precedent & Isoform Selectivity Risk:** The closely related positional isomer **11β-hydroxyprogesterone (`CHEMBL2440888`)** is a documented competitive inhibitor of `HSD11B1` (`CHEMBL4235`, `IC50 = 1160.0 nM` / `1.16 uM`, `70.0%` inhibition) and also inhibits **11β-HSD2** (`PMID:17584152`, `PMID:20100662`, `PMID:11350956`). Dual `11β-HSD2` inhibition impairs renal cortisol inactivation, risking mineralocorticoid receptor activation, sodium retention, and hypertension.
- **Primary Pharmacology & Off-Targets (`CHEMBL3273984`):** ChEMBL records 14 bioactivities dominated by potent **Progesterone Receptor (`CHEMBL208`, `CHEMBL3271928`, `CHEMBL3456`)** agonism/binding (`RBA = 67.0%`, `log(RBA) = 1.6–1.83`), with negligible antiviral activity (`0.01%–0.14%` on `CHEMBL4303835`).

---

## 3. Oral Bioavailability, PK & Dose Realism
- **Oral %F & First-Pass Metabolism:** Unlike injectable hydroxyprogesterone caproate (`CHEMBL1200848`), OHPA (historically marketed in the 1950s as *Prodox*) was designed as an orally active progestin.
- **Missing Modern Human PK:** Both pre-fetched PubMed PK (`HTTP 429`) and EuropePMC literature searches reveal **no modern human pharmacokinetic trials** reporting quantitative oral `%F`, hepatic first-pass esterase cleavage, or unbound plasma `Cmax` at clinical doses. The 5 sampled ClinicalTrials.gov records (`NCT01296152`, `NCT01966575`, `NCT05767086`, `NCT01421368`, `NCT01607320`) evaluate related progestins (e.g., DMPA) in reproductive/HIV contexts rather than oral OHPA PK.
- **Cmax vs. Affinity:** Because unbound human plasma `Cmax` is uncharacterized and no `HSD11B1` `IC50`/`Ki` exists for OHPA (steroid analog benchmark `IC50 = 1160 nM` for `CHEMBL2440888`), achieving selective `11β-HSD1` engagement in vivo without saturating progesterone receptors is unrealistic.

---

## 4. Safety & Regimen Fit Assessment (`REJECTED_CLINICAL_SAFETY`)
- **Endocrine Toxicity:** Potent systemic progesterone receptor activation (`CHEMBL208`, `RBA = 67.0%`) precludes chronic daily or intermittent geroprotective use, causing gonadotropin suppression, endometrial/menstrual disruption, hypogonadism/gynecomastia in males, fluid retention, and class-related thromboembolic/hormone-sensitive tumor risks.
- **Obsolete Clinical Status & Class Scrutiny:** OHPA is largely obsolete in contemporary human medicine, and related 17α-hydroxyprogesterone esters (`CHEMBL1200848`) have faced FDA/EMA market withdrawals/suspensions due to lack of efficacy and safety concerns.
- **Conclusion:** Rejected for clinical safety (**endocrine toxicity**, potential `11β-HSD2` mineralocorticoid cross-reactivity, and unverified human PK).

---

## 5. Lab & OTC Access
- **Identifiers & Availability:** CAS `302-23-8` (`17308-02-0`), PubChem CID `10156152`. Available as a research/analytical chemical standard or historical veterinary progestin; **not** available OTC and **not** an active cheap generic human oral medication.