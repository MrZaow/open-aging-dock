<!-- task_key=pk_cmax_audit:nlrp3_OTCC_5351516 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics & Target Exposure Audit: Ergosterol Peroxide (`nlrp3_OTCC_5351516`)

## 1. Candidate & Target Overview
* **Candidate:** Ergosterol peroxide (`OTCC_5351516`, PubChem CID `5351516`, CAS `2061-64-5`, ChEMBL `CHEMBL434750`)
* **Physicochemical Profile:** MW `428.66 Da` (`C28H44O3`), `XLogP = 6.7` (`ALogP = 6.47`), `TPSA = 38.69 Å²`, HBD `1`, HBA `3`, rotatable bonds `4`, 1 Lipinski Ro5 violation, QED `0.41` (PubChem / `CHEMBL434750`).
* **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`), docking consensus score `-9.526 kcal/mol`, `md_verdict = null`, Development Phase: `OTC/Nutra` (`ChEMBL MaxPhase = None`).
* **Verdict:** **`PK_LOW_EXPOSURE`**

---

## 2. Human Dosing, Oral Bioavailability (`%F`), and Regulatory / Clinical Trial Status
* **FDA / EMA Labels:** None. Ergosterol peroxide is an unapproved fungal/mushroom-derived sterol endoperoxide (`ChEMBL MaxPhase: None`).
* **ClinicalTrials.gov Audit:** **0 registered trials** (`totalCount = 0` on ClinicalTrials.gov v2 API for `"ergosterol peroxide"`). No aging or age-related human trials exist.
* **Human Oral Dose & `%F`:** **Not established.** Because no human PK or dose-escalation trial has been conducted, neither a standardized OTC/clinical oral dose nor absolute human oral bioavailability (`%F`) exists (`PMID:42196178` / `PMCID:PMC13207146`; `PMID:43027492` / `PMCID:PMC13762866`).
* **Absorption Barriers:** Unformulated ergosterol peroxide exhibits very poor aqueous solubility (predicted `~2.0 × 10^-5 g/L` in FooDB; `XLogP = 6.7`) and dissolution-limited oral bioavailability (`PMID:39246459`, `PMID:43093752`, `PMID:39106712`), prompting ongoing preclinical efforts using sulfate/TPP+ prodrugs and phosphatidylcholine nanoformulations.

---

## 3. Preclinical ADME, Plasma `Cmax`, Protein Binding (`fu`), Half-Life, and BBB Penetration
Quantitative human PK parameters (`Cmax,total`, `Cmax,unbound`, `AUC`, human `t1/2`) are absent from peer-reviewed literature. The best available translational ADME characterization comes from `PMID:39246459` (`PMCID:PMC11375702`, 2024):

| Parameter | Value / Finding | Species / System | Source |
| :--- | :--- | :--- | :--- |
| **Human `Cmax` (Total & Unbound)** | **Not established** (no human PK study) | Human | `PMID:42196178` |
| **Oral Bioavailability (`%F`)** | **Unquantified / Poor** (solubility-limited, `~2.0 × 10^-5 g/L`) | Human / Preclinical | `PMID:42196178`, `PMID:43093752` |
| **Plasma Protein Binding (`fu`)** | **72% bound (`fu = 0.28`)** human; **86% bound (`fu = 0.14`)** mouse | Human & Mouse plasma | `PMID:39246459` |
| **Hepatic Microsomal `t1/2`** | **2.74 h** (human); **5.63 h** (mouse) | Liver microsomes | `PMID:39246459` |
| **Plasma Stability** | Stable (`> 48 h` in plasma stability series) | In vitro plasma | `PMID:39246459` |
| **In Vivo Clearance** | Rapid in vivo clearance / poor tissue accumulation for free EP | Murine xenograft models | `PMID:43093752` |
| **BBB Penetration (`Kp,uu`)** | **Not measured** (no brain/plasma partitioning data; high `XLogP 6.7` favors non-specific lipid sequestration despite `TPSA 38.69 Å²`) | Uncharacterized | `CHEMBL434750`, PubChem |

*(Note: Precursor ergosterol [`CHEMBL1232562`] shows rat oral `Cmax ≈ 2.27 µg/mL` and `t1/2 ≈ 5.9 h`, which cannot be extrapolated to the endoperoxide derivative.)*

---

## 4. Exposure vs. Target Potency (NLRP3) & Safety Comparison
* **Direct NLRP3 Biochemical `IC50`:** **None established.** `CHEMBL434750` (67 bioactivity records) contains zero NLRP3 biochemical or inflammasome assays.
* **Functional NLRP3 / Anti-inflammatory Cellular Potency:**
  * `PMID:30560887` (`PMCID:PMC6298985`) showed that ergosterol peroxide attenuates LPS/ATP-induced NLRP3 inflammasome activity and downregulates NF-κB/AKT1/mTOR in A549 cells, without reporting an isolated NLRP3 `IC50`.
  * Macrophage/microglial anti-inflammatory potencies in `CHEMBL434750` are mid-micromolar: mouse BV2 microglial LPS-induced NO/iNOS inhibition `IC50 = 6,300 nM` (`6.3 µM`), and PMN NOX inhibition `IC50 = 20,300 nM` (`20.3 µM`).
  * Broader cellular anti-inflammatory and antiproliferative assays operate at `6–50+ µM` (e.g., `~17.3 µM` in MDA-MB-231 inferred from 5.4-fold lower potency vs. derivative 3g at `3.20 µM`, `PMID:39339370`; `31.1 µM` [`13.33 µg/mL`] in SW480, `PMID:41513918`; `18.7–84.6 µM` in ChEMBL tumor lines).
* **Safety / MTD:** Well tolerated in mice up to `MTD > 500 mg/kg` with normal plasma chemistry/histopathology and no hiPSC-cardiomyocyte or hepatic toxicity (`PMID:39246459`, `PMID:40429733`). Safety is not the primary block, though EP exhibits pleiotropic ROS/mitochondrial pharmacology (`NF-κB`, `MAPK`, `hNTCP` via `PMID:38154274`).

---

## 5. Audit Conclusion
Ergosterol peroxide lacks any human clinical PK data (`0` ClinicalTrials.gov entries, no FDA/EMA label), suffers from extreme aqueous insolubility (`XLogP = 6.7`, `~2.0 × 10^-5 g/L`) and unquantified low oral `%F`, and has no established human total or unbound `Cmax` or BBB `Kp,uu`. Even factoring in moderate human plasma free fraction (`fu = 0.28`), passive oral/OTC exposure is far below the `6.3–50 µM` unbound concentrations required for functional anti-inflammatory / NLRP3-pathway activity in cells, and no direct NLRP3 biochemical `IC50` exists.

**Final Verdict:** **`PK_LOW_EXPOSURE`**