# Tier 1 Primary Audit: Dolutegravir (`BROAD_01500`) vs. ROCK2 (`CHEMBL2973`)

## 1. Summary & Audit Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen & Safety Classification:** `CHRONIC_DAILY_CANDIDATE` *(contingent on experimental ROCK2 potency validation; prescription-only Rx drug, not OTC)*
- **Candidate:** Dolutegravir (`BROAD_01500`, `CHEMBL1229211`, sodium salt `CHEMBL1213165`, PubChem CID `54726191`, CAS `1051375-16-6`)
- **Target:** Rho-associated protein kinase 2 / ROCK2 (`CHEMBL2973`, UniProt `O75116`)
- **Docking & Structural Metrics:** Consensus score `-10.174 kcal/mol` (`conf1 = -10.217`, `conf2 = -10.13`), `15` contacts (`5` polar) across `ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `GLU140_A`, `GLU170_A`, `ASP218_A`, `ALA231_A`, `ASP232_A`; `QED = 0.7825`; `max_tanimoto = 0.1863`; `md_verdict = null`.

Dolutegravir shows a strong uncalibrated docking score against ROCK2 (`-10.174 kcal/mol`) on a scaffold structurally distinct from known ROCK2 inhibitors (`max_tanimoto = 0.1863`). However, no biochemical/cellular ROCK2 inhibition data or MD simulations exist yet, and extreme plasma protein binding (`>= 98.9%`) severely restricts unbound human exposure (`<= 96 nM` at 50 mg QD), making experimental `IC50`/`Ki` confirmation essential before advancement.

---

## 2. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty:** Pre-fetched `pubmed_novelty` returned `0` hits, ChEMBL records `0` bioactivities for `CHEMBL1229211` on `CHEMBL2973` (UniProt `O75116`), and EuropePMC queries for dolutegravir + ROCK2/Rho-kinase yielded only indirect/neurovascular background articles (`PMID:38828282`, `PMID:40334870`) with no direct ROCK2 inhibition claims. Thus, ROCK2 modulation is **novel**.
- **Primary Target & ChEMBL Off-Targets (`CHEMBL1229211`):**
  - **HIV-1 integrase (`CHEMBL3471`):** `IC50 = 2.7 nM` (HIV-1 `CHEMBL378` `IC50 = 0.5–2.0 nM`, `EC50 = 1.6–13.0 nM`).
  - **OCT2 / SLC22A2 (`CHEMBL1743122`):** `IC50 = 1900.0 nM` (`1.9 uM`), explaining benign clinical increases in serum creatinine via reduced tubular secretion.
  - **Sigma receptors:** ChEMBL lists `Ki = 18.0–32.0 nM` for sigma-2 (`CHEMBL4105907`, `CHEMBL4105864`) and `Ki = 71.0–217.0 nM` for sigma-1 (`CHEMBL4153`, `CHEMBL3602`).
  - **CYP/UGT/Transporter selectivity:** Weak or negligible inhibition of CYP3A4 (`IC50 = 33–65 uM` / `>100 uM`), UGT1A1 (`IC50 > 100 uM`), ABCG2 (`IC50 = 67 uM`), and ABCB1/OATP1B1/1B3 (`IC50 > 90–100 uM`).

---

## 3. Oral Bioavailability, Metabolism & Clinical PK vs. Predicted Affinity
- **Oral Absorption & Delivery:** Absolute oral `%F` is not established in humans per the FDA Tivicay label, but oral tablet absorption is reliable (`Tmax = 2–3 h` fasted; standard tablet suffices without phytosome/liposomal/sublingual delivery). High-fat meals increase `AUC(0-inf)` by `66%` and `Cmax` by `67%`.
- **First-Pass & Clearance:** Primarily metabolized by hepatic **UGT1A1** glucuronidation with minor **CYP3A** involvement (substrate *in vitro* of UGT1A3, UGT1A9, P-gp, BCRP). Strong UGT1A1/CYP3A inducers significantly reduce exposure.
- **Clinical Cmax (Total vs. Unbound) vs. Affinity:**
  - At the standard **50 mg once-daily** clinical dose (`MW = 419.4 g/mol`), geometric mean steady-state total plasma `Cmax = 3.67 mcg/mL` (`~8.75 uM` / `8751 nM`; `4.15 mcg/mL` or `~9.90 uM` at 50 mg BID; `PMID:42811541` covers plasma/CSF PK).
  - Plasma protein binding is **`>= 98.9%`** in humans (FDA label; ChEMBL `CHEMBL612558` `PPB > 99.0%`), giving an unbound fraction `fu <= 0.011`.
  - Consequently, **unbound plasma `Cmax` is `<= 96 nM`** (`~60–96 nM` for `fu = 0.007–0.011`). While `-10.174 kcal/mol` nominally maps to `~35 nM` if treated as an ideal `DeltaG`, docking energies are uncalibrated; if true ROCK2 `IC50`/`Ki` is `>= 1 uM`, systemic unbound concentrations at standard clinical doses will fall well short of target engagement.

---

## 4. Clinical Safety & Regimen Fit (`CHRONIC_DAILY_CANDIDATE`)
- **Cardiotoxicity & Cytotoxicity:** No FDA boxed warning (`black_box_warning = 0` in ChEMBL). Preclinical hERG assays and clinical thorough QT (TQT) studies show no significant hERG inhibition or QTc prolongation. ChEMBL cellular cytotoxicity is low relative to therapeutic unbound levels (`MT4 CC50 = 15000 nM`, `Vero C1008 CC50 > 40000 nM`).
- **Clinical Warnings:** FDA Warnings & Precautions include **hypersensitivity reactions** (rash, systemic symptoms, potential severe liver injury requiring immediate cessation) and **hepatotoxicity / DILI** (transaminase elevations, hepatitis, acute liver failure reported even without pre-existing liver disease, with higher risk in HBV/HCV co-infection). Periconceptional **embryo-fetal neural tube defect (NTD)** risk was flagged in observational data (`PMID:43099921`), prompting contraception/first-trimester risk-benefit counseling.
- **Chronic Daily Suitability:** Long-term daily dosing at 50 mg QD is clinically established in HIV-1 (`NCT03547908`, `NCT03754803`, `PMID:41910934`, `PMID:43223213`), supporting `CHRONIC_DAILY_CANDIDATE` status from a systemic tolerability standpoint rather than `REJECTED_CLINICAL_SAFETY`. However, off-label chronic geroprotective repurposing of an HIV integrase inhibitor (`IC50 = 2.7 nM`) requires liver-function monitoring and antimicrobial stewardship, and cannot be justified without proven sub-100 nM ROCK2 activity.

---

## 5. Lab & OTC Access
- **CAS & Availability:** Verified CAS `1051375-16-6` (free acid; `1051375-19-9` sodium salt). Widely sold as analytical/preclinical reagent by commercial chemical vendors (e.g., Sigma-Aldrich, SelleckChem, LGC Standards) and as multi-source generic prescription tablets globally.
- **OTC Status:** **Not OTC (Prescription-only / Rx)**.

## 6. Recommended Next Steps
1. Run an *in vitro* biochemical kinase assay (e.g., ADP-Glo / TR-FRET) for dolutegravir against human ROCK2 (`O75116`) to determine true `IC50`/`Ki` (go/no-go threshold `IC50 <= 100 nM` given `<= 96 nM` unbound clinical `Cmax`).
2. Run 100 ns MD simulation to verify binding-pose stability (`md_verdict`), as `max_tanimoto = 0.1863` indicates a non-canonical kinase scaffold.