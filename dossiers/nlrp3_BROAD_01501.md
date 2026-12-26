# OpenAgingLab Tier 1 Primary Audit — `nlrp3_BROAD_01501` (Domperidone)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(disqualified for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)*  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3; `CHEMBL1741208`; UniProt `Q96P20`)  
**Candidate:** Domperidone (`BROAD_01501`, `CHEMBL219916`, PubChem CID `3151`, CAS `57808-66-9`, ATC `A03FA03`)

---

## 1. Executive Summary

Domperidone (`consensus_kcal = -9.277 kcal/mol`, `max_tanimoto = 0.1786`) is **categorically disqualified** as an NLRP3 repurposing candidate for aging/geroprotection due to **severe, clinically lethal hERG/QTc cardiotoxicity**, strict international regulatory bans/restrictions, poor oral bioavailability (`~15%`) driven by CYP3A4 first-pass metabolism (creating severe DDI-induced arrhythmia risk), active P-gp (ABCB1) efflux blocking CNS microglial NLRP3 access, **`>180–329×` selectivity penalty** against primary dopamine D2/D3 antagonism, and **zero experimental evidence** of NLRP3 inhibition. Crucially, achieving unbound plasma concentrations matching even the optimistic docking-derived `Kd` (`158.5–290.4 nM`) would exceed the human hERG `IC50` (`57.0 nM`, `PMID:15640612`) by **`2.8–5.1×`**, risking fatal *Torsades de Pointes* (TdP) and sudden cardiac death (SCD). Moreover, published literature demonstrates that endogenous dopamine suppresses NLRP3 via **DRD1–cAMP–MARCH7** (`PMID:25594175`), whereas repeated domperidone D2R blockade **elevates pulmonary TNF and IL-6** in LPS-injured mice (`PMID:29335159`).

---

## 2. Compound Identity, Physicochemistry & Access

| Property | Value | Source / Verification |
| :--- | :--- | :--- |
| **ChEMBL / PubChem / CAS** | `CHEMBL219916` / CID `3151` / `57808-66-9` | ChEMBL API, PubChem, commercial catalogs |
| **InChIKey** | `FGXWKSZFVQUSTL-UHFFFAOYSA-N` | ChEMBL API |
| **SMILES** | `O=c1[nH]c2ccccc2n1CCCN1CCC(n2c(=O)[nH]c3cc(Cl)ccc32)CC1` | Task JSON / ChEMBL canonical match |
| **Formula / MW** | `C22H24ClN5O2` / `425.92 g/mol` | ChEMBL API |
| **aLogP / TPSA / HBA / HBD / RTB** | `3.35` / `78.82 Å²` / `5` / `2` / `5` (`Ro5 = 0`) | ChEMBL API |
| **QED / Max Tanimoto (vs NLRP3)** | `0.5143` / `0.1786` (novel chemotype) | Task JSON |
| **Clinical / Commercial Status** | **NOT FDA-approved (US)**; Rx-only (**POM**) in UK (MHRA 2014) & Canada; EU restricted to Rx/short-term acute nausea & vomiting (`≤30 mg/day`, `≤7 days`, EMA PRAC 2014) | FDA Import Alert 66-41; EMA Art. 31 referral; Health Canada 2015 |
| **Generic / Lab Availability** | Cheap generic `10 mg` tablets ex-US (~`$0.50–0.60/tab` international Rx pharmacies); research solids from Sigma-Aldrich / TCI / Selleckchem (~`$70–230` per `25–100 mg` analytical std; `~€90–300+/g` reagent grade) | Commercial vendor catalogs (CAS `57808-66-9`) |

*ClinicalTrials.gov context:* Active US access is limited to Expanded Access IND for refractory gastroparesis (`NCT02494687`, `AVAILABLE`). Other sampled trials include completed Phase 4 functional dyspepsia (`NCT03617016`) and terminated Phase 2 lactation (`NCT00284024`).

---

## 3. Novelty Check & Structural Docking Appraisal

* **Direct NLRP3 Novelty (`0` hits):** PubMed (`0` Title/Abstract hits), EuropePMC, and ChEMBL (`0` recorded activities at `CHEMBL1741208`) confirm **no published direct binding, ATPase inhibition, or inflammasome-assay activity** for domperidone against NLRP3.
* **Pathway Directionality Conflict:** In the canonical dopamine–NLRP3 axis, dopamine suppresses NLRP3 assembly via **DRD1-coupled cAMP binding and MARCH7-mediated ubiquitination/degradation** (`PMID:25594175`, Yan et al., *Cell* 2015), *not* D2R antagonism. Conversely, 5-day domperidone treatment in LPS-induced acute lung injury in C57BL/6J mice **aggravated BALF TNF and IL-6 production** without reducing tissue damage (`PMID:29335159`, Barreto et al., *Int Immunopharmacol* 2018), raising concern that peripheral D2R blockade could worsen innate-immune pathology.
* **Docking Pose Critique (PDB `7ALV` Allosteric Pocket):** Domperidone contacts `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A` — the **MCC950 allosteric NACHT (Walker A/B–HD1/HD2) binding pocket** resolved in PDB `7ALV` (`2.835 Å`, *J Mol Biol* 2021). However, `MCC950` (`CHEMBL3183703`, NLRP3 `IC50 = 5.0–8.0 nM`, `CHEMBL4184214`, `PMID:29338910`) anchors tightly via an **anionic diarylsulfonylurea** forming critical electrostatic/H-bond contacts with `ARG578`, `ARG351`, and the `ALA227/ALA228` backbone. By contrast, domperidone exhibits **only 1 polar contact out of 12 total contacts** (`8%`), lacks an acidic sulfonylurea warhead, and carries a basic piperidine amine matching classic **hERG/GPCR pharmacophores**. Thus, `-9.277 kcal/mol` (`conf1 = -9.571`, `conf2 = -8.984`) is highly consistent with a **hydrophobic desolvation/burying artifact** in docking (no MD validation performed; `md_verdict: null`). While benzimidazolones are occasionally utilized as neutral urea bioisosteres in designed NLRP3 probes, the parent bis-benzimidazolone-piperidine is structurally optimized for D2R and hERG rather than NLRP3.

---

## 4. ChEMBL Pharmacology & Off-Target Selectivity (`CHEMBL219916`)

| Target (ChEMBL ID) | Species | Metric | Potency (pChEMBL) | Reference / Doc |
| :--- | :--- | :--- | :--- | :--- |
| **NLRP3** (`CHEMBL1741208`) | Human | Docking est. `Kd` | `158.5 nM` (25 °C) / `290.4 nM` (37 °C)* | In silico only; **`0` ChEMBL hits** |
| **DRD2** (`CHEMBL217`, primary) | Human | `Ki` / `IC50` | **`0.882 nM`** (`9.05`) / `2.65 nM` (`8.58`) | `CHEMBL1909046` |
| **DRD3** (`CHEMBL234`) | Human | `Ki` / `IC50` | **`3.5 nM`** (`8.46`) / `18.0 nM` (`7.75`) | `CHEMBL1145120` (`PMID:14521403`), `CHEMBL1909046` |
| **hERG / KCNH2** (`CHEMBL240`) | Human | `IC50` (patch) | **`57.0–57.54 nM`** (`7.24`) | `PMID:15640612`, `CHEMBL1154445` (`PMID:18262683`) |
| **hERG / KCNH2** (`CHEMBL240`) | Human | `IC50` (CHO/open) | **`162.0–162.18 nM`** (`6.79`) | `PMID:11034933`, `CHEMBL1135758` (`PMID:12190308`) |
| **hERG / KCNH2** (`CHEMBL240`) | Human | qHTS / `AC50` | `223.9 nM` / `940.0 nM` (`6.03`) | `CHEMBL1201862` / `CHEMBL5291721` |
| **α1B / α1A** (`CHEMBL315`/`319`) | Rat | `Ki` | `87.0 nM` (`7.06`) / `116.0 nM` (`6.94`) | `CHEMBL1909046` |
| **α2C / H1** (`CHEMBL1916`/`231`) | Human | `Ki` | `147.0 nM` (`6.83`) / `156.0 nM` (`6.81`) | `CHEMBL1909046` |
| **α1D / SERT / NET** | Human | `Ki` | `524` / `1,623` / `2,593 nM` | `CHEMBL1909046` |
| **CYP3A4** (`CHEMBL340`) | Human | HLM `t1/2` / qHTS | `<5 min` (1 µM) / `15.85 µM` | ChEMBL API (rapid substrate clearance) |

*\*Derived from `Kd = exp(ΔG / RT)` using `consensus_kcal = -9.277 kcal/mol` (`conf1 = -9.571`: `96.5 nM` @ 25 °C / `180.2 nM` @ 37 °C; `conf2 = -8.984`: `259.8 nM` @ 25 °C / `467.2 nM` @ 37 °C).*

**Selectivity verdict:** Primary D2R binding (`0.882 nM`) is **`180–329×` more potent** than the optimistic docking `Kd`, and human hERG blockade (`57.0 nM`) is **`2.8–5.1×` more potent** than docking `Kd` — an inverted, untreatable therapeutic index.

---

## 5. Human Oral PK, Delivery Barriers & Free-Concentration Math

* **Absorption & First-Pass:** Absolute oral bioavailability **`%F ≈ 13–17%`** (EMA SmPC `~15%`; Heykants et al., `PMID:7250152`) owing to extensive gut-wall and hepatic first-pass extraction. Dose-proportional AUC over `10–60 mg`; `Tmax = 0.5–1.2 h`.
* **Distribution, PPB & Clearance:** Highly bound to plasma proteins (**`91–93%`**, `fu = 0.07–0.09`). `Vd/F = 6,272 ± 5,100 L`, `CL/F = 4,735 ± 2,017 mL/min` (`PMID:3793955`, Huang et al. 1986). Terminal `t1/2 = 7.5 h` IV (`PMID:7250152`) and `12.6–16.0 h` PO with sensitive 48-h sampling (`PMID:3793955`); prolonged in hepatic/renal impairment.
* **Metabolism & DDI:** Eliminated predominantly via **CYP3A4** (`CL_int = 0.4` vs `0.04 mL/min/nmol` for CYP3A5; `Vmax` enhanced up to **6-fold** by cytochrome b5, `PMID:21281268`, Michaud et al. 2010), plus minor CYP1A2/2E1 aromatic hydroxylation. Potent CYP3A4 inhibitors (e.g., ketoconazole) **triple steady-state exposure** (`PMID:21883386`, Boyce et al. 2012).
* **BBB / CNS Penetration:** **Strong P-gp (ABCB1/MDR1) substrate**; actively effluxed at the blood-brain barrier (`PMID:8647944`, Schinkel et al. 1996; `mdr1a (-/-)` mice develop central neuroleptic effects). Blocks access to CNS/microglial NLRP3, a major aging target compartment.
* **Delivery Workaround Assessment:** Phytosome, liposomal, sublingual, or CYP3A4-inhibitor (e.g., piperine) enhancement of *parent* domperidone is **contraindicated** because raising `Cmax` linearly drives QTc prolongation (`~+2 ms` per `10 ng/mL`, `PMID:21883386`). Notably, a **deuterated analog (`CIN-102` / deudomperidone)** excluded `ΔΔQTcF > 10 ms` up to `~92 ng/mL` (`~216 nM` total) in a Phase 1 TQT study (`PMID:41797689`, Bond et al. 2026), confirming chemical redesign — not formulation tweaking — is required to blunt domperidone's cardiac liability, though CIN-102 remains a D2/D3 gastroparesis agent.

| Oral Regimen / Scenario | Total `Cmax` | Free `Cmax,u` (`fu = 0.07–0.09`) | `D2 Ki` (`0.88 nM`) / `Cmax,u` | `hERG IC50` (`57 nM`) / `Cmax,u` | `hERG IC50` (`162 nM`) / `Cmax,u` | Dock `Kd` (`158.5–290.4 nM`) / `Cmax,u` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **10 mg PO fasted (low)** | `11 ng/mL` (`25.8 nM`) | `1.81–2.32 nM` | `0.38–0.49×` | `24.6–31.5×` | `69.8–89.5×` | `68.3–160.4×` |
| **10 mg PO (high / ~steady) or 20 mg tab** | `18.8–21 ng/mL` (`44.1–49.3 nM`) | `3.09–4.44 nM` | `0.20–0.28×` | **`12.8–18.4×` ⚠️** | `36.5–52.4×` | `35.7–94.0×` |
| **10 mg QID + ketoconazole (~3×)** | `~63 ng/mL` (`147.9 nM`) | `10.35–13.31 nM` | `0.07–0.09×` | **`4.3–5.5×` 🚨** | **`12.2–15.7×` 🚨** | `11.9–28.1×` |
| **Required for 50% NLRP3 dock occupancy** | **`750–1,767 ng/mL`** | **`158.5–290.4 nM`** | `0.003–0.006×` | **`0.20–0.36×` (LETHAL)** | **`0.56–1.02×` (LETHAL)** | `1.0×` |

*Redfern et al. 2003 (`PMID:12667944`): Category 2 (withdrawn for TdP) and Category 3 (measurable TdP incidence) drugs exhibit `hERG IC50 / ETPC_u` margins of `0.31–13×` and `0.03–35×`, respectively; provisional safe margin is **`≥30×`**. Domperidone breaches this threshold even at routine `10–20 mg` oral dosing.*

---

## 6. Clinical Safety, Cardiotoxicity & Regulatory Matrix

| Safety Domain | Findings & Quantitative Evidence | Severity |
| :--- | :--- | :--- |
| **hERG / APD / QTc** | Patch-clamp `IC50 = 57.0 nM` (`PMID:15640612`, ~100× more potent than metoclopramide `5.4 µM`) and `162 nM` (`PMID:11034933`; guinea pig APD `+27%` at `100 nM`, 250 ms CL). Human RCT (`PMID:21883386`): `10 mg QID` raised QTcF **`+4.20 ms`** (men) alone and **`+15.90 ms`** (95% CI `12.47–19.33`) with ketoconazole; modeled accurately via PBPK/QSP (`PMID:25116274`). | **FATAL / DISQUALIFYING** |
| **Ventricular Arrhythmia / SCD (Human Epi)** | Meta-analysis (6 studies, `PMID:26649742`): pooled `OR_adj = 1.70` (95% CI `1.47–1.97`, `I² = 0%`). Netherlands IPCI (`PMID:20925438`): unadj `OR = 3.72`; **`>30 mg/day` `OR_adj = 11.4` (`1.99–65.2`)**. Saskatchewan (`PMID:20652862`, `n = 83,212`): `OR_adj = 1.59` (`1.28–1.98`) vs non-use. UK CPRD (`PMID:26350642`, `n = 681,104`): case-crossover `OR = 3.17` (`1.72–5.83`). | **FATAL / DISQUALIFYING** |
| **Regulatory Actions** | **US FDA:** Never approved; cardiac arrhythmia/arrest/sudden death warnings; Import Alert 66-41 blocks importation/compounding. **EMA PRAC (2014 Art. 31):** Removed chronic dyspepsia/bloating indications; capped at `≤30 mg/day` for `≤7 days`; contraindicated in moderate/severe hepatic impairment, QTc prolongation, CHF, and CYP3A4 inhibitor/QT-drug co-use. **UK MHRA (2014):** POM-only. **Health Canada (2015):** Strict Rx advisory. | **DISQUALIFYING** |
| **Hepatotoxicity (DILI)** | Clinically apparent idiosyncratic DILI is rare; LiverTox classifies domperidone as category `X` (unapproved/unmarketed in US; sparse registry data). However, moderate/severe hepatic impairment is a **strict contraindication** due to impaired CYP3A4 clearance and spike in arrhythmic risk. | Low intrinsic / High PK-amplified risk |
| **Endocrine / Reproductive / CNS** | Pituitary D2R lies outside BBB → sustained **hyperprolactinemia** (galactorrhea, gynecomastia, hypogonadism, bone-loss risk with chronic use). Rare EPS unless P-gp compromised (`PMID:8647944`). | **Chronic-use barrier** |

---

## 7. Final Auditor Recommendation

**Do NOT advance `nlrp3_BROAD_01501` (domperidone) to MD simulation, analog procurement, or wet-lab NLRP3 screening.** Parent domperidone fails clinical safety for both chronic daily and intermittent pulse geroprotection, violates Redfern cardiac margins at standard therapeutic doses, and lacks both mechanistic rationale (D2R antagonism vs DRD1–cAMP–NLRP3 suppression) and BBB access. If the benzimidazolone motif is considered purely for *de novo* medicinal chemistry inspiration, the **entire basic piperidine-alkyl pharmacophore must be eliminated** (ablating hERG/D2R binding) and replaced with an acidic/polar `ARG578`/`ARG351`-engaging warhead benchmarked directly against MCC950 (`CHEMBL3183703`).