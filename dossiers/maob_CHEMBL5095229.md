## Executive Summary: Bezuclastinib (`CHEMBL5095229`) on Monoamine Oxidase B (`CHEMBL2039` / `UniProt:P27338`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY` (Regimen Classification: `REJECTED_CLINICAL_SAFETY`)

Bezuclastinib (`CGT9486` / `PLX9486`, `CAS: 1616385-51-3`, `PubChem CID: 75593308`) is an investigational, selective type I **KIT** receptor tyrosine kinase inhibitor in Phase 2/3 development for gastrointestinal stromal tumors (GIST) and systemic mastocytosis (SM). In silico docking predicts strong binding to human **MAO-B** (`UniProt:P27338`, `CHEMBL2039`) with a consensus score of **-12.259 kcal/mol** (`-12.211` / `-12.308 kcal/mol`) and high structural novelty (`max_tanimoto = 0.2794`). However, despite zero prior literature linking bezuclastinib to MAO-B, it is **rejected on clinical safety and pharmacology grounds** for geroprotective/anti-aging repurposing due to potent on-target KIT kinase inhibition (`IC50 ~ 14 nM`), clinically significant transaminase elevations / DILI monitoring concerns (`5.9%` permanent discontinuations at `100 mg` QD), high rates of KIT-driven hair depigmentation (`69.5%`), lack of human CNS/unbound PK validation, and absence of approved generic or OTC access.

---

### 1. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty (`MAOB`, `CHEMBL2039`, `UniProt:P27338`):** A PubMed search for `(bezuclastinib OR CGT9486 OR PLX9486) AND (MAOB OR MAO-B OR "monoamine oxidase")` returned **0 publications** (`pubmed_novelty: []`), confirming that MAO-B modulation by bezuclastinib is completely unexplored in peer-reviewed literature.
- **In Silico Docking Profile:** Consensus docking (`-12.259 kcal/mol`) places the ligand (`MW = 331.4 Da`, `XLogP = 3.2`, `QED = 0.5332`, `3` rotatable bonds) into the MAO-B active-site/substrate cavity with `10` contacts (`4` polar) involving `PHE168_A`, `LEU171_A`, `CYS172_A`, `ILE198_A`, `ILE199_A`, `GLN206_A`, `ILE316_A`, `TYR326_A`, `TYR398_A`, and `TYR435_A`. No molecular dynamics simulation has been performed (`md_verdict: null`).
- **Known Target & Off-Target Liability (`KIT`):**
  - ChEMBL (`CHEMBL5095229`) lists 4 biochemical records, all against Mast/stem cell growth factor receptor Kit (`CHEMBL1936`), with `Ki` values ranging from `5,500 nM` (`pChEMBL = 5.26`) to `105,000 nM` under specific assay conditions.
  - Published preclinical data establish bezuclastinib as a potent active-state (type I) **KIT** inhibitor (targeting exon 17/18 mutants including KIT D816V) with cellular `IC50 ~ 14 nM` in human mast cell lines (HMC-1.2) (`PMID:43112375`, `PMID:42690334`, `PMID:34236401`). Any systemic exposure targeting a hypothetical micromolar/nanomolar MAO-B off-target would concomitantly suppress physiological KIT signaling.

---

### 2. Oral Bioavailability, Clinical PK & Dose Realism
- **Clinical Dosing:** Evaluated orally at **100 mg once daily (QD)** in non-advanced systemic mastocytosis (`NCT05186753`, `PMID:43112375`) and **600 mg QD** (optimized Formulation B, paired with sunitinib `37.5 mg` QD) in Phase 3 GIST (`PEAK`, `NCT05208047`, `PMID:42690334`; earlier Formulation A used up to `1000 mg` QD in `NCT02401815`, `PMID:34236401`).
- **Oral Bioavailability (`%F`) & Formulation:** Oral absorption of the original Formulation A was suboptimal enough to require engineering an **optimized Formulation B** to reduce pill burden and enhance systemic bioavailability (`PMID:42690334`).
- **PK & CNS Data Gaps:** Exact human absolute `%F`, unbound plasma `Cmax`, plasma protein binding (`fu`), hepatic glucuronidation/CYP clearance fractions, and blood–brain barrier (BBB) penetration are **not publicly reported** in PubMed abstracts or ChEMBL. Consequently, free brain exposure relative to predicted MAO-B affinity cannot be verified, and biochemical `IC50`/`Ki` against human MAO-B remains untested.

---

### 3. Clinical Safety & Regimen Classification
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens).
- **Hepatotoxicity / Transaminitis (DILI Risk):**
  - In the randomized Phase 2 **SUMMIT** trial (`NCT05186753`, `PMID:43112375`, `100 mg` QD, `n=119` vs placebo `n=60`), overall **Grade ≥3 adverse events** occurred in **22.0%** vs **10.0%** (placebo).
  - **ALT/AST elevations** occurred in ~22% all grades (vs ~6.6% placebo) and Grade ≥3 in **5.9%** (vs 0% placebo); elevated aminotransferases were the **sole AE leading to permanent discontinuation (`5.9%`)** (`PMID:43112375`). While no Hy's law cases (bilirubin/coagulation abnormalities) were observed and levels resolved upon stopping, FDA regulatory scrutiny highlighted REMS/ETASU liver enzyme monitoring requirements for non-malignant populations.
  - In advanced SM (`APEX`), ALT/AST elevations reached ~28% all grades (~6% Grade ≥3).
- **On-Target KIT Toxicities:** Hair color changes (hypopigmentation via melanocyte KIT blockade) occurred in **69.5%** of patients at `100 mg` QD (`PMID:43112375`). In `PEAK` (`NCT05208047`, `PMID:42690334`), `600 mg` QD + sunitinib increased Grade ≥3 toxicities and treatment modifications. Chronic KIT suppression in healthy aging adults poses unacceptable risks to hematopoiesis, stem-cell niches, and GI pacemaker cells.

---

### 4. Lab & Commercial / OTC Access
- **CAS Number:** `1616385-51-3` (verified via PubChem `CID: 75593308`).
- **Availability:** Available only as a research-grade reagent from specialty chemical vendors (e.g., SelleckChem, InvivoChem) for preclinical assay validation. It is **not** available OTC or as an approved cheap generic (investigational Phase 2/3 oncology/mastocytosis asset).

---

### 5. Actionable Conclusion
Do not advance bezuclastinib for human aging or chronic MAO-B repurposing. If computational exploration of this scaffold is desired, restrict work strictly to **in vitro recombinant human MAO-B (`UniProt:P27338`) enzymatic `IC50` screening** and counter-screening against **KIT (`CHEMBL1936`)** to determine whether non-KIT-inhibiting analogs exist.