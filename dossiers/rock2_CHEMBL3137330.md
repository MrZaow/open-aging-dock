# Tier 1 Primary Audit: CABOTEGRAVIR SODIUM (`CHEMBL3137330`) vs. ROCK2 (`CHEMBL2973`)

## Executive Summary & Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional — requires biochemical ROCK2 validation prior to any repurposing; unsuitable for unmonitored chronic daily geroprotective use due to FDA hepatotoxicity monitoring, HIV-1 resistance Boxed Warning, and unconfirmed kinase selectivity)*
- **Key Rationale:** Cabotegravir sodium (`CHEMBL3137330`, CAS `1051375-13-3`, PubChem CID `46215800`) scores favorably in consensus docking against human ROCK2 (`CHEMBL2973`, UniProt `O75116`: `consensus_kcal = -10.018 kcal/mol`, `conf1 = -10.196`, `conf2 = -9.84`, `15` contacts, `6` polar, `QED = 0.7943`) with high structural novelty (`max_tanimoto = 0.1881`). However, there are **zero** experimental ROCK2 activity records (`chembl_total_nM_records = 0`), **zero** PubMed/literature links to ROCK2 or aging (`pubmed_novelty = []`), and no MD refinement (`md_verdict = null`). Moreover, cabotegravir is a potent HIV-1 integrase strand transfer inhibitor (INSTI) with `IC50 = 0.22–3.0 nM` and `>99.8%` plasma protein binding (`Cmax,u ≈ 37–79 nM` at `30 mg QD`).

---

## 1. PubMed Novelty & Target Alignment
- **PubMed / Literature Novelty:** No published biochemical, cellular, or aging studies connect cabotegravir to ROCK2 (`O75116`). Pre-fetched PubMed novelty returned `0` hits; EuropePMC queries returned only non-mechanistic overlap (`PMID:42496289`, amide-drug overview) and HIV/PK/liver studies (`PMID:43093795`, `PMID:42358057`).
- **Predicted Binding Mode:** Docked contacts span `ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP218_A`, `ASP232_A` (DFG motif), `GLU140_A`, `GLU170_A`, `GLY101_A`, and `ILE98_A`. Because cabotegravir's carbamoyl-pyridone core is optimized for two-metal ($\text{Mg}^{2+}$) chelation in HIV-1 integrase rather than canonical ROCK2 hinge pharmacophores, the `-10.018 kcal/mol` docking score carries substantial false-positive risk without enzymatic `IC50`/`Ki` confirmation.

---

## 2. ChEMBL Pharmacology & Off-Target Profile
- **Identifiers:** `CHEMBL3137330` (cabotegravir sodium; `MW 427.3 g/mol`) maps to active parent `CHEMBL2403238` (cabotegravir, 58 ChEMBL activity records).
- **On-Target Antiviral Potency:** Potent inhibition of HIV-1 integrase strand transfer (`CHEMBL3471`: `IC50 = 0.22 nM`, `0.34 nM`, `3.0 nM`) and HIV-1 replication (`CHEMBL378`: `IC50 = 0.2–1.3 nM`).
- **Assayed Off-Targets:** Negligible SARS-CoV-2 3CL-Pro inhibition (`9.95–13.27%` at `20 µM`, `CHEMBL4523582`), weak/inconsistent HDAC6 inhibition (`26.03%` / `-4.95%`, `CHEMBL1865`), and a time-dependent CYP3A4 inhibition flag (`CHEMBL340`). No kinase panel or ROCK2 data exist in ChEMBL.

---

## 3. Human Oral Bioavailability & PK Exposure Margin
- **Human Oral PK (FDA Label / Vocabria; `NCT02799264`, `NCT01648257`):**
  - **Oral Bioavailability (`%F`):** `~76%` (`Tmax ≈ 3 h`; high-fat meal increases AUC by `~14%`; oral terminal `t1/2 ≈ 41 h`, metabolized primarily via UGT1A1/UGT1A9 glucuronidation).
  - **Clinical Dose & Total `Cmax`:** At the approved oral dose of `30 mg QD`, steady-state geometric mean `Cmax = 8.0 µg/mL` (5th–95th percentile `5.3–11.9 µg/mL`), corresponding to `~18.7–19.7 µM` total plasma drug.
  - **Unbound Plasma `Cmax,u`:** Human plasma protein binding is `>99.8%` per FDA label (`Fu < 0.002`; `CHEMBL613424` lists `Fu = 0.004`), yielding an estimated unbound `Cmax,u ≈ 37–79 nM`.
- **Exposure vs. Predicted Affinity:** While `Cmax,u` (`~37–79 nM`) numerically overlaps the theoretical free-energy conversion of `-10.018 kcal/mol` (`~45 nM` at 298 K), true kinase `IC50`/`Ki` is unknown, and `Cmax,u` already exceeds HIV-1 integrase `IC50` (`0.22–3.0 nM`) by >12-fold.

---

## 4. Clinical Safety, Commercial Status & Next Steps
- **Commercial / Regulatory Status:** CAS `1051375-13-3` (Cabotegravir sodium, CID `46215800`) is an FDA-approved **prescription-only** antiretroviral (`Vocabria` 30 mg oral tablets; `Apretude`/`Cabenuva` extended-release IM, `NCT06033547`, `NCT02076178`, `NCT02478463`). **Not available OTC.**
- **Safety Warnings:**
  - **FDA Boxed Warning (PrEP / Apretude):** Risk of HIV-1 drug resistance if used in individuals with undiagnosed HIV-1 infection; negative HIV-1 testing is required prior to dosing.
  - **Hepatotoxicity:** FDA label warns of elevated serum transaminases and rare clinically apparent drug-induced liver injury (DILI; `PMID:42358057`), requiring clinical/laboratory monitoring and prompt discontinuation if hepatotoxicity occurs.
  - **Other Risks:** Hypersensitivity reactions, depressive disorders, and prolonged systemic persistence (`t1/2` 5.6–11.5 weeks) if injectable depot formulations are used.
- **Recommended Gate:** Run a cell-free recombinant human ROCK2 (`O75116`) kinase `IC50`/`Ki` assay (plus selectivity counter-screen vs. ROCK1) and MD stability check before advancing.