# Tier 1 Primary Audit: TP-3654 (Nuvisertib) on ROCK2

## 1. Candidate & Target Identity
- **Candidate:** TP-3654 (INN/USAN: **nuvisertib**, SGI-9481; `BROAD_04441`), PubChem `CID:66598080`, CAS `1361951-15-6`, UNII `EOB0N7BOY4`, `CHEMBL3975308` (noted via ChEMBL cross-reference; direct EBI ChEMBL REST endpoint returned HTTP 500 during audit).
- **Physicochemistry (PubChem `CID:66598080`):** MW `418.5 Da`, `XLogP = 4.6`, rotatable bonds `4`, `QED = 0.6147`, `max_tanimoto = 0.1935` vs known ROCK2 ligands.
- **Target:** Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116` / `ROCK2_HUMAN`).
- **In Silico Docking & MD:** Consensus docking `-10.203 kcal/mol` (`conf1: -10.037`, `conf2: -10.368`), 17 contacts (3 polar) spanning ATP-site/catalytic residues (`ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LYS121_A`, `LEU123_A`, `GLU170_A`, `LEU221_A`, `ASP232_A`). **Molecular dynamics validation has not been performed (`md_verdict: null`).**

## 2. PubMed Novelty & Target Validation
- **Novelty Check:** `0` PubMed hits linking TP-3654/nuvisertib to ROCK2 (`O75116`) or aging/geroprotection (`pubmed_novelty: []`).
- **Primary Mechanism (`PMID:24953177` / `PMC4198696`; `PMID:42806053`; `PMID:42122166`; `PMID:42692917`):** TP-3654 is a second-generation, ATP-competitive oral **pan-PIM kinase inhibitor** developed for hematologic malignancies (myelofibrosis) and solid tumors:
  - **PIM-1:** `Ki = 5 nM` (cellular phospho-BAD S112 `EC50 = 67 nM` in HEK-293)
  - **PIM-3:** `Ki = 42 nM`
  - **PIM-2:** `Ki = 239 nM`
- **Kinome Off-Targets (`PMID:24953177`):** In a 340-kinase screen at `1 uM`, TP-3654 inhibited 38 kinases `>50%`, with `22/42` profiled kinases (38 protein + 4 PI3K lipid kinases) showing `IC50 < 300 nM`, notably **PI3Kgamma, PI3Kdelta, and PI3Kalpha**. It retains `>=10-fold` selectivity for PIM-1 over all other tested kinases and ~100-fold reduced FLT3 activity vs SGI-1776. **No direct experimental ROCK2 `IC50` or `Ki` is published**, so on-target ROCK2 potency remains unverified.

## 3. Pharmacokinetics, Oral Bioavailability (%F) & Exposure Gap
- **Preclinical PK (`PMID:24953177`):** In female SD rats (40 mg/kg PO in 10% polysorbate 20 vs 2 mg/kg IV), oral bioavailability `%F = 39%`, `Tmax = 1 h`, `t1/2 = 4.1 h`.
- **Human Clinical Dosing & Trials:** Four registered trials: `NCT03715504` (Phase 1 solid tumors, N=22, completed, `hasResults: False`), `NCT06389955` & `NCT07492355` (Phase 1 capsule/tablet bioavailability and food-effect, completed), and `NCT04176198` (Phase 1/2 myelofibrosis, recruiting, est. N=240; monotherapy doses **480–720 mg QD** and **360–720 mg BID**).
- **Unbound Cmax vs Predicted Affinity:** Quantitative human oral `%F`, total/unbound plasma `Cmax`, and plasma protein binding (critical given `XLogP = 4.6`) are not publicly disclosed in ClinicalTrials.gov results or PubMed abstracts. Because primary PIM-1 (`Ki = 5 nM`, cellular `EC50 = 67 nM`) and PI3K off-target (`<300 nM`) engagement occurs at low nanomolar concentrations, systemic exposure sufficient for unconfirmed ROCK2 inhibition would heavily engage PIM/PI3K signaling.

## 4. Clinical Safety & Commercial Status
- **Commercial / OTC Availability:** **Not OTC and not FDA-approved** (investigational Phase 1/2 oncology asset, Tolero/Sumitomo Pharma; research-grade chemical only).
- **Preclinical Cardiotoxicity / CYP (`PMID:24953177`):** Engineered to eliminate first-generation SGI-1776 QT/hERG liability; shows no appreciable in vitro hERG block or major CYP450 inhibition, and no weight loss in mice at 200 mg/kg PO (5 days on / 2 days off).
- **Human Clinical AEs (`NCT04176198` monotherapy reports):** No DLTs observed up to 720 mg BID and no black-box warning, but substantial tolerability constraints for non-oncology use:
  - **GI toxicity:** Diarrhea (~53% Grade 1; ~5.2% Grade 3), nausea (~40% Grade 1, ~21% Grade 2), vomiting (~30% Grade 1), asthenia (~2.6% Grade 3).
  - **Hepatobiliary:** Grade 3 increased blood bilirubin (~3.9%).
  - **Hematologic (in myelofibrosis):** Grade 3 thrombocytopenia (~16.9%) and anemia (~13%).

## 5. Verdict & Regimen Fit
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** (clearly unsuitable as a `CHRONIC_DAILY_CANDIDATE` given GI burden, Grade 3 hyperbilirubinemia/cytopenias at clinical oncology doses, and potent nanomolar PIM-1/PI3K polypharmacology; not `REJECTED_CLINICAL_SAFETY` because hERG/DLT profile is manageable and oncology-dose toxicity is not an irreversible organ/black-box hazard).
- **Next Verification Gates:** (1) Biochemical `IC50`/`Ki` assay against human ROCK2 (`O75116`), (2) MD simulation of the docked complex, and (3) extraction of human `Cmax,u` at sub-oncology doses to assess therapeutic window over PIM-1 (`5 nM`) and PI3K (`<300 nM`).