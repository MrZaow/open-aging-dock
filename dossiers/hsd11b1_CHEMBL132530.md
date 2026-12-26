# Primary Audit: Formestane (`CHEMBL132530`) vs. 11β-HSD1 (`CHEMBL4235` / `UniProt:P28845`)

## Executive Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/longevity repurposing).
- **CAS & Market Status:** Verified **CAS `566-48-3`** (PubChem `CID 11273`, MW `302.4 g/mol`, XLogP `2.6`, 0 rotatable bonds; `ATC:L02BG02`). Formestane (4-hydroxyandrostenedione, historically marketed in Europe as *Lentaron® Depot* 250 mg IM) is **not FDA-approved**, has been **withdrawn/discontinued from commercial clinical markets** (superseded by oral third-generation aromatase inhibitors due to injection-site pain and poor oral PK), and is **prohibited by WADA (Section S4, Hormone and Metabolic Modulators)** (`PMID:17207827`). It has no legitimate OTC status, though it has surfaced illicitly in grey-market bodybuilding/pro-hormone supplements.

---

## 1. Computational Hit Profile vs. Literature Novelty
- **In Silico Docking & MD:** Formestane showed strong predicted binding to 11β-HSD1 (`consensus_kcal = -10.411 kcal/mol`; `conf1 = -10.099`, `conf2 = -10.723`), with `14` contacts (`2` polar) engaging catalytic/cofactor-adjacent residues (`SER170_A`, `NDP501_A`, `GLY216_A`, `LEU217_A`, `ALA223_A`, `ILE121_A`, `LEU126_A`, `LEU171_A`, `ALA172_A`, `ALA226_A`), low structural similarity (`max_tanimoto = 0.1724`), and `QED = 0.7363`. MD classified it as `STABLE_BINDER` (`RMSD = 2.412 Å`, `md_interaction_kcal = -21.3 kcal/mol`).
- **Novelty & Target Validation:** ChEMBL contains **0 bioactivity records** for `CHEMBL132530` on human `11β-HSD1` (`CHEMBL4235`, `UniProt:P28845`), and ClinicalTrials.gov lists `0` trials for this pairing. While computationally novel as a putative direct 11β-HSD1 ligand (likely reflecting steroidal substrate-mimicry of cortisone), clinical and preclinical data contradict functional 11β-HSD1 inhibition:
  - In postmenopausal breast cancer patients dosed orally up to `500 mg/day` for 4 weeks (`PMID:1591054`), formestane caused **no consistent changes in serum cortisol**, aldosterone, or 17-hydroxyprogesterone.
  - In late-gestation fetal sheep (`PMID:12553866`), 4-hydroxyandrostenedione infusion (`1.44 mg/h`) blocked estradiol elevation and **accentuated** cortisol-induced hepatic 11β-HSD1 protein expression via loss of estrogenic antagonism.

---

## 2. ChEMBL Pharmacology & Off-Target Dominance
Of `241` total nM activity records in ChEMBL, formestane's primary biological activity is **potent, irreversible suicide inhibition of aromatase (`CYP19A1`, `CHEMBL1978`)**:
- **Aromatase (`CHEMBL1978`):** `Ki = 27.0 nM` (`pChEMBL 7.57`), `50.0 nM` (`7.30`), `54.0 nM` (`7.27`), `542.0 nM` (`6.27`); `IC50 = 42.0 nM` (`7.38`), `92.0 nM` (`7.04`), `370.0 nM` (`6.43`), `410.0 nM` (`6.39`), `800.0 nM` (`6.10`); `Ks = 324.0 nM`.
- **Weak/Promiscuous Off-Targets:** `Survival motor neuron protein` (`CHEMBL1293232`, `Potency = 1258.9 nM`, `pChEMBL 5.90`), `Plasmodium falciparum` (`CHEMBL364`, `IC50 = 12589.25 nM`), and `Aldehyde dehydrogenase 1A1` (`CHEMBL3577`, `Potency = 39810.7 nM`).

Any systemic exposure aimed at 11β-HSD1 engagement will inevitably saturate and irreversibly ablate **CYP19A1 aromatase** (`Ki = 27 nM`).

---

## 3. Human Pharmacokinetics, Oral Bioavailability & Exposure Margin
- **Poor Oral Bioavailability & Rapid Clearance:** Formestane suffers from **poor, variable oral bioavailability** due to extensive gut/hepatic first-pass metabolism (`PMID:2123133`, `PMID:11358673`). Following IV `14C`-formestane (`1 mg`), unchanged drug disappears rapidly with terminal `t1/2 = 18 ± 2 min`, high plasma clearance `CL = 4.2 ± 1.3 L/(h·kg)`, `Vz = 1.8 ± 0.5 L/kg`, and `95%` renal excretion of inactive conjugates (`4-O-glucuronide` and `3-O-sulfated` 5α-reduced exocons; `98.9 ± 0.8%` total recovery at 168 h) (`PMID:11358673`). Oral `t1/2` is ~`3 h` (`Tmax = 1.5 h`) with markedly lower exposure in healthy men than postmenopausal women (`PMID:2123133`, `PMID:2917360`).
- **Clinical Exposure vs. Affinity:** Standard clinical IM depot dosing (`250 mg` q14d) yields `Cmax = 48.0 ± 20.9 nM` at `24–48 h` and a day-14 trough of `2.3 ± 1.8 nM` (`PMID:11358673`). Even before accounting for plasma/SHBG binding (unbound fraction < total), low-nanomolar systemic `Cmax` matches `CYP19A1` inhibition (`Ki = 27 nM`) while leaving no validated margin for unconfirmed `11β-HSD1` inhibition.

---

## 4. Clinical Safety & Endocrine Toxicity (Rejection Basis)
1. **Systemic Estrogen Deprivation Toxicity:** Profound estradiol and estrone suppression (`~60%` estrone reduction IM, `PMID:2917360`; maximal estradiol suppression at `250 mg/day` PO, `PMID:1591054`) drives vasomotor hot flashes, accelerated bone mineral density loss/osteoporosis, and adverse cardiometabolic/lipid effects—unacceptable in a non-oncology aging cohort.
2. **Androgenic & Pro-Hormone Metabolic Liabilities:** Oral formestane exhibits intrinsic androgenic activity, reducing circulating SHBG by `15%` at `250 mg/day` (`PMID:1591054`) and `34%` at `4 × 250 mg/day` (`PMID:2917360`). Crucially, GC-MS excretion studies in healthy men (`100 mg` PO) demonstrated in vivo 17β-reduction to **4-hydroxytestosterone**, an anabolic androgenic steroid (`PMID:17207827`).
3. **Formulation & Regulatory Liabilities:** Requires deep IM depot injections (associated with local pain/erythema) for reliable exposure, is commercially withdrawn, lacks FDA approval, and is banned by WADA (`PMID:17207827`).

**Conclusion:** Although formestane docks cleanly into the `11β-HSD1` pocket in silico, human data show no cortisol modulation (`PMID:1591054`), poor oral first-pass PK (`PMID:11358673`), potent irreversible aromatase ablation (`CHEMBL1978`, `Ki = 27 nM`), and conversion to an anabolic steroid (`PMID:17207827`). Classify as **`REJECTED_CLINICAL_SAFETY`**.