<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL1909289 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical PK & Translational Safety Audit: Xenazoic Acid (`CHEMBL1909289`) vs. 15-PGDH (`HPGD`)

**Verdict:** `PK_SAFETY_BLOCK`  
**Candidate:** Xenazoic acid (`CHEMBL1909289`; xenalamine, xenovis, `CV-58903`, `SKF-8318`, `NSC-43842`, `NSC-58991`, `NSC-59182`; CAS `1174-11-4`; UNII `KDU8VH09O8`; PubChem CID `239062`; InChIKey `BPOMPTVRBWXZBY-UHFFFAOYSA-N`)  
**SMILES:** `CCOC(Nc1ccc(C(=O)O)cc1)C(=O)c1ccc(-c2ccccc2)cc1` (`C23H21NO4`, MW `375.42 g/mol`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`, gene `HPGD`, `CHEMBL1293255`, UniProt `P15428`)  
**Computational Trigger:** Consensus docking score `-9.957 kcal/mol` (`LE_dock ≈ -0.356 kcal/mol/HA` across `28` heavy atoms; `md_verdict: null`)

---

## 1. Executive Decision

**Xenazoic acid (`CHEMBL1909289`) is hard-blocked (`PK_SAFETY_BLOCK`) from any repurposing or chronic longevity exploration targeting 15-PGDH.** Five independent lines of evidence converge:

1. **Historical market withdrawal for hepatotoxicity (1965):** ChEMBL flags `withdrawn_flag = true` with two withdrawal warnings (`warning_id 4105`, `EFO:0011052` hepatotoxicity; `warning_id 4379`, `EFO:0004228` drug-induced liver injury) in **France and Belgium (1965)** (`DOI:10.1177/009286150103500134`; WHO `CL12.pdf`), with secondary global withdrawal compilations also noting Venezuela.
2. **Maximum FDA DILIrank severity:** Assigned **`Most-Dili-Concern`** and **`DILI_severity_class = 8.0`** (maximum severity: withdrawn/fatal DILI) in FDA DILIrank (`PMID:26948801`, `CHEMBL4028802`/`CHEMBL4029349`/`CHEMBL4029350`), DILI-positive in FDA LTKB-BD/DILIps (`PMID:21624500`; `PMID:22194678`), and DILI-positive (`1`) in FDA DILIst (`PMID:31669330`).
3. **Human cholestatic hepatitis case series:** Direct clinical reports document cholestatic hepatitis attributed to xenalamine (`PMID:4953066`, *Arch Mal Appar Dig Mal Nutr* 1965; `PMID:5942143`, *Therapie* 1966), indexed as 2 acute hepatotoxicity references in Hepatox (`PMID:15646539`, `CHEMBL3137667`).
4. **Severe chemical/DILI structural liability:** The scaffold is an **α-ethoxy-α-amino ketone (*N,O*-acetal / hemiaminal ether)** derived from *p*-aminobenzoic acid (PABA), ethanol, and reactive **4-biphenylylglyoxal** (an electrophilic α-ketoaldehyde chemotype related to xenaldial), combining a reactive-metabolite/hydrolysis alert with high lipophilicity (`ALogP = 4.71`, `XLogP3 = 4.8`) and high historical daily dose (`1,000 mg/day`), placing it deep inside the Chen "Rule-of-Two" high-DILI-risk space (`dose ≥ 100 mg/day` AND `LogP ≥ 3`; `PMID:23258593`).
5. **Absent PK & absent target validation:** Zero modern human PK data (`%F`, `Cmax`, `AUC`, `t1/2`, `fu`, CYP/UGT), zero FDA/DailyMed labels, zero ClinicalTrials.gov records, and **zero experimental bioactivity measurements against human 15-PGDH (`CHEMBL1293255`)** in ChEMBL.

---

## 2. Regulatory Status & Literature Coverage

| Source / Database | Query / Identifier | Verified Result |
| :--- | :--- | :--- |
| **ChEMBL Molecule** | `CHEMBL1909289` | `max_phase = 4.0`, `withdrawn_flag = true`, `first_approval = null`, `oral/parenteral/topical = false`, `mechanism = Unknown` (`mec_id 6322`), `0` drug indications |
| **ChEMBL Warnings** | `warning_id 4105, 4379` | `Withdrawn` (1965, France; Belgium) — Hepatotoxicity / DILI (`DOI:10.1177/009286150103500134`; WHO `CL12.pdf`) |
| **ChEMBL Bioactivities** | `CHEMBL1909289` | `23` total records — **all hepatotoxicity/DILI annotations**; **`0` nM potency records**; **`0` assays vs. `CHEMBL1293255` (15-PGDH)** |
| **openFDA Drug Labels** | `xenazoic OR xenalamine` | `HTTP 404` (no US FDA-approved prescribing label) |
| **DailyMed SPLs** | `xenazoic` / `xenalamine` | `0` SPLs / `0` SPLs |
| **ClinicalTrials.gov v2** | `xenazoic OR xenalamine OR xenovis OR "CV-58903"` | `0` studies (no historical or active NCT entries) |
| **PubMed / EuropePMC** | Exact synonym search | `27–28` PubMed records (predominantly 1960–1966 antiviral & cholestasis reports); `42` EuropePMC hits (`0` modern PK studies) |

---

## 3. Clinical PK Parameter Table (Historical Observed vs. Unmeasured ADME)

No LC-MS/MS, radiolabeled mass-balance, intravenous-vs-oral `%F`, CYP/UGT reaction phenotyping, or human plasma protein binding (`fu`) studies exist for xenazoic acid in FDA/EMA archives or PubMed/EuropePMC.

| PK / Physicochemical Parameter | Verified Value | Evidence / Source |
| :--- | :--- | :--- |
| **Adult clinical oral dose** | **`250 mg` capsule PO QID (`1,000 mg/day`; `2,663.7 μmol/day`; ~`14.3 mg/kg/day` at 70 kg)** | Double-blind acute respiratory viral trial (`n=49` active vs `n=50` placebo; Drake & Sawchuk, 1963, *2nd Int. Symp. Chemotherapy*, Naples 1961, Karger) |
| **Single-dose molar equivalent** | `665.92 μmol` per `250 mg` capsule | Exact arithmetic: `250,000 μg / 375.42 g/mol` |
| **Pediatric historical note** | ~`50 mg/kg/day` PO (e.g., `1,000 mg/day` for 20 kg child) | Historical pediatric measles trial summaries (note: Cobban et al., *Br Med J* 1963, `PMID:14021836`, `PMCID:PMC2122666`, evaluated clinical antiviral efficacy; exact dosing regimen not in abstract) |
| **Oral bioavailability (`%F`)** | **NR (Not Reported)** | No IV reference or human absolute `%F` study published |
| **Food effect** | **NR** | No fed/fasted human PK study published |
| **Total `Cmax` (`Cmax,total`)** | **NR** | No human plasma concentration-time data digitized/published |
| **Plasma protein binding / `fu`** | **NR** *(mechanistic expectation: low `fu`, ≤0.05)* | Lipophilic carboxylic acid (`ALogP = 4.71`, `XLogP3 = 4.8`, anionic at pH 7.4 → predicted strong albumin binding; **unmeasured**) |
| **Unbound `Cmax` (`Cmax,u`)** | **NR** *(see Section 4 sensitivity bounds)* | Cannot be determined experimentally without `Cmax,total` and `fu` |
| **`AUC`, `t1/2`, `CL/F`, `Vd/F`** | **NR** | Predates modern clinical PK quantification |
| **Metabolism (CYP/UGT/hydrolysis)** | **NR (in vitro/in vivo phenotyping absent)** | **Structural liability:** labile *N,O*-acetal expected to undergo chemical/enzymatic cleavage to PABA + ethanol + **4-biphenylylglyoxal**; benzoic acid moiety is also a classic UGT acyl-glucuronide / glycine-conjugation handle (mechanistic expectation, not measured in ChEMBL) |
| **BBB / CNS penetration** | **NR (expected low passive)** | `MW 375.42`, `TPSA 75.63 Å²`, `HBD 2`, `HBA 4`, `RTB 8`, `ALogP 4.71`; carboxylic acid (`pKa` ~4–5) is predominantly ionized (`-COO⁻`) at pH 7.4, restricting passive BBB permeation absent active uptake (no CSF/brain measurements exist) |
| **Physicochemical profile** | `MW 375.42`, `ALogP 4.71`, `XLogP3 4.8`, `PSA 75.63 Å²`, `HBD 2`, `HBA 4`, `RTB 8`, `3` aromatic rings, `Ro5 viol. 0`, `QED 0.44` | ChEMBL `CHEMBL1909289` & PubChem CID `239062` |

---

## 4. Target-Engagement Math: `Cmax,u` vs. Assumed 15-PGDH `IC50` (Sensitivity Bounds Only)

> **Transparency Note:** Because experimental human `Cmax,total`, `%F`, `Vd`, and `fu` are all **NR**, the table below presents **explicit one-compartment upper-bound sensitivity calculations** for a single `250 mg` oral capsule (`D = 665.92 μmol`, ignoring absorption lag, first-pass extraction beyond `F`, and hydrolysis) using:
> `Cmax,total (μM) = (F × 665.92 μmol) / Vd (L)` and `Cmax,u (nM) = Cmax,total (μM) × fu × 1,000`.
> **These are theoretical bounding assumptions — NOT measured human PK.**

| Theoretical Scenario (`250 mg` PO = `665.92 μmol`) | `F` | `Vd` (L) | `fu` | `Cmax,total` (`μM` / `μg/mL`) | `Cmax,u = Cmax,total × fu` | `Cmax,u / 100 nM` | `Cmax,u / 1 μM` | `Cmax,u / 10 μM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Low exposure bound** | 0.20 | 70 | 0.005 | `1.90 μM` (`0.71`) | **`9.5 nM`** (`0.0095 μM`) | `0.10×` | `0.010×` | `0.0010×` |
| **Mid-conservative** | 0.50 | 35 | 0.010 | `9.51 μM` (`3.57`) | **`95.1 nM`** (`0.0951 μM`) | `0.95×` | `0.095×` | `0.0095×` |
| **Mid-high bound** | 0.50 | 20 | 0.020 | `16.65 μM` (`6.25`) | **`333.0 nM`** (`0.333 μM`) | `3.33×` | `0.333×` | `0.0333×` |
| **High exposure bound** | 0.80 | 15 | 0.050 | `35.52 μM` (`13.33`) | **`1,775.8 nM`** (`1.776 μM`) | `17.76×` | `1.776×` | `0.1776×` |

**Interpretation (Exposure vs. Potency & Safety):**
- **If `IC50 = 10 μM`:** Even the aggressive high-exposure bound (`F = 0.80`, `Vd = 15 L`, `fu = 0.05`) achieves only `0.18×` (`17.8%` of `IC50`) — pharmacologically inadequate at peak.
- **If `IC50 = 1 μM`:** Three of four scenarios fall far below `1×` (`0.010×–0.33×`); only the optimistic bound reaches `1.78×`.
- **If `IC50 = 100 nM`:** Unbound peak could theoretically span `0.10×–17.8×`, *assuming* the intact hemiaminal ether survives GI/hepatic cleavage — which is chemically doubtful.
- **Fundamental caveat:** Consensus docking (`-9.957 kcal/mol`) is **not** a calibrated `IC50`/`Ki`. For context, authentic 15-PGDH inhibitors operate at **sub-nanomolar to low-nanomolar potency** (e.g., SW033291 `Ki = 0.1 nM`, `IC50 ≈ 1.5 nM`, `PMID:26068857`; clinical candidate **MF-300** human biochemical `IC50 = 0.8 nM`, cellular PGE₂ `EC50 = 135 nM`, Epirium Bio), **>100×–1,000× more potent** than weak repurposing hits, minimizing required free exposure and daily dose burden.

---

## 5. Mechanistic Hepatotoxicity & Target-Level Safety Assessment

### 5.1 Xenazoic Acid Hepatotoxicity & Reactive-Metabolite Liability
- **Clinical phenotype:** Acute **cholestatic hepatitis** (`PMID:4953066`, `PMID:5942143`) leading to regulatory withdrawal in France and Belgium in 1965 (`DOI:10.1177/009286150103500134`; WHO `CL12.pdf`), with FDA DILIrank classifying xenazoic acid as **`Most-Dili-Concern` / Severity Class `8.0`** (`PMID:26948801`).
- **Chemical liability (SAR / Structural Alert):** The central `-NH-CH(OEt)-C(=O)-biphenyl` linkage is an **α-ethoxy-α-amino ketone (*N,O*-acetal)** formed with *p*-aminobenzoic acid and **4-biphenylylglyoxal** (structurally aligned with early biphenyl ketoaldehyde antivirals such as xenaldial; `PMID:13695413`, `PMID:13695416`). Hydrolytic or metabolic loss of ethanol/PABA can unmask a **reactive α-ketoaldehyde** capable of covalent adduction to hepatic/biliary amines and thiols (a canonical trigger of idiosyncratic cholestatic DILI and immune-mediated ductal injury). Notably, a carboxylic acid attached to a lipophilic biphenyl core also poses **acyl-glucuronide** formation potential and **high-dose/high-lipophilicity DILI burden** (`1,000 mg/day` × `ALogP 4.71`; `PMID:23258593`).
- **Additional preclinical note:** Historic high-dose rat hemopoiesis toxicity investigations exist (`PMID:13757930`, 1961), and modern literature only re-mentions xenazoic acid in *in silico* screening (e.g., Granzyme B docking, `PMID:31786094`), not validated clinical pharmacology.

### 5.2 On-Target Chronic 15-PGDH Caveat (Translation Context)
Even for **clean** 15-PGDH inhibitors, chronic systemic geroprotective dosing requires caution: **15-PGDH (`HPGD`) is an established tumor suppressor in colorectal/GI tissues**, where its loss elevates oncogenic `PGE2` signaling (`PMID:15542609`, `PMID:15563593`, `PMID:16885233`). Although short/intermittent or dose-optimized inhibition reverses age-related muscle weakness (`PMID:33303683`) and potentiates tissue regeneration (`PMID:26068857`), layering an **unvalidated, withdrawn Class-8 hepatotoxin** onto a target with long-term neoplastic risk considerations is doubly indefensible.

---

## 6. ClinicalTrials.gov Landscape (15-PGDH / Aging Indications)

| NCT ID | Title / Sponsor | Phase / Status | Indication & Relevance |
| :--- | :--- | :--- | :--- |
| **`NCT07921420`** | *MF-300 for Treatment of Age-Related Sarcopenia* (Epirium Bio Inc.) | Phase 2 / `NOT_YET_RECRUITING` | Oral selective 15-PGDH inhibitor (**MF-300** vs. placebo) in elderly sarcopenia; direct human benchmark replacing legacy/repurposing chemical matter |
| **`NCT07751263`** | *15-Hydroxyprostaglandin Dehydrogenase in Osteoarthritis and Ankylosing Spondylitis* | `NOT_YET_RECRUITING` | Observational/translational 15-PGDH profiling in joint aging/inflammation |
| **`NCT01465113`** | *Vitamin D Supplementation on 15-PGDH Expression in Barrett's Esophagus* | `COMPLETED` | Explores 15-PGDH induction (tumor-suppressive axis) in GI mucosa |
| *(Xenazoic acid)* | `0` studies matching `xenazoic`, `xenalamine`, `xenovis`, or `CV-58903` | — | **Zero registered modern clinical trials** |

---

## 7. Translational Recommendation

- **Deprioritize / Disqualify immediately (`PK_SAFETY_BLOCK`).** Do **not** advance xenazoic acid (`CHEMBL1909289`) into biochemical screening for therapeutic repurposing, *in vivo* aging studies, or human trials.
- **Root-cause note for pipeline curation:** Xenazoic acid enters `"Launched"` libraries via legacy 1960s European approvals (`max_phase = 4.0`) despite `withdrawn_flag = true` since 1965. OpenAgingLab triage filters should automatically flag or quarantine `withdrawn_flag == true`, `DILIrank == Most-Dili-Concern` (`severity_class >= 7`), and **hemiaminal ether / α-ketoaldehyde-releasing structural alerts** prior to docking or Tier-10 PK audits.
- **Preferred path for 15-PGDH (`HPGD`):** Benchmark directly against clean, non-reactive, nanomolar chemotypes (**SW033291**, `Ki = 0.1 nM`, `PMID:26068857`; **MF-300**, `IC50 = 0.8 nM`, `NCT07921420`) with verified human PK, low daily dose, hepatobiliary safety margins, and tissue-selective/intermittent dosing regimens that respect `HPGD` tumor-suppressor biology.

---

## 8. Verified References

- **ChEMBL:** `CHEMBL1909289` (`warning_id 4105, 4379`; `mec_id 6322`; `CHEMBL4029349`, `CHEMBL4029350`), `CHEMBL1293255` (UniProt `P15428`, `HPGD`).
- **Clinical Hepatotoxicity & Withdrawals:** `PMID:4953066` (Hecht et al., 1965); `PMID:5942143` (Herbeuval et al., 1966); `PMID:15646539` (Biour et al., 2004, `CHEMBL3137667`); `DOI:10.1177/009286150103500134` (Fung et al., 2001); WHO `CL12.pdf`; `PMID:26538999` (`PMCID:PMC4630471`, Lee et al., 2015).
- **FDA DILI Benchmarks & Rule-of-Two:** `PMID:21624500` (Chen et al., 2011, LTKB-BD); `PMID:22194678` (Liu et al., 2011, DILIps); `PMID:23258593` (Chen, Borlak & Tong, 2013, *Hepatology*); `PMID:26948801` (Chen et al., 2016, DILIrank); `PMID:31669330` (Thakkar et al., 2020, DILIst).
- **Historical Antiviral / Clinical Literature:** Drake & Sawchuk (1963, *2nd Int. Symp. Chemotherapy*, Naples 1961, Karger; `250 mg` QID adult trial); `PMID:14021836` (`PMCID:PMC2122666`, Cobban et al., *BMJ* 1963); `PMID:13695413`, `PMID:13695416` (Coraggio et al., 1960); `PMID:13757930` (La Paglia & Bosi, 1961); `PMID:31786094` (Ikram et al., 2020).
- **15-PGDH Biology & Clinical Benchmarks:** `PMID:26068857` (Zhang et al., *Science* 2015); `PMID:33303683` (Palla et al., *Science* 2021); `PMID:15542609` (Backlund et al., 2005); `PMID:15563593` (Yan et al., 2004); `PMID:16885233` (Myung et al., 2006); ClinicalTrials.gov `NCT07921420`, `NCT07751263`, `NCT01465113`.