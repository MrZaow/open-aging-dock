<!-- task_key=pk_cmax_audit:hsd11b1_OTCC_452967 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK Cmax Audit — Steviol (`OTCC_452967`) vs. 11β-HSD1 (`hsd11b1`)

**Verdict:** `PK_LOW_EXPOSURE`  
**Candidate:** Steviol (`CID: 452967`, CAS `471-80-7`, `CHEMBL463996`; MW `318.4 g/mol`, XLogP `3.8`, Rotatable Bonds `1`)  
**Target:** 11-beta-hydroxysteroid dehydrogenase 1 (`hsd11b1`) | **Consensus Docking:** `-10.683 kcal/mol` (`STABLE_BINDER`)

---

## 1. Human Oral Dosing & Bioavailability (`%F`)

* **Clinical / OTC Dosing Regimen:** Steviol itself is not marketed as an isolated oral supplement; human intake occurs via **steviol glycosides** (e.g., stevioside, rebaudioside A). Regulatory agencies (JECFA/EFSA) set an Acceptable Daily Intake (ADI) of **0–4 mg/kg bw/day** in steviol equivalents (`PMID 41777858`, `PMID 27181453`). Human PK/PD trials tested:
  * **Wheeler et al. (2008, `PMID 18555578`):** Single oral doses of **5 mg/kg bw** rebaudioside A or **4.2 mg/kg bw** stevioside in healthy adult men.
  * **Geuns et al. (2007, `PMID 17202597`):** **750 mg/day** stevioside (250 mg capsules TID for 3 days) in healthy adults.
  * **Roberts et al. (2016, `PMID 27181453`):** Single oral **40 mg/kg bw** stevioside (~16 mg/kg bw steviol equivalents; 10× ADI) in male subjects.
  * **T2DM Crossover Trial (`PMID 36057030`, `NCT03510624`):** Single **3 g** oral dose of rebaudioside A in 30 patients with T2DM.
* **Absorption & Metabolic Fate (`%F`):**
  * Intact steviol glycosides resist upper GI hydrolysis and show negligible intact systemic absorption (`PMID 17202597`, `PMID 41777858`).
  * Colonic microbiota completely deglycosylate parent glycosides into the aglycone **steviol** (`PMID 17202597`, `PMID 32745585`).
  * Based on 72-hour urinary excretion of steviol glucuronide (`PMID 18555578`), **~59%** (rebaudioside A) and **~62%** (stevioside) of the oral dose is absorbed as steviol equivalents, with unabsorbed aglycone eliminated in feces.
  * However, absorbed steviol undergoes **near-complete first-pass hepatic glucuronidation** mediated by **UGT2B7** (low concentration) and **UGT1A3** (`PMID 24296138`) into **steviol glucuronide** (SV-glu / SVAG). Consequently, **systemic oral bioavailability (`%F`) of unconjugated free steviol is effectively ~0%**.

---

## 2. Human Plasma `Cmax`, Protein Binding (`fu`), `t1/2`, and BBB Penetration

| Parameter | Free Steviol (Active Aglycone) | Steviol Glucuronide (Circulating Conjugate) | Source |
| :--- | :--- | :--- | :--- |
| **Plasma `Cmax` (4.2–5 mg/kg single dose)** | Not primary circulating analyte (trace/negligible) | **1,886 ng/mL** (stevioside, ~3.8 µM) / **1,472 ng/mL** (reb A, ~3.0 µM) | `PMID 18555578` |
| **Plasma `Cmax` (750 mg/day × 3d stevioside)** | **Undetectable** (below UV LOD; `~0 nM`) | **33 µg/mL** (21.3 µg/mL steviol eq., ~66.9 µM eq.) | `PMID 17202597` |
| **Median `Tmax` / Terminal `t1/2`** | `Tmax` ~19.5–20 h (high dose) | `Tmax` **8.0–12.0 h** (single dose), **19.5 h** (3 g reb A); `t1/2` **~14 h** | `PMID 18555578`, `PMID 27181453`, `PMID 36057030` |
| **Plasma Protein Binding (`fu`)** | Exact human `fu` unquantified; weak reversible albumin binding (`BSA` quenching) | Polar organic anion; cleared renally via **OAT3** | `PMID 34023281`, `PMID 31760750` |
| **Unbound Plasma `Cmax`** | **Effectively ~0 nM** (undetectable at 750 mg/day) | ~3.0–3.8 µM total at ADI-range single doses (polar glucuronide) | `PMID 17202597`, `PMID 18555578` |

* **BBB Penetration:** Unproven and pharmacokinetically unfavorable for central 11β-HSD1 inhibition. Free steviol (`XLogP 3.8`, carboxylic acid) is absent from systemic circulation due to rapid UGT2B7/UGT1A3 conjugation (`PMID 17202597`, `PMID 24296138`), while the circulating acyl glucuronide (`SVAG`) is a bulky hydrophilic OAT3 substrate (`PMID 31760750`) that was **not measurable in human umbilical cord blood** (`PMID 34500483`), indicating restricted barrier traversal. No human CSF/brain steviol PK data exist; rodent brain studies (`PMID 40867176`, `PMID 33128194`, `PMID 29789785`) assessed cortical/hypothalamic markers without quantifying brain steviol levels.

---

## 3. Potency Comparison & ClinicalTrials.gov Evidence

* **11β-HSD1 Potency Gap:** ChEMBL (`CHEMBL463996`, 51 bioactivities) contains **no experimental IC50/Ki measurements for steviol on human 11β-HSD1 (`HSD11B1`)**; recorded assays show weak micromolar-to-sub-millimolar activity (`10–340 µM` across cell/cytotoxicity panels, `31.6 µM` on EHMT2). Even if `-10.683 kcal/mol` docking corresponded to low-micromolar or sub-micromolar biochemical potency, an **undetectable (`~0 nM`) unbound plasma `Cmax` of free steviol** yields `Cmax,u / IC50 << 0.01`, precluding systemic or CNS 11β-HSD1 target engagement.
* **ClinicalTrials.gov Review:** Trials of steviol glycosides focus on metabolic/glycemic endpoints rather than aging or 11β-HSD1:
  * **`NCT03510624`** (`PMID 36057030`, Completed, T2DM): Single **3 g** oral rebaudioside A tested at `Tmax` (19.5 h) showed **no effect** on glucose, insulin, or C-peptide excursions during OGTT.
  * **`NCT02834715`** (Completed, Diabetes Mellitus, *Stevia rebaudiana* extract), **`NCT05287906`** (Completed, Overweight/Obesity & T2DM, acute appetite hormone release), **`NCT05992688`** (Completed, pediatric adiposity/insulin sensitivity), and **`NCT02800707`** (Completed, Impaired Glucose Tolerance, gut microbiome).

---

## 4. Conclusion

Although steviol glycosides are well tolerated at the `0–4 mg/kg/day` ADI (`PMID 41777858`, `PMID 27181453`, `PMID 18555578`) and ~59–62% of the oral dose reaches the portal circulation after colonic hydrolysis, **near-complete first-pass glucuronidation (`PMID 24296138`) renders free unconjugated steviol undetectable in human plasma (`PMID 17202597`)**. Because unbound active aglycone `Cmax` is effectively `~0 nM` with negligible expected BBB entry, steviol receives **`PK_LOW_EXPOSURE`**.