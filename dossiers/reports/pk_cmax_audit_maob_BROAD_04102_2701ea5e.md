<!-- task_key=pk_cmax_audit:maob_BROAD_04102 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: SR-2640 (`maob_BROAD_04102`)

## 1. Candidate & Regulatory Status
- **Compound:** SR-2640 (synonym: **QMPB**, `2-[3'-(2"-quinolylmethoxy)phenylamino]benzoic acid`)
- **Identifiers:** `BROAD_04102` | PubChem CID `128355` | CAS `105350-26-3` | ChEMBL `CHEMBL18132` (HCl salt: `CHEMBL5483041`)
- **Physicochemical Profile:** MW `370.4 g/mol`, `XLogP 5.3` (`alogp 5.26`), `PSA 71.45 Å²`, HBD `2`, HBA `4`, rotatable bonds `6` (amphoteric lipophilic carboxylic acid / quinoline scaffold).
- **Target & Computational Prior:** Monoamine oxidase B (`MAO-B`, `maob`); consensus docking `-12.014 kcal/mol` (`STABLE_BINDER`).
- **Regulatory / Clinical Status:** Discontinued historical Phase 2 LTD4/LTE4 (CysLT1) antagonist (Leo Pharmaceutical Products). **No FDA/EMA label exists.**

---

## 2. Human Oral Dosing & Bioavailability (`%F`)
- **Clinical Dosing Regimens:**
  - **Ulcerative colitis (open-label, n=8, 6 weeks):** `250 mg t.i.d.` (`750 mg/day`) oral (`PMID:1677467`).
  - **Asthma LTD4 challenge (double-blind crossover, n=9):** `250 mg` single oral dose (`PMID:1928658`; dose documented in `CHEMBL18132`).
- **Oral Bioavailability (`%F`):**
  - Exact numeric human `%F` is **not reported** in open-access PubMed abstracts or public databases (`PMID:2161166` full text is paywalled).
  - Preclinical and qualitative human ADME (`PMID:2161166`) show marked **salt-form dependence**: the **potassium salt** achieved ~`90%` oral absorption in rats and ~`50%` in dogs, with *"high oral bioavailability indicated"* in man, whereas the **zwitterion form** had only `7%` oral absorption in dogs.

---

## 3. Human Cmax, Protein Binding (`fu`), Distribution & BBB Penetration
- **Total & Unbound `Cmax`, `fu`, `t1/2`:** Exact quantitative human `Cmax` (total and unbound), plasma protein binding (`fu`), and terminal half-life (`t1/2`) are **not disclosed** in open PubMed abstracts, ChEMBL, or PubChem, and no FDA/EMA clinical pharmacology review exists.
- **ADME & Tissue Distribution Constraints (`PMID:2161166`, `PMID:1677467`):**
  - **Hepatic/Biliary Sequestration:** Rat and guinea-pig whole-body autoradiography (`[3H]QMPB`) showed radioactivity concentrated **predominantly in the liver, bile, and intestinal lumen** after both oral and i.v. dosing, with **no reported CNS/brain accumulation**.
  - **Extensive Glucuronidation & Enterohepatic Recycling:** The major metabolite is the **O-ester β-glucuronide**; renal excretion is very low/negligible across rat, dog, and man, with pronounced biliary excretion and enterohepatic circulation.
  - **Disease-State Exposure:** Ulcerative colitis patients on `250 mg t.i.d.` had lower serum and fecal concentrations of SR-2640 and its β-glucuronide than healthy volunteers (`PMID:1677467`).
- **BBB Penetration:** **Uncharacterized in humans and unlikely to be favorable.** As a lipophilic carboxylic acid (`XLogP 5.3`) undergoing rapid hepatic uptake/acyl-glucuronidation and biliary clearance—structurally and physicochemically analogous to peripheral CysLT1 antagonists—high plasma protein binding (low `fu`) and restricted unbound brain-to-plasma partitioning (`Kp,uu << 1`) are expected, though unmeasured.

---

## 4. Target Potency Comparison (`Cmax,u` vs `IC50`) & ClinicalTrials.gov Check
- **MAO-B Experimental Potency:** **Unverified (no data).** Across `CHEMBL18132` (97 activity records) and PubChem CID `128355` (978 BioAssay rows), there is **zero measured activity against human MAO-B (`P27338`)**.
- **Primary Target (`CysLT1`) Benchmark & Human PK/PD Mismatch:**
  - In vitro, SR-2640 is a potent CysLT1 antagonist (`[3H]LTD4` binding `IC50 = 23 nM`, guinea-pig trachea `pA2 = 8.7`, ileum `IC50 = 3 nM`; `PMID:2854067`, `CHEMBL18132`).
  - Yet in human asthmatics (`PMID:1928658`), a `250 mg` oral dose produced only a **`48%` (`<2-fold`)** rightward shift in LTD4-induced bronchoconstriction (95% CI: `11–137%`), leading the investigators to conclude that *"SR 2640 is a weak LTD4-antagonist in asthmatics."* This weak clinical PD despite `23 nM` intrinsic potency indicates **low unbound systemic/tissue exposure** even at `250 mg`.
  - Off-target micromolar hits in PubChem BioAssay include CYP3A4 (`1.58 µM`, AID `884`), CYP2C19 (`5.01 µM`, AID `899`), CYP2D6 (`7.94 µM`, AID `891`), and rat COX (`IC50 = 2,000 nM`).
- **ClinicalTrials.gov Aging/Age-Related Trials:** **`0` studies (`clinical_trials_count = 0`)** for `"SR-2640"`, `"SR 2640"`, or `"105350-26-3"` (all known human trials date to 1990–1991 pre-registry literature).

---

## 5. Verdict: `PK_LOW_EXPOSURE`
SR-2640 was tolerated at `250 mg t.i.d.` for 6 weeks (`PMID:1677467`), ruling out a documented human `PK_SAFETY_BLOCK`, but it fails PK/PD reachability for CNS **MAO-B** inhibition (`PK_LOW_EXPOSURE`):
1. Quantitative human total/unbound `Cmax` and `fu` are unreported for this abandoned compound, and human `%F` is unquantified (and highly salt-dependent).
2. Whole-body ADME demonstrates predominant liver/bile/gut sequestration, O-ester β-glucuronidation, and negligible renal clearance (`PMID:2161166`), with weak systemic target engagement (`<2-fold` LTD4 shift at `250 mg`, `PMID:1928658`).
3. Without verified sub-nanomolar/nanomolar MAO-B `IC50` or measured brain `Kp,uu`, a carboxylic acid with `XLogP 5.3` and weak peripheral PD cannot be assumed to reach therapeutic unbound CNS concentrations for chronic MAO-B engagement.