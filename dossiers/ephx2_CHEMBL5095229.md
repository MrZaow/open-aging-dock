# Primary Audit: Bezuclastinib (`CHEMBL5095229`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (not suitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/longevity repurposing)
- **CAS & Commercial/OTC Status:** Verified **CAS `1616385-51-3`** (PubChem `CID 75593308`; MW `331.4 Da`, `XLogP 3.2`, `3` rotatable bonds). **Not OTC and not commercially approved**; bezuclastinib (CGT9486 / PLX9486) is an investigational Phase 2/3 oncology/hematology tyrosine kinase inhibitor (`NCT05208047`, `NCT05186753`, `NCT06208748`; expanded access `NCT06948955` no longer available), accessible commercially only as a laboratory research chemical.

---

## 2. Computational Evidence & Novelty Against EPHX2
- **In Silico Docking & MD:** Bezuclastinib scored **`-11.223 kcal/mol`** consensus (`-11.165` / `-11.28 kcal/mol`) on `CHEMBL2409` with MD classification **`STABLE_BINDER`** (`0.794 Å` mean RMSD, `-27.29 kcal/mol` interaction energy), forming `10` contacts (`3` polar) involving key EPHX2 pocket/catalytic residues (`ASP335_A`, `TYR383_A`, `TYR466_A`, `GLN384_A`, `TRP336_A`, `PHE267_A`, `LEU408_A`, `MET419_A`, `VAL498_A`, `TRP525_A`). It is structurally distinct from known sEH inhibitors (`max_tanimoto = 0.2031`, `QED = 0.5332`).
- **PubMed Novelty:** Pre-fetched `pubmed_novelty` returned **0 hits** for bezuclastinib + EPHX2/sEH. Literature confirms its validated pharmacology is exclusively type-I **KIT** tyrosine kinase inhibition (`PMID:42690334`, `PMID:40737063`, `PMID:40733131`). Any appearance under "epoxide hydrolase" in vendor screening trees reflects catalog categorization rather than experimental `IC50`/`Ki` activity on EPHX2.

---

## 3. Pharmacology, Off-Target Potency & PK/Exposure Assessment
- **Primary Target Liability (KIT Inhibition):**
  - Pre-fetched ChEMBL records (`CHEMBL5095229` vs. `CHEMBL1936`, Mast/stem cell growth factor receptor Kit) report `Ki = 5,500 nM` (`pChEMBL = 5.26`, alongside `105,000 nM` records).
  - Preclinical and clinical literature characterizes bezuclastinib as a nanomolar selective type-I inhibitor of mutant and wild-type KIT: cellular `IC50 ≈ 6.6–14 nM` against KIT D816V (Ba/F3 and HMC-1.2 models), `IC50 ≈ 7.1 nM` (KIT V560G/D816V), and `IC50 ≈ 61 nM` against SCF-stimulated wild-type KIT, with murine in vivo pKIT `IC50 ≈ 325 ng/mL` (~`0.98 µM` total plasma).
  - Even if computational binding to EPHX2 translated to sub-micromolar affinity, systemic dosing would produce severe on-target **KIT suppression (`6.6–61 nM`)** across hematopoietic progenitors, mast cells, melanocytes, and GI interstitial cells of Cajal.
- **Oral Bioavailability (`%F`), Dosing & Plasma Exposure:**
  - Administered orally; clinical development transitioned from Formulation A to an optimized spray-dried dispersion (**Formulation B**) specifically to enhance human oral bioavailability (`%F` exact absolute value undisclosed in public clinical summaries).
  - **Human Clinical Doses:** `600 mg` orally once daily (with sunitinib in Phase 3 PEAK GIST, `NCT05208047`), with `100 mg` to `1,000 mg/day` regimens evaluated across SUMMIT (`NCT05186753`) and APEX.
  - **PK Benchmarks:** Preclinical rat PK (`25 mg/kg` p.o.) shows `Cmax ≈ 2,592 ± 364 ng/mL` (~`7.8 µM` total), `AUClast ≈ 21,509 ± 2,558 h·ng/mL`, and `t1/2 ≈ 2.8 h`. Human trial cohorts achieve dose-proportional systemic exposures sufficient for full KIT target engagement, with minimal CNS penetration. Exact human unbound `Cmax` and plasma protein binding fractions are not publicly disclosed, and **experimental EPHX2 `IC50`/`Ki` is absent**, preventing any positive selectivity margin over KIT.

---

## 4. Clinical Safety & Toxicity Assessment
Across Phase 2/3 trials (**APEX** in advanced systemic mastocytosis, **SUMMIT** in non-advanced SM, and **PEAK** in GIST), bezuclastinib exhibits dose-limiting hematologic and hepatic toxicities acceptable only in oncology/mastocytosis settings:
1. **Myelosuppression / Cytopenias (APEX):** Neutropenia in `30–31%` of patients (**`~24%` Grade ≥3**) and thrombocytopenia in `~25%` (**`~14%` Grade ≥3**), representing the primary driver of drug-related dose reductions.
2. **Hepatotoxicity / DILI Risk:** ALT/AST transaminase elevations occurred in **`~21%`** of APEX patients (including Grade 3 events requiring dose holds/reductions) and **`~9.7%`** in SUMMIT extended follow-up. Because non-advanced SM patients have near-normal life expectancy, FDA safety review has scrutinized liver toxicity and Risk Evaluation and Mitigation Strategies (REMS) requiring strict early liver enzyme monitoring.
3. **Chronic KIT-Mediated Adverse Events:** Hair color change/depigmentation (`30–31%`) and dysgeusia (`~28%`), alongside fatigue, nausea, and peripheral edema.

**Conclusion:** While docking/MD suggests structural complementarity to EPHX2 (`-11.223 kcal/mol`), bezuclastinib is an unapproved, myelosuppressive, hepatotoxicity-monitored KIT kinase inhibitor (`6.6–61 nM`) with zero validated sEH activity. It is **strictly rejected (`REJECTED_CLINICAL_SAFETY`)** for chronic or intermittent aging repurposing.