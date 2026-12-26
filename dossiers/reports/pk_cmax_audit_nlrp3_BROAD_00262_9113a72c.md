<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00262 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Algestone Acetophenide (`nlrp3_BROAD_00262`)

## Executive Summary
**Verdict:** `PK_LOW_EXPOSURE` *(with concurrent endocrine and preclinical safety barriers)*

Algestone acetophenide (dihydroxyprogesterone acetophenide, **DHPA**; CAS `24356-94-3`, PubChem CID `5284538`, ChEMBL `CHEMBL3989742`, MW `448.6` g/mol, `XLogP 4.6`) is **orally inactive (`%F` negligible)** due to extensive first-pass metabolism. Clinically, it is used only as a once-monthly intramuscular (IM) oil-depot injectable contraceptive (**75–150 mg/month**), co-formulated with an estrogen (typically **5–10 mg estradiol enantate**). Neither FDA nor EMA labels exist, human total/unbound `Cmax` and `fu` values are not established in indexed PK literature, and no experimental NLRP3 `IC50` or aging clinical trials exist.

---

## 1. Dosing Regimen & Oral Bioavailability (`%F`)
- **Regulatory Status:** Never approved by the FDA (absent from openFDA drug labels; US development as *Deladroxone* / *Deladroxate* was discontinued in the late 1960s by Squibb following canine mammary tumors and rat pituitary hyperplasia, PMID `8013221`). Standalone IM formulations (*Neolutin Depositum*, Italy) and European combined injectables (Spain, Portugal) have been discontinued; currently marketed mainly in Latin America, Hong Kong, and Singapore (*Perlutal*, *Topasel*, *Perlutan*).
- **Oral Route & `%F`:** **Orally inactive (`%F` negligible / therapeutically ineffective)** due to extensive first-pass hepatic metabolism; no oral human formulation exists.
- **Clinical IM Regimen:** Standard monthly deep IM oil-depot dose is **150 mg DHPA + 10 mg estradiol enantate** every `30 ± 3` days (PMID `16472564`, `8910663`, `9743892`), with lower-dose variants (**75 mg DHPA + 5 mg estradiol enantate** or **120 mg DHPA + 10 mg estradiol enantate**, PMID `10899484`, `9115007`). Standalone IM DHPA was historically tested at **100 mg/month** for contraception (unmarketed due to bleeding irregularity) and **900 mg/week** in endometrial cancer.

---

## 2. Human PK Parameters (`Cmax`, `fu`, `t1/2`, BBB Penetration)
| Parameter | Verified Finding | Source / Notes |
| :--- | :--- | :--- |
| **Oral Bioavailability (`%F`)** | **Negligible (orally inactive)** | Extensive first-pass metabolism |
| **Elimination Half-Life (`t1/2`)** | **~24 days** (parent + active metabolites) | Detectable up to 60 days post-IM; biliary/fecal excretion |
| **Total Human `Cmax`** | **Not established** | No quantitative human `Cmax` in FDA/EMA labels or PubMed abstracts |
| **Plasma Protein Binding (`fu`)** | **Not measured** | High lipophilicity (`XLogP 4.6`) implies low `fu`; minimal CBG/SHBG alteration (PMID `2117515`) |
| **Unbound Human `Cmax`** | **Unverified / ~0 nM orally** | Slow oil-depot IM release avoids sharp peaks |
| **BBB Penetration (`Kp,uu`)** | **Not quantified** | Acts centrally on HPG axis (PMID `8013220`), but CNS `Kp,uu` unmeasured |

---

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **NLRP3 Potency vs. Exposure:** Computational docking/MD predicts `consensus_kcal = -10.05` kcal/mol (`STABLE_BINDER`), but **no experimental NLRP3 `IC50` exists** (ChEMBL `CHEMBL3989742` lists only a single SARS-CoV-2 hit score of `0.1273`; PubMed has `0` NLRP3/inflammasome studies for DHPA). Because DHPA is orally inactive and lacks verified human total/unbound `Cmax` and `fu` data, target engagement in humans cannot be confirmed or achieved via oral dosing.
- **On-Target Endocrine & Safety Liabilities:** DHPA is a potent pure progesterone receptor (PR) agonist (2–5× progesterone potency in animal bioassays) that suppresses ovulation and alters gonadotropins/renal sodium handling (PMID `8013220`, `39301885`, `40895441`). Marketed formulations obligate co-administration of estradiol enantate, introducing estrogenic/progestogenic bleeding, neoplasia uncertainty (PMID `8045130`), and historical preclinical tumor/pituitary hyperplasia concerns (PMID `8013221`).
- **ClinicalTrials.gov:** `0` trials registered for algestone acetophenide, dihydroxyprogesterone acetophenide, or *Perlutal* (a query for `"algestone"` returns `NCT01501890`, which actually evaluates `dihydroxyprogesterone caproate` in first-trimester vaginal bleeding). No aging or geroscience trials exist.

---

## 4. Conclusion
Algestone acetophenide fails `pk_cmax_audit` as **`PK_LOW_EXPOSURE`** due to complete oral inactivity (`%F` negligible), slow depot release without verified human total/unbound `Cmax` or `fu`, unmeasured BBB `Kp,uu`, and absence of experimental NLRP3 `IC50` data—compounded by lack of FDA/EMA approval, absence of a marketed standalone product, and potent PR-agonist/estrogenic safety liabilities for chronic aging use.