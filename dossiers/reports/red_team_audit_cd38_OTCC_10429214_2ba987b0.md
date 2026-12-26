<!-- task_key=red_team_audit:cd38_OTCC_10429214 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: Dioxinodehydroeckol (`cd38_OTCC_10429214`) vs. CD38

**Verdict:** `DOWNGRADE_RISK` (halt further GPU MD compute; challenge `UNCERTAIN_NEEDS_DATA` and `OTC/Nutra` classification)

## 1. Executive Summary & Challenge to Prior Assessment
While Dioxinodehydroeckol (`OTCC_10429214`, PubChem `CID:10429214`, `CHEMBL559870`, CAS `639514-05-9`) exhibits strong consensus docking (`-10.599 kcal/mol`) and MD pose stability (`STABLE_BINDER`, mean RMSD `1.889 Å`) in the CD38 catalytic cleft, advancing to additional GPU MD compute is **not justified**. The candidate combines four major translational liabilities:
1. **Zero experimental CD38 validation** coupled with classic polyhydroxylated polyphenol promiscuity.
2. **Severe oral PK bottleneck** driven by high polarity (`TPSA = 138 Å²`, `5` H-bond donors) and confirmed **human Phase II glucuronidation** (`PMID:30321272`).
3. **Phase/access misclassification**: tagged `OTC/Nutra`, yet isolated Dioxinodehydroeckol is strictly an **RUO-only** analytical standard, not an OTC generic.
4. **Unbound Cmax vs. off-target/cytotoxicity mismatch**, including active viability reduction in human KU-812F cells at `1–50 µM` (`AID 427082`).

---

## 2. PubMed Novelty & Target Validation Audit
- **CD38 Novelty Confirmed (Unvalidated):** Searches across EuropePMC (`"Dioxinodehydroeckol" OR "eckstolonol"` with `CD38 / NADase / NAD+ / sirtuin / SIRT1` — 25 hits; `"phlorotannin" AND "CD38"` — 4 hits including `PMID:42042213`, `PMID:39858100`, `PMID:34436249`) and ClinicalTrials.gov (`0` trials for isolated Dioxinodehydroeckol) confirm **zero experimental publications, patents, or bioassays** linking Dioxinodehydroeckol to CD38 inhibition or NAD+ preservation. (The `PMID:39858100` hit merely mentions clinical anti-CD38 monoclonal antibodies in multiple myeloma.)
- **Promiscuous Polyphenol / Artifact Risk:** With `0` rotatable bonds and `5` phenolic hydroxyls on a rigid planar pentacyclic dibenzodioxin-oxanthrene core (`[1,4]benzodioxino[2,3-a]oxanthrene-1,3,6,9,11-pentol`, InChIKey `LBHQACSAGWCMAB-UHFFFAOYSA-N`), Dioxinodehydroeckol closely resembles a PAINS/H-bond-network artifact in rigid cleft docking. Confirmed unrelated enzymatic/cellular hits in PubChem/ChEMBL include:
  - **BACE1:** non-competitive inhibition `IC50 = 5.35 µM` (`5350 nM`), `Ki = 8.0 µM` (`8000 nM`) (`AID 483707`, `AID 483708`).
  - **β-Glucuronidase:** competitive inhibition (`PMID:40915449`, 2025; *E. cava* phlorotannins `IC50` range `0.3–30.3 µM`).
  - **FcεRI / KU-812F:** `16.9–25.2%` suppression (`CHEMBL559870`) alongside **active cytotoxicity** at `1–50 µM` (`AID 427082`).
  - **SARS-CoV 3CLpro:** weak `IC50 = 146.5–158.3 µM` vs. Vero `CC50 > 200 µM` (`SI > 1.4`; `AID 753301`, `AID 753310`, `AID 753302`).

---

## 3. Oral Bioavailability, Human PK & Unbound Cmax Realism
- **Physicochemical Permeability Limits:** `MW = 370.3 Da`, `XLogP = 2.4`, `TPSA = 138 Å²`, `HBD = 5`, `HBA = 9`. High TPSA and 5 phenolic H-bond donors restrict passive intestinal absorption and make **BBB penetration negligible** (contradicting in silico CNS speculation such as `PMID:36513873` without specialized delivery).
- **Confirmed Human Glucuronidation (`PMID:30321272`, `NCT02295878`):** In an 80-participant human RCT administering *Ascophyllum nodosum* polyphenol extract (`100 mg/day` polyphenols for 8 weeks), untargeted UHPLC-HRMS plasma/urine metabolomics specifically detected **`dioxinodehydroeckol-glucuronide`** as a circulating/excreted biomarker—directly confirming extensive Phase II UGT conjugation in humans.
- **Preclinical Oral PK Bottleneck (`PMID:39590780`, 2024):** Rat IV (`10 mg/kg`) vs. oral (`100` and `1,000 mg/kg`) PK of *Ecklonia cava* phlorotannins (dieckol, 8,8'-bieckol, PFF-A) demonstrated severely limited oral plasma detectability, rapid clearance, and non-linear `Cmax`/`AUC` scaling, concluding that advanced formulations (lipid/nano/micellar) or non-systemic gut mechanisms are required.
- **Cmax vs. Affinity Verdict:** No human unbound `Cmax` is established for pure Dioxinodehydroeckol. At realistic OTC *Ecklonia cava* extract doses (`250–500 mg/day` whole extract, where Dioxinodehydroeckol is a minor component), parent unbound plasma `Cmax` will remain far below the micromolar window (`~5 µM`) where its known biochemical effects occur—and parent drug is rapidly converted to glucuronide conjugates that lack validated CD38 binding.

---

## 4. Regimen, Safety Fit & Lab/OTC Access
- **Safety & Regimen Classification:** **Insufficient clinical safety data for chronic dosing (cannot be classified as `CHRONIC_DAILY_CANDIDATE`).**
  - *Missing toxicology:* No hERG patch-clamp IC50, no isolated human DILI/hepatotoxicity data, and no chronic pure-compound NOAEL exist.
  - *In vitro liability:* Active cell viability reduction in human KU-812F basophilic cells occurs at `1–50 µM` (`AID 427082`), overlapping typical polyphenol screening concentrations, whereas Vero `CC50 > 200 µM` (`AID 753302`).
  - *On-target CD38 consideration:* Systemic CD38 inhibition requires careful immune/NAD+ homeostasis monitoring; however, unformulated oral Dioxinodehydroeckol will not achieve sustained systemic target engagement anyway.
- **Lab & OTC Access (`Phase` Misclassification):** CAS `639514-05-9` is **NOT available OTC or as a cheap generic**. It is supplied strictly as an **RUO reference standard** (µg–mg scale) by specialty chemical vendors. Standardized *Ecklonia cava* OTC extracts are heterogeneous mixtures with variable, minor Dioxinodehydroeckol content and cannot substitute for a single-agent CD38 inhibitor.

---

## 5. Gating Criteria (If Ever Reconsidered)
Do **not** run additional GPU MD simulations unless wet-lab gating clears all three hurdles:
1. **Cell-free human CD38 NADase IC50** with `0.01% Triton X-100` detergent control (to rule out colloidal aggregation) and thermal shift / SPR confirmation.
2. **Counter-screen panel:** BACE1, β-glucuronidase, hERG patch-clamp, and human hepatocyte/KU-812F cytotoxicity (`CC50`).
3. **Metabolite & PK rescue:** Confirm whether `dioxinodehydroeckol-glucuronide` retains CD38 activity or demonstrate sub-micromolar unbound parent `Cmax` using a phytosome/liposomal or non-oral formulation.