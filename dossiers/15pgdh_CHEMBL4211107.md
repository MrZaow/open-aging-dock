# Primary Audit: ATB-346 (Otenaproxesul) vs. 15-PGDH (`CHEMBL1293255` / `UniProt:P15428`)

## 1. Executive Summary & Regimen Classification
- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (not suitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`).
- **Compound Identity:** **ATB-346** (otenaproxesul; `CHEMBL4211107`; PubChem `CID:25065981`; CAS **`1226895-20-0`**; MW 365.4 g/mol; XLogP 4.2; QED 0.4172).
- **Commercial / Regulatory Status:** Investigational Phase 2 small molecule (`black_box_warning: 0` in ChEMBL, not approved, **not commercially available OTC/Rx**—only sold as a research reagent). Placed on **FDA Clinical Hold on March 28, 2024** due to drug-induced liver injury (DILI) / transaminase elevation concerns, leading to halting of its planned Phase 2 acute pain trial and corporate insolvency/restructuring of Antibe Therapeutics.

---

## 2. Target Novelty & Mechanistic Conflict (`15-PGDH` / `HPGD`)
- **PubMed Novelty:** Zero publications (`pubmed_novelty = []`) link ATB-346 to direct inhibition of 15-hydroxyprostaglandin dehydrogenase (`15-PGDH`, `UniProt:P15428`, `CHEMBL1293255`). While 15-PGDH appears broadly in NSAID/GI mucosal homeostasis discussions, there is no experimental `IC50` or `Ki` demonstrating ATB-346 inhibition of `15-PGDH` in ChEMBL (`CHEMBL4211107` has no annotated 15-PGDH bioactivity).
- **In Silico vs. Functional Paradox:** Although docking/MD scores suggest stable binding in the `15-PGDH` pocket near cofactor `NAD302_A` (`consensus_kcal = -10.135 kcal/mol`, `conf1_kcal = -10.452`, `conf2_kcal = -9.818`; `md_verdict = STABLE_BINDER`, `md_rmsd_mean_A = 2.461`, `md_interaction_kcal = -40.32`, 15 contacts / 2 polar interactions with `ALA140_A, GLN148_A, GLY184_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO183_A`; `max_tanimoto = 0.25`), ATB-346 is chemically an **aryl-ester prodrug of naproxen conjugated to 4-hydroxythiobenzamide** (an H₂S-releasing moiety).
- **Counter-Therapeutic Pharmacology:** Geroscience inhibition of 15-PGDH aims to **elevate** tissue PGE₂ to promote regeneration. In contrast, ATB-346 rapidly releases naproxen and achieves **>94% systemic COX-1/COX-2 inhibition** in humans (`PMID:30834513`), which **depletes** PGE₂ biosynthesis upstream—directly opposing the intended pro-regenerative PGE₂ elevation of 15-PGDH blockade.

---

## 3. Human Oral Bioavailability, PK & Exposure vs. Predicted Affinity
- **Prodrug Cleavage & Rapid Hydrolysis:** In ChEMBL (`CHEMBL4190227`, `PMID:28646655`), ATB-346 exhibits a very short half-life (`T1/2 = 0.2233 hr`, ~13.4 min) with `Cmax = 23,500.0 nM` (23.5 uM) in preclinical PK, reflecting rapid esterase-mediated hydrolysis in gut, liver, and plasma into **naproxen** and **4-hydroxythiobenzamide**.
- **Human Clinical Dosing & PK (`NCT03220633`, `NCT03291418`, `NCT03978208`):** In a 14-day Phase 2B trial in 244 healthy volunteers (`PMID:30834513`, `NCT03291418`), oral ATB-346 **250 mg once daily** produced comparable >94% COX inhibition to naproxen 550 mg twice daily, with ~14%–37% lower systemic naproxen exposure than equimolar naproxen and reduced enterohepatic recirculation. Because parent ATB-346 behaves as a rapidly cleaved ester prodrug, sustained **unbound human plasma `Cmax` of intact ATB-346** at the `15-PGDH` active site is unestablished and unlikely to remain intact in vivo.

---

## 4. Clinical Safety & Toxicology Assessment
- **Human Hepatotoxicity / DILI & FDA Clinical Hold (Disqualifying):**
  - Across Phase 2 clinical evaluations (`NCT03978208`, `PMID:30834513`), transient clinically significant **liver transaminase elevations (ALT/AST)** occurred in ~**4.7%–5.4%** of subjects even over short 10–14 day dosing regimens.
  - Higher-dose / extended-dosing and AME studies uncovered transaminase elevations **>5x ULN**, prompting DILIsym quantitative systems toxicology modeling, program pauses, and an **FDA Clinical Hold (March 28, 2024)** halting Phase 2 clinical progression.
- **Preclinical Cytotoxicity & Off-Targets (`CHEMBL4190227`):** Measured cytotoxicity in ChEMBL shows `HepG2 IC50 = 227,600.0 nM` (227.6 uM) and `L02 IC50 = 3,614,900.0 nM` (3.61 mM); weak off-target screening hits include HDAC6 (7.55%–29.0% inhibition in `CHEMBL4808148`) and SARS-CoV-2 assays (<10% inhibition). No human hERG or carcinogenicity clearance is established.
- **GI & NSAID Class Profile:** While upper GI ulceration (>=3 mm) over 14 days was markedly reduced vs. naproxen (3% vs. 42%, `PMID:30834513`), chronic systemic COX inhibition still carries standard NSAID renal and cardiovascular liabilities.

---

## 5. Conclusion
ATB-346 (`CHEMBL4211107`, CAS `1226895-20-0`) is **rejected (`REJECTED_CLINICAL_SAFETY`)** due to (1) confirmed human **hepatotoxicity / ALT-AST elevations** culminating in an **FDA Clinical Hold (March 2024)**, (2) rapid esterase cleavage (`T1/2 = 0.2233 hr`) limiting intact exposure at `15-PGDH`, and (3) mechanistic antagonism wherein >94% COX inhibition suppresses PGE₂ synthesis, contradicting the PGE₂-sparing rationale of `15-PGDH` (`UniProt:P15428`) inhibition.