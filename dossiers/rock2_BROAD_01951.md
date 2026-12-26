# Tier 1 Primary Audit: Gepotidacin (`BROAD_01951`) vs. ROCK2 (`CHEMBL2973`)

**Target:** Rho-associated protein kinase 2 (ROCK2) — `CHEMBL2973` / UniProt `O75116`  
**Candidate:** Gepotidacin (`GSK2140944`, `CHEMBL3317856`, PubChem CID `25101874`, CAS `1075236-89-3`)  
**Verdict & Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing)

---

## 1. Computational Binding & PubMed Novelty
- **In Silico Docking & MD Summary:** Gepotidacin achieved a consensus docking score of `-10.183 kcal/mol` (`conf1: -10.335 kcal/mol`, `conf2: -10.031 kcal/mol`, corresponding roughly to a predicted `Kd ≈ 34 nM` at 298 K) and was classified as `STABLE_BINDER` over MD (`mean RMSD = 1.178 Å`, interaction energy `-39.51 kcal/mol`). It forms `13` contacts (`2` polar) across ROCK2 ATP-pocket/hinge/DFG residues (`ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `LYS121_A`, `MET169_A`, `ASP218_A`, `LEU221_A`, `ALA231_A`, `ASP232_A`) with high scaffold novelty (`max_tanimoto = 0.1667`, `QED = 0.6244`).
- **PubMed Novelty & ChEMBL Pharmacology:** Zero PubMed records link gepotidacin (`GSK2140944`) to human ROCK2 (`O75116` / `CHEMBL2973`), making the predicted interaction computationally novel. In ChEMBL (`CHEMBL3317856`), gepotidacin has no curated human kinase bioactivity; its established mechanism is selective dual inhibition of bacterial type II topoisomerases—bacterial DNA gyrase (`CHEMBL2311224`; *S. aureus* `CHEMBL3038482` `IC50 = 47.0 nM`) and topoisomerase IV (`CHEMBL2363076`; *S. aureus* `CHEMBL3038508` `IC50 = 600.0 nM`), with `MIC90` values of `0.25–4.0 µg/mL` against *S. pneumoniae* (`CHEMBL347`), *S. aureus* (`CHEMBL352`), and *E. coli* (`CHEMBL354`) (`PMID:43085766`, `PMID:43137235`).

---

## 2. Human Oral Bioavailability, PK & Dose Realism
- **Oral Absorption & Protein Binding:** Per the FDA prescribing information for **Blujepa** (gepotidacin; `MW = 448.5 g/mol`, `XLogP = 0.1`), absolute human oral bioavailability is **`~45%`**, supported by Phase 1 `[14C]`-ADME and relative bioavailability trials (`NCT02000765`, `NCT02202187`, `NCT01934205`, `NCT05271799`). Plasma protein binding is low (`25%–41%` bound; `25%–33%` bound to alpha-1-acid glycoprotein), yielding an unbound fraction `fu ≈ 0.59–0.75`.
- **Clinical `Cmax` vs. Predicted Affinity:** At the FDA-approved uncomplicated UTI regimen (`1,500 mg` PO BID for 5 days, administered after a meal to mitigate GI intolerance; `PMID:42809288`, `PMID:43159750`), mean total plasma `Cmax` is `4.2 µg/mL` (`≈ 9.36 µM`, `AUC0-12 = 22.8 µg·h/mL`; ChEMBL `CHEMBL372` also records `Cmax = 15,606.54 nM` at higher exposures). This corresponds to an **unbound plasma `Cmax ≈ 5.5–7.0 µM` (`5,500–7,000 nM`)**—roughly `160–200×` above the docking-estimated `Kd (~34 nM)`. Thus, oral systemic exposure is ample without needing phytosome/liposomal reformulation, **but** therapeutic systemic levels sit directly atop severe on-target and off-target safety liabilities.

---

## 3. Clinical Safety, Off-Targets & Regimen Fit
Gepotidacin is classified as **`REJECTED_CLINICAL_SAFETY`** for aging or chronic/pulse ROCK2 repurposing due to four converging liabilities:
1. **Dose-Dependent QTc Prolongation / Cardiac Risk:** Although *in vitro* hERG (`KCNH2`, `CHEMBL240`) inhibition is weak (`IC50 = 1,400,000 nM` / `1.4 mM` / `588 µg/mL`), clinical TQT evaluations demonstrate dose- and concentration-dependent QTc prolongation (mean `~13 ms` at `1,000 mg` IV up to `~23 ms` at higher exposures). FDA labeling warns against use in congenital long QT syndrome, pre-existing cardiac disease, or concomitant QTc-prolonging agents, and contraindicates co-administration with strong CYP3A4 inhibitors.
2. **Off-Target Acetylcholinesterase Inhibition (AChEI) at Clinical Exposures:** FDA NDA secondary pharmacology demonstrates reversible AChE inhibition with **`IC50 = 10.7 µM`**, overlapping directly with clinical total plasma `Cmax` (`9.36 µM` at `1,500 mg` BID; higher after `3,000 mg` gonorrhea dosing). This drives dose-limiting cholinergic adverse events (diarrhea, nausea, vomiting, hypersalivation, diaphoresis, dizziness, muscle spasms, dysarthria, presyncope) and carries risks of bradycardia, AV block, bronchospasm, and seizures.
3. **Antimicrobial Stewardship, Microbiome & CDAD Hazards:** Potent bactericidal activity (`47.0 nM` DNA gyrase `IC50`) sits in the same nanomolar window as the predicted ROCK2 affinity (`~34 nM`), leaving **no antibiotic-sparing therapeutic window**. Chronic or repeated intermittent dosing in non-infected aging adults would disrupt commensal flora, select for antimicrobial resistance (AMR), and risk *Clostridioides difficile*-associated diarrhea (CDAD) and candidiasis.
4. **Hepatic & Renal Considerations:** While 1–5 day trials showed no clinically apparent DILI, severe hepatic impairment (Child-Pugh Class C) significantly increases systemic exposure and cascades into elevated QTc and cholinergic toxicity.

**Regimen Verdict:** Neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is clinically defensible for intact gepotidacin in an older adult population. Any follow-up would strictly require *in vitro* biochemical ROCK2 (`CHEMBL2973`) `IC50` confirmation followed by medicinal chemistry redesign to abolish bacterial topoisomerase, AChE, and QTc-prolonging pharmacophores.

---

## 4. Lab & Commercial Access
- **CAS & Regulatory Status:** Verified CAS **`1075236-89-3`**. Approved by the U.S. FDA as **Blujepa** on March 25, 2025 (uUTI) and December 11, 2025 (uncomplicated urogenital gonorrhea).
- **OTC / Generic Availability:** **Not available OTC and no cheap generic exists**—gepotidacin is a recently approved, patent-protected prescription-only NCE (`Blujepa`). Research-grade material (`CAS 1075236-89-3`) is restricted to preclinical/biochemical vendor supply.