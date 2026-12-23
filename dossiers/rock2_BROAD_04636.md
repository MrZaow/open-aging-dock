# OpenAgingLab Tier 1 Primary Audit: Vorapaxar (`BROAD_04636`) for ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (Neither a `CHRONIC_DAILY_CANDIDATE` nor suitable for `INTERMITTENT_PULSE_ONLY` geroprotective repurposing).
- **Candidate:** Vorapaxar (`SCH 530348`, `MK-5348`, Zontivity; `CHEMBL493982`; sulfate salt `CHEMBL2107386`; PubChem `CID 10077130`; CAS `618385-01-6`).
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`).
- **Rationale:** Although vorapaxar shows a strong consensus docking score (`-10.282 kcal/mol`) and has no published direct ROCK2 inhibition in PubMed, it is a potent, ultra-long-acting (`t1/2 ~ 8 days`) **PAR-1 (`F2R`) antagonist** (`Ki = 8.1 nM`) carrying an **FDA Black Box Warning for fatal and intracranial bleeding** (with Phase 3 trial `NCT00527943` terminated). Its bleeding liability, contraindication in prior stroke/TIA/ICH, high plasma protein binding (`>=99%`), and multi-day effective half-life (`3–4 days`) make systemic repurposing in an aging population clinically unacceptable.

---

## 2. Docking & Chemical Novelty vs. PubMed Literature
- **In Silico Screen Metrics:**
  - Consensus affinity: `-10.282 kcal/mol` (`conf1`: `-10.672 kcal/mol`, `conf2`: `-9.891 kcal/mol`), `12` contacts, `3` polar interactions (`ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLU170_A`, `GLY101_A`, `LEU221_A`, `LYS121_A`, `MET169_A`).
  - Physicochemical profile: MW `492.6` g/mol, `XLogP 5.3`, `6` rotatable bonds, `QED 0.5476`, `max_tanimoto 0.2342`.
- **PubMed Novelty & Pharmacology:**
  - Direct PubMed query (`pubmed_novelty`) returned `0` hits linking vorapaxar as a direct `ROCK2` inhibitor.
  - **Known Primary Pharmacology:** Vorapaxar is an approved first-in-class, selective oral antagonist of protease-activated receptor 1 (**PAR-1 / F2R**) (`PMID: 19705342`), with a radioligand binding **`Ki = 8.1 nM`** and functional platelet aggregation **`IC50 ≈ 25 nM`** (haTRAP-induced) and **`~47 nM`** (thrombin-induced).
  - **Pathway Overlap Note:** Thrombin/PAR-1 activation couples via $G_{\alpha 12/13}$ to RhoA and downstream ROCK1/ROCK2 to drive platelet shape change and endothelial permeability. Literature co-mentions reflect upstream PAR-1 blockade modulating Rho/ROCK-dependent cytoskeletal events rather than direct ROCK2 kinase inhibition.

---

## 3. Oral Bioavailability, PK & Dose Realism
- **Clinical Dosing:** `2.08 mg` vorapaxar free base (`2.5 mg` vorapaxar sulfate) orally once daily.
- **Oral Bioavailability (`%F`):** Mean absolute oral bioavailability is **`~100%`** (`tmax ≈ 1–3 h` fasting; high-fat meals lower `Cmax` by ~21% and delay `tmax` by ~45 min without altering total AUC). No phytosome/liposomal delivery enhancement is required for absorption.
- **Metabolism & Elimination:** Hepatically metabolized primarily by **CYP3A4 (`UniProt: P08684`)** with minor CYP2J2 involvement into active circulating metabolite M20 and M19. Strong CYP3A4 inhibitors/inducers significantly alter exposure.
- **Half-Life & Accumulation:** Effective half-life is **`3–4 days`** with a prolonged terminal elimination half-life of **`~8 days`** (range `7–11 days` / `159–317 h`), producing a `4.7- to 6.4-fold` accumulation ratio at steady state (~21 days).
- **Unbound Plasma Exposure vs. Affinity:** Both vorapaxar and M20 are **`>=99%` bound** to human plasma proteins (chiefly serum albumin; unbound fraction `fu <= 0.01`). While exact numeric human unbound `Cmax` in `nM` was not captured in the retrieved FDA label summaries, the tiny `2.08 mg/day` clinical dose combined with `>=99%` protein binding severely restricts free plasma concentrations, and dose escalation to engage a lower-affinity off-target like ROCK2 would induce severe hemorrhage given near-complete PAR-1 occupancy at `Ki = 8.1 nM`.

---

## 4. Clinical Safety & Geroprotector Suitability
- **FDA Boxed Warning (Black Box):** Carries a prominent Boxed Warning for **serious, life-threatening, intracranial hemorrhage (ICH), and fatal bleeding**.
- **Strict Contraindications:** Contraindicated in patients with a history of stroke, transient ischemic attack (TIA), ICH, or active pathological bleeding.
- **Clinical Trial Evidence:** Of 5 sampled clinical trials (`NCT00527943`, `NCT00684203`, `NCT02545933`, `NCT00132912`, `NCT02548650`), the Phase 3 acute coronary syndrome trial **`NCT00527943`** is **`TERMINATED`** (excess bleeding/ICH risk).
- **Aging Repurposing Assessment:** Even `INTERMITTENT_PULSE_ONLY` dosing is precluded because the `3–4 day` effective (`~8 day` terminal) half-life causes persistent platelet PAR-1 inhibition and bleeding vulnerability—an unacceptable hazard in older adults with higher baseline cerebrovascular and fall risks.

---

## 5. Regulatory, CAS & Commercial Availability
- **CAS Number:** `618385-01-6` (verified via PubChem).
- **OTC / Generic Status:** **Not available OTC** and not a low-cost consumer supplement; it is a prescription-only medication (Zontivity) in clinical use. Available as a research-grade reagent from commercial chemical vendors (e.g., MedChemExpress, Selleckchem, DC Chemicals) solely for in vitro biochemical validation (e.g., confirming whether `ROCK2` kinase `IC50` exists at all in cell-free assays).