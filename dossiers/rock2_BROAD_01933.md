# Primary Scientific Audit: GDC-0941 (Pictilisib) vs. ROCK2 (`CHEMBL2973` / `O75116`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable as `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)
- **Summary:** Despite strong *in silico* docking (`-10.182 kcal/mol`) and MD stability (`STABLE_BINDER`, `RMSD 2.278 Å`), **GDC-0941 (pictilisib, `CHEMBL521851`)** is experimentally confirmed **inactive against ROCK2** (`Kd > 10,000–30,000 nM` in kinome-wide screens) while acting as a potent nanomolar **pan-Class I PI3K inhibitor** (`IC50 = 3.0–75.0 nM`). At clinically achievable exposures, on-target PI3K blockade causes severe oncology-grade toxicities (hyperglycemia, Grade 3 rash, pneumonitis, GI toxicity, transaminitis), rendering it unsafe and mechanistically invalid for ROCK2-targeted geroprotection.

---

## 2. Compound Identity & Regulatory / Commercial Status
- **Name / Identifiers:** GDC-0941 / Pictilisib (`CHEMBL521851`, PubChem CID `17755052`)
- **CAS Numbers:** `957054-30-7` (free base), `957054-50-1` (bismesylate salt)
- **Physicochemical Properties:** MW `513.6 g/mol`, `XLogP = 1.6`, 5 rotatable bonds, QED `0.4326`
- **Commercial / Regulatory Status:** Investigational oncology agent (Max Clinical Phase: **Phase 2**). **Not FDA/EMA-approved and not available OTC**; restricted to clinical trials and preclinical research supply.

---

## 3. Target Validation, PubMed Novelty & Off-Target Pharmacology
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)
- **Experimental ROCK2 Activity (Falsification of Docking):** Two independent kinome-wide binding datasets in ChEMBL directly tested `CHEMBL521851` against human `ROCK2` (`CHEMBL2973`) and found **no significant binding**:
  - `Kd > 10,000 nM` (`10 µM`) — *Davis et al.*, `CHEMBL1908390` (`PMID:22037378`)
  - `Kd > 30,000 nM` (`30 µM`) — *Klaeger et al.*, `CHEMBL3991601` (`PMID:29191878`)
- **Canonical On-Target Potency (Pan-Class I PI3K):**
  - `PI3Kα` (`CHEMBL4005`): `IC50 = 3.0 nM`, `Ki = 10.2 nM`
  - `PI3Kδ` (`CHEMBL3130`): `IC50 = 3.0 nM`
  - `PI3Kβ` (`CHEMBL3145`): `IC50 = 32.0–33.0 nM`
  - `PI3Kγ` (`CHEMBL3267`): `IC50 = 66.0–75.0 nM`
  - Downstream cellular pathway inhibition (`p-AKT`, `CHEMBL4282`): `IC50 = 28–46 nM`
- **PubMed Novelty Against ROCK2 / Aging:** `pubmed_novelty` returned 0 hits for GDC-0941 + ROCK2. Any aging/longevity literature on GDC-0941 reflects canonical PI3K/AKT pathway modulation rather than ROCK2 engagement. Given the **>3,000- to >10,000-fold potency gap** between PI3K (`3 nM`) and ROCK2 (`>10–30 µM`), ROCK2 engagement cannot occur selectively *in vivo*.

---

## 4. Human Pharmacokinetics & Unbound Exposure vs. Target Affinity
- **Oral Absorption & Bioavailability (`%F`):** Rapidly absorbed (`Tmax ~2 h`) with dose-proportional PK across `15–450 mg` QD (`PMID:25568261`). Nonclinical oral `%F` is species-dependent (~78% in mice, ~19% in monkeys) with pH-dependent weak-base solubility; human AME and relative bioavailability were evaluated in `NCT01474668` and `NCT01240226`.
- **Plasma Protein Binding:** High (`>93%` bound; unbound fraction `fu < 0.07`, binding human serum albumin at Sudlow site I).
- **Clinical Dose & Unbound Exposure:** At the oncology RP2D of `330 mg` QD (`PMID:25568261`; reduced to `260 mg` QD in FERGI Part 2, `PMID:27155741`), total systemic exposure exceeds `AUC > 20 µmol·h/L`, achieving `>90%` `p-AKT` suppression via nanomolar unbound concentrations. Reaching `10–30 µM` unbound plasma `Cmax` to engage `ROCK2` is pharmacologically impossible and thousands of times above the pan-PI3K lethal/toxic threshold.

---

## 5. Clinical Safety & Toxicity Profile
Clinical trials (`NCT00960960`, `NCT00928330`, `NCT00975182`, `PMID:31020608`, `PMID:25568261`, `PMID:27155741`) document severe, dose-limiting class toxicities unacceptable for aging/preventive use:
- **FERGI Randomized Phase 2 Trial (`PMID:27155741`):** At `340 mg` QD (plus fulvestrant), **45%** of patients required dose reduction (`24%`) or permanent discontinuation (`22%` vs. `5%` placebo) due to AEs, forcing a protocol dose reduction to `260 mg` QD. Grade ≥3 AEs occurred in **61%** (vs. `28%` placebo) and serious AEs in **16%** (vs. `1%` placebo).
- **Key Toxicities & Organ Risks:**
  - **Metabolic Toxicity:** Marked on-target **hyperglycemia and hyperinsulinemia** (`PI3Kα` insulin-signaling blockade).
  - **Dermatologic & Mucosal Toxicity:** Grade 3 maculopapular **rash** (primary Phase 1 DLT at `330–450 mg` QD, `PMID:25568261`), **stomatitis/mucositis**, and **diarrhea**.
  - **Organ / Hepatotoxicity:** **Pneumonitis** and **elevated liver transaminases (ALT/AST)** leading to treatment discontinuations (`PMID:27155741`).

---

## 6. Final Recommendation
**Reject (`REJECTED_CLINICAL_SAFETY`).** Do not advance GDC-0941 (`CHEMBL521851`) for ROCK2 (`CHEMBL2973`) or any chronic/pulsed longevity indication. Experimental kinome data already refute ROCK2 binding (`Kd > 10–30 µM`), and clinical Phase 1/2 evidence demonstrates prohibitive pan-PI3K metabolic, cutaneous, hepatic, and pulmonary toxicity.