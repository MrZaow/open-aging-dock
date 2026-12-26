<!-- task_key=pk_cmax_audit:ephx2_CHEMBL1200412 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Nandrolone Phenpropionate (`CHEMBL1200412`) vs. Soluble Epoxide Hydrolase (`EPHX2`)

## 1. Verdict: `PK_SAFETY_BLOCK`

**Nandrolone phenpropionate (NPP; historical brand Durabolin)** is blocked from chronic aging/geroprotective repurposing targeting soluble epoxide hydrolase (`EPHX2`) on **both safety/regulatory and pharmacokinetic grounds**:
1. **Severe Safety & Regulatory Block:** It is a **Schedule III controlled anabolic-androgenic steroid (AAS)** (historically FDA NDA 011891, now **discontinued in the US**) carrying **FDA class Black-Box/Severe Warnings** for **peliosis hepatis**, **hepatic tumors**, and **atherogenic dyslipidemia / cardiovascular toxicity**, alongside profound HPG-axis suppression and irreversible virilization in women.
2. **Prodrug Cleavage & Negligible Oral Exposure:** Oral bioavailability is negligible (**`%F < 3%`**; ~0.3–2.9% in preclinical models due to first-pass hepatic metabolism), requiring **intramuscular (IM) oil-depot** dosing. Moreover, NPP is a **C17β-phenylpropionate ester prodrug** rapidly hydrolyzed by esterases into **free nandrolone** (`MW 274.40 g/mol`)—meaning the intact ester docked to `EPHX2` (`-11.304 kcal/mol`) does not persist meaningfully in human plasma.

---

## 2. Dosing Regimen, Route & Oral Bioavailability (`%F`)

| Parameter | Value / Clinical Evidence | Source |
| :--- | :--- | :--- |
| **Approved Route** | **Intramuscular (IM) oil injection only** (no oral formulation) | Drugs@FDA (NDA 011891, discontinued) |
| **Historical Clinical Dose** | **25–50 mg IM once weekly** (up to 100 mg IM in PK trials; 3–5 d action) | Historical Durabolin labeling; Minto et al. 1997 (`PMID:9103484`) |
| **Oral Bioavailability (`%F`)** | **Negligible (`<3%`; ~0.3–2.9%)** due to GI & first-pass hepatic metabolism | Preclinical/clinical nandrolone ester PK |
| **Depot vs. Free Half-Life** | IM depot terminal `t1/2` **~2.7 days**; free plasma nandrolone `t1/2` **<4.3 hours** | Minto et al. 1997 (`PMID:9103484`) |

---

## 3. Human Plasma $C_{\max}$ (Total & Unbound), Protein Binding & BBB Penetration

* **Total Plasma $C_{\max}$ (Free Nandrolone after IM Dosing):**
  * In healthy men given IM nandrolone decanoate (`PMID:15713722`, Bagchus et al. 2005), mean serum nandrolone $C_{\max}$ was **2.14 ng/mL (~7.8 nM)** at 50 mg IM, **4.26 ng/mL (~15.5 nM)** at 100 mg IM, and **5.16 ng/mL (~18.8 nM)** at 150 mg IM ($T_{\max}$ 30–72 h).
  * In **Minto et al. 1997 (`PMID:9103484`)**, **100 mg IM nandrolone phenylpropionate** achieved a **significantly higher and earlier peak** ($T_{\max}$ ~24–48 h) than 100 mg IM decanoate, corresponding to total plasma nandrolone $C_{\max}$ in the **~15–40 nM** range.
  * **Oral Exposure:** With `%F < 3%`, oral administration yields **<1 nM total** and **<0.05 nM unbound** exposure.
* **Protein Binding (`fu`) & Unbound $C_{\max}$:**
  * Nandrolone exhibits low affinity for SHBG (**~5% of testosterone's SHBG affinity**) and binds predominantly to **serum albumin**; total plasma protein binding of AAS is **>95%** (`fu ~ 0.01–0.05`).
  * Applying `fu ≈ 0.01–0.05` to IM total $C_{\max}$ (~15–40 nM) yields an **unbound free nandrolone $C_{\max}$ of ~0.2–2.0 nM**—and **near-zero intact phenylpropionate ester** due to rapid systemic esterase cleavage.
* **BBB Penetration:**
  * Unbound free nandrolone (MW 274.40 Da, lipophilic steroid) **readily crosses the blood-brain barrier (BBB)** via passive diffusion and engages CNS androgen receptors.

---

## 4. Target Potency Comparison (`EPHX2`), ChEMBL & ClinicalTrials.gov

* **In Silico vs. Unbound Exposure:** Consensus docking/MD (`-11.304 kcal/mol`, `STABLE_BINDER`) corresponds nominally to ~5–10 nM apparent affinity if taken literally, which likely relies on the lipophilic phenylpropionate ester tail occupying the hydrophobic `EPHX2` tunnel. Because **esterase cleavage removes the phenylpropionate moiety in vivo**, intact prodrug exposure is far below plausible target engagement, and even free nandrolone unbound $C_{\max}$ (~0.2–2.0 nM IM) sits at or below low-nM potency.
* **ChEMBL Bioactivity (`CHEMBL1200412`):** 9 total nM records (0 on `EPHX2`): `707.9 nM` potency on Galactocerebrosidase (`CHEMBL3713095`) and `1,995–39,820 nM` AC50 on unchecked assays (`CHEMBL612545`).
* **ClinicalTrials.gov:** 5 registered trials for nandrolone/AAS—none testing nandrolone phenylpropionate or `EPHX2` inhibition. Notably, **`NCT02055456`** (*Nandrolone Decanoate in the Treatment of Telomeropathies*, Phase 1/2, COMPLETED) explored telomere/aging-adjacent marrow failure, while **`NCT00000854`** (HIV wasting) and **`NCT00250536`** (hemodialysis) evaluated anabolic rescue in severe catabolic disease rather than chronic preventive aging.

---

## 5. Safety & Repurposing Liabilities

* **FDA Class Warnings:** **Peliosis hepatis** (risk of fatal intra-abdominal hemorrhage/liver failure), **hepatic adenomas/carcinomas**, and **severe HDL suppression / LDL elevation** increasing premature atherosclerotic and cardiomyopathic risk.
* **Endocrine & Regulatory Blocks:** Marked **LH/FSH & endogenous testosterone suppression**, **irreversible virilization** in females, warfarin potentiation, **Schedule III** abuse potential, and **US discontinuation** preclude chronic geroprotective repurposing when selective, non-steroidal oral sEH (`EPHX2`) inhibitors exist.