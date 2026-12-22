# Tier 1 Primary Audit: NANDROLONE CYCLOTATE (`CHEMBL2104906`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/geroprotective regimens).
- **Summary:** Despite favorable in silico docking to the catalytic pocket of soluble epoxide hydrolase (`-11.68 kcal/mol`), nandrolone cyclotate is an unmarketed, lipophilic intramuscular depot prodrug ester of the anabolic-androgenic steroid (AAS) nandrolone (`CHEMBL757`). Systemic ester hydrolysis releases active nandrolone, driving severe endocrine, cardiovascular, and metabolic liabilities incompatible with longevity repurposing.

---

## 2. Compound Identity, Regulatory & Commercial Status
- **Molecule:** Nandrolone cyclotate (19-nortestosterone 17β-ciclotate; developmental code `RS-3268R`; USAN stems `-andr-`, `-olone`).
- **Identifiers:** `CHEMBL2104906` | PubChem `CID 164526` | Verified **CAS `22263-51-0`**.
- **Physicochemical Properties:** MW `422.6` g/mol, `XLogP = 5.8`, `RotatableBondCount = 3`, `QED = 0.3943`.
- **Clinical & Commercial Status:** ChEMBL records `max_phase = 2.0` solely for eye diseases (`EFO:0003966`, ATC `S01XA11`), with `first_approval = null`, `oral = false`, `parenteral = false`, `topical = false`, and `0` registered trials on ClinicalTrials.gov. It was **never commercialized or approved** and has **no OTC availability** (synthetic AAS controlled-substance class).

---

## 3. Target Novelty & Structural Assessment (`EPHX2` / `UniProt P34913`)
- **Docking & Pocket Engagement:** Consensus binding energy is `-11.68 kcal/mol` (`conf1 = -12.072`, `conf2 = -11.289 kcal/mol`) with `12` total contacts (`4` polar) and low structural similarity to known sEH inhibitors (`max_tanimoto = 0.1667`). Contact residues map directly to the `UniProt P34913` C-terminal epoxide hydrolase catalytic site: nucleophile `ASP335_A`, oxyanion/proton-donor `TYR383_A`, hydrophobic anchor `TRP336_A`, plus `GLN384_A`, `LEU408_A`, `LEU417_A`, `LEU499_A`, `MET339_A`, `MET419_A`, and `TRP525_A`.
- **Experimental Bioactivity & PubMed Novelty:** `0` ChEMBL bioactivity records exist for `CHEMBL2104906` against `CHEMBL2409` (or any human target), and `0` PubMed studies link nandrolone cyclotate to `EPHX2` inhibition. Rather than inhibiting sEH, preclinical AAS exposure literature reports *upregulation* of renal `EPHX2` expression. Moreover, the strained bicyclo[2.2.2]octene carboxylate moiety that drives hydrophobic pocket fitting is a labile C17β ester designed to cleave in vivo, not a metabolically stable urea/amide sEH pharmacophore.

---

## 4. Pharmacokinetics, Oral Bioavailability (%F), & Exposure-Affinity Gap
- **Oral Bioavailability (%F):** Unmodified nandrolone undergoes extensive hepatic first-pass metabolism with extremely poor, erratic oral bioavailability; `CHEMBL2104906` (`XLogP = 5.8`) is **not an oral drug** (`oral: false`) and requires oily intramuscular (IM) depot injection.
- **Unbound Plasma $C_{\max}$ vs. Predicted Affinity:** In healthy men receiving clinical IM doses of the analogous long-acting ester nandrolone decanoate (`CHEMBL1200946`, 100 mg IM; `PMID:15713722`), peak serum total concentration of hydrolyzed active nandrolone is only ~`4.3 ng/mL` (~`15.7 nM`, range `2.9–6.9 ng/mL` or `10.6–25.1 nM`) with flip-flop depot kinetics over 7–12 days. Free plasma fraction is further lowered by binding to plasma proteins (e.g., `CHEMBL2421` corticosteroid-binding globulin `Ki = 724.44 nM`, SHBG, albumin). Intact nandrolone cyclotate will circulate transiently at sub-nanomolar/trace levels post-esterase cleavage, precluding meaningful `EPHX2` `IC50`/`Ki` engagement without supraphysiological androgen toxicity.

---

## 5. Clinical Safety & Toxicology Liabilities
- **Endocrine & Reproductive Toxicity:** Exogenous nandrolone potently suppresses the hypothalamic-pituitary-testicular (HPT) axis (suppressing LH, FSH, and endogenous testosterone), causing secondary hypogonadism, azoospermia, infertility, gynecomastia, and virilization (`PMID:33187340`).
- **Cardiovascular & Vascular Toxicity:** Chronic nandrolone exposure causes adverse cardiac remodeling (left ventricular hypertrophy, myocardial fibrosis), hypertension, atherogenic dyslipidemia (HDL depletion, LDL elevation), and impaired endothelial nitric oxide bioavailability (`PMID:33187340`, `PMID:29317256`).
- **Hepatic & Metabolic Risks:** While non-17α-alkylated injectable esters carry lower acute cholestatic risk than oral AAS, chronic or high-dose exposure still induces transaminase elevations and hepatic oxidative/fibrotic stress (`PMID:33187340`).

---

## 6. Conclusion
`CHEMBL2104906` is **`REJECTED_CLINICAL_SAFETY`** for `EPHX2` repurposing due to unapproved/non-commercialized status, negligible oral bioavailability, prodrug ester cleavage into nandrolone, lack of experimental sEH `IC50`/`Ki` validation, and severe AAS endocrine/cardiovascular toxicities.