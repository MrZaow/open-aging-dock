<!-- task_key=red_team_audit:hsd11b1_OTCC_13934286 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: Ganoderol B (`hsd11b1_OTCC_13934286`) vs. 11β-HSD1

**Verdict:** `DOWNGRADE_RISK`  
**Prior Verdict Challenged:** `UNCERTAIN_NEEDS_DATA` (`-10.695 kcal/mol`, `MARGINAL_BINDER`, `3.39 Å` mean RMSD)  
**Regimen Classification:** **Not suitable for `CHRONIC_DAILY_CANDIDATE`**; deprioritize from further GPU MD compute. At most exploratory `INTERMITTENT_PULSE_ONLY` or topical investigation *only if* biochemical enzymatic potency (`HSD11B1` vs. `HSD11B2`) is verified first.

---

## 1. Challenge to Prior Computational & Novelty Assessment
- **PubMed & ChEMBL Novelty (Verified):** Zero direct experimental evidence links **Ganoderol B** (ganodermadiol; PubChem `CID:13934286`, `CHEMBL240972`) to **11β-HSD1 (`HSD11B1`)**. Pre-fetched PubMed novelty returned `0` hits; EuropePMC (`Ganoderol B AND (HSD11B1 OR 11beta-HSD1 OR hydroxysteroid)`) yielded only 1 tangential TCM review (`PMID:19203653`), and `CHEMBL240972` records `18` bioactivities with **zero** `HSD11B1` or `HSD11B2` entries. While crude *Ganoderma lucidum* extracts have been reported in cosmetic/network-pharmacology literature (`PMID:40291539`, `PMID:27213329`) to modulate metabolic/cortisol pathways, isolated Ganoderol B remains completely unvalidated on `11β-HSD1`.
- **Docking vs. MD Reality Check:** The `-10.695 kcal/mol` consensus docking score is a classic **lipophilic scoring artifact** driven by a rigid tetracyclic lanostane scaffold (`0` aromatic rings, `XLogP = 7.4`, ChEMBL `alogp = 7.23`, `TPSA = 40.46 Å²`). Crucially, MD already flags **`MARGINAL_BINDER` (`3.39 Å` mean RMSD)**, indicating unstable active-site engagement. Spending additional GPU MD compute before generating a wet-lab enzymatic `IC50` is poor ROI.

---

## 2. Oral Bioavailability, PK & Dose Realism
- **Human PK Gap:** `0` clinical trials (`ClinicalTrials.gov`) and **zero** human PK parameters (`%F`, total/unbound plasma `Cmax`, `t1/2`, `fu`) exist for isolated Ganoderol B.
- **Physicochemical & First-Pass Bottleneck:** With `MW = 440.7 g/mol`, `XLogP = 7.4`, `HBD = 2`, `HBA = 2`, `TPSA = 40.46 Å²`, and `1` Lipinski Ro5 violation (`QED = 0.44`), Ganoderol B suffers from poor aqueous solubility, high expected plasma protein binding (`fu << 0.01`), and first-pass CYP oxidation / Phase II glucuronidation or sulfation at its C-3 and C-26 hydroxyls. Unbound systemic `Cmax` from oral ingestion of unstandardized Reishi extracts—where Ganoderol B is a minor constituent—is unlikely to reach the micromolar concentrations seen in ChEMBL in vitro assays without **phytosome, lipid-nanoparticle, or polar prodrug formulation**.
- **Critical Challenge to "Zero Oral Bioactivity" Assumption (`PMID:17499997` / `CHEMBL1139983`):** Notably, in Sprague-Dawley rats, oral Ganoderol B at **`0.001–0.1 mg/kg/day` p.o. for 7 days** suppressed testosterone-induced ventral prostate growth by **`31%–49%`**, despite weak in vitro potency at human AR LBD (`50%` DHT displacement at `15 µM`) and rat steroid 5α-reductase (`37%` inhibition at `113 µM`). This implies either high target-tissue accumulation, active metabolites, or potent in vivo AR-signaling downregulation at sub-mg/kg oral doses—confirming oral pharmacodynamic activity in rodents while simultaneously amplifying endocrine off-target risk.

---

## 3. Safety, Polypharmacology & Counter-Screen Risks
- **Primary Off-Target Liability (Anti-Androgenic Pharmacology):** Oral suppression of prostate growth and PSA/AR signaling (`PMID:17499997`) at `0.001–0.1 mg/kg/day` directly conflicts with chronic systemic aging/longevity dosing (risk of hypogonadism, sarcopenia, bone mineral loss, and sexual dysfunction).
- **Promiscuous Low-Potency Bioactivity (`CHEMBL240972`):** Verified ChEMBL screening shows broad micromolar activity across unrelated targets:
  - BV2 LPS-induced NO inhibition: `IC50 = 13.72 µM` (`91.32%` viability, `CHEMBL3826961`)
  - Acetylcholinesterase (AChE): `IC50 = 26.78 µM` (`BChE > 200 µM`, `CHEMBL1914414`)
  - HeLa cytotoxicity: `IC50 = 101 µM` (`CHEMBL2203027`)
  - α-Glucosidase: `IC50 = 110.1–119.8 µM` (`CHEMBL2440051`, `CHEMBL3593234`)
- **Missing Critical Safety Screens:**
  - **`11β-HSD2` Counter-Screen:** Unassessed. Pentacyclic/tetracyclic triterpenes (cf. glycyrrhetinic acid) notoriously inhibit `11β-HSD2`, causing apparent mineralocorticoid excess (hypertension, hypokalemia).
  - **hERG & DILI:** No dedicated hERG patch-clamp `IC50` exists (lipophilic `XLogP 7.4` warrants caution). In vitro `HepG2` data (`CHEMBL5260832`) suggest hepatoprotective ALT/AST reductions under H₂O₂ stress rather than acute cytotoxicity, though rare idiosyncratic DILI reports exist for crude *Ganoderma* supplements.
  - **BBB Penetration:** Low `TPSA` (`40.46 Å²`) permits passive CNS entry, though high `XLogP` (`7.4`) favors nonspecific lipid trapping.

---

## 4. Lab & OTC Access
- **CAS & Commercial Sourcing:** Verified **CAS `104700-96-1`**. Not available as a cheap, standardized single-ingredient OTC generic. Available only as mg-scale purified research standards from **Cayman Chemical** (Item No. `34324`, `≥95%`) and **ChemFaces** (`≥98%` HPLC). Commercial Reishi (*Ganoderma lucidum*) OTC supplements lack Ganoderol B standardization and contain complex triterpene/polysaccharide mixtures.

---

## 5. Gate Decision Before Any Further GPU Compute
Do **not** allocate additional GPU MD cycles. If kept in backlog at all, require low-cost biochemical triage first: (1) human `11β-HSD1` vs. `11β-HSD2` enzymatic `IC50` counter-screen, and (2) confirmation that `HSD11B1` potency exceeds its `~15 µM` AR / sub-mg/kg oral anti-androgenic liability by `>100×`.