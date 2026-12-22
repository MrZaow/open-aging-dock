# Primary Scientific Audit: CB-5083 (`rock2_BROAD_00938`) for ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging regimens)*

---

## 1. Compound & Target Identification
- **Candidate:** CB-5083 (`BROAD_00938`, PubChem CID `73051434`, ChEMBL ID `CHEMBL3747513`, discovery record `CHEMBL3745611`)
- **CAS Registry Number:** `1542705-92-9` (verified)
- **Commercial / Regulatory Status:** Terminated investigational oncology drug (**not** approved, **not** OTC); available strictly as a laboratory research chemical from biochemical suppliers (e.g., Cayman Chemical, MedChemExpress, APExBIO).
- **SMILES:** `Cc1cc2c(C(N)=O)cccc2n1-c1nc2c(c(NCc3ccccc3)n1)COCC2`
- **Physicochemical Properties:** MW `413.5` g/mol, `XLogP` `3.1`, `5` rotatable bonds, `QED` `0.5221`.
- **Target:** Human Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116`).

---

## 2. Novelty & Structural Docking Assessment
- **PubMed Novelty (`ROCK2` / Aging):** `0` PubMed hits linking CB-5083 to ROCK2 (`O75116`) or ROCK2-mediated longevity/aging pathways. Standard ChEMBL/literature profiling does not establish CB-5083 as an active ROCK2 inhibitor.
- **In Silico Docking (`BroadHub · windows-arm64`):**
  - Consensus affinity: `-10.401 kcal/mol` (`conf1`: `-10.405 kcal/mol`, `conf2`: `-10.396 kcal/mol`)
  - Structural novelty vs. known ligands: `max_tanimoto = 0.234`
  - Binding-site interactions: `15` total contacts (`4` polar) spanning `ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `GLU105_A`, `ALA119_A`, `GLU170_A`, `ASP232_A`.
  - Molecular dynamics: Not yet evaluated (`md_verdict: null`).

---

## 3. Pharmacology, Off-Targets & Pharmacokinetics
- **Primary On-Target Pharmacology (VCP/p97):** CB-5083 is a potent, ATP-competitive, first-in-class inhibitor of the D2 ATPase domain of human **VCP/p97** with biochemical `IC50` = `11–15.4 nM` (`CHEMBL3747513` / `CHEMBL3745611`).
- **Critical Off-Target Liability (Retinal PDE6):** Potent off-target inhibition of photoreceptor **phosphodiesterase-6 (PDE6)** with an ex vivo electroretinography `Ki` = `80 nM` (~7-fold more potent than sildenafil on PDE6; `PMID:33931547`).
- **Oral Bioavailability (`%F`) & Exposure vs. Affinity:**
  - Preclinical mouse oral bioavailability `%F` is `~41%`; a `25 mg/kg` oral dose in mice yields a plasma `Cmax` of `7.95 uM` (`t1/2 ~ 2.56 h`).
  - Human `Cmax` and `%F` across specific mg dose cohorts are not extensively published in open-access literature due to premature Phase 1 termination.
  - **Therapeutic Window Failure:** Because CB-5083 inhibits essential proteostasis machinery (`VCP/p97`, `IC50` `11–15.4 nM`) and retinal `PDE6` (`Ki` `80 nM`) at low-nanomolar concentrations, any systemic exposure capable of engaging a putative off-target kinase like ROCK2 (`CHEMBL2973`) would inevitably saturate VCP/p97 and PDE6, eliminating any viable anti-aging therapeutic index.

---

## 4. Clinical & Preclinical Safety Assessment
1. **Terminated Phase 1 Oncology Trials (Ocular Toxicity):** Both Phase 1 trials—`NCT02223598` (lymphoid hematological malignancies) and `NCT02243917` (advanced solid tumors)—were **TERMINATED** due to dose-dependent visual adverse events (photophobia, dyschromatopsia, transient night blindness) driven by reversible PDE6 inhibition (`PMID:33931547`, `PMID:34983050`).
2. **Mechanism-Based Cytotoxicity:** VCP/p97 inhibition blocks ER-associated degradation (ERAD) and the ubiquitin-proteasome system, inducing severe proteotoxic stress, unfolded protein response (UPR) activation, and apoptosis.
3. **Muscular & Immune Toxicity:** Preclinical evidence (`PMID:36456548`) demonstrates that VCP/p97 inhibition with CB-5083 impairs viral clearance and induces toxicity associated with **muscular damage** (even though context-specific effects were explored in VCP inclusion body myopathy models, `PMID:34998409`).
4. **Summary:** Even though docking shows `-10.401 kcal/mol` on ROCK2, the compound is a cytotoxic, clinically terminated VCP/p97-PDE6 dual inhibitor unsuitable for geroprotective repurposing.