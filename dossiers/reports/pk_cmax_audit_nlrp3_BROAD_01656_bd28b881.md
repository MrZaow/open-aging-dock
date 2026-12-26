<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01656 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacokinetics & Safety Audit: Eravacycline (`BROAD_01656`) vs. NLRP3

**Candidate ID:** `nlrp3_BROAD_01656` | **Target:** Human NLRP3 (`UniProt: Q96P20`, `CHEMBL1741208`, 1036 aa) | **Docking Score:** `-9.351 kcal/mol` (`md_verdict: null`) | **Verdict:** **`PK_SAFETY_BLOCK`**

> **Executive Summary:** Eravacycline (*Xerava*, TP-434, `CHEMBL1951095`) is an **IV-only**, last-resort fluorocycline antibiotic approved in 2018 solely for **4–14 day acute treatment of complicated intra-abdominal infections (cIAI)** (`NDA211109`). **No approved oral formulation exists**; the discontinued investigational oral tablet exhibited **`%F = 28%` (range 26–32%)** with a pronounced negative food effect and failed Phase 3 non-inferiority in cUTI (`NCT01978938`, IGNITE2). Steady-state unbound plasma exposure (`Cmax,u = 326.7–686.1 nM` from FDA label estimates; **`82.4 nM` directly measured by 2026 IV microdialysis**) is sub-micromolar, CNS/BBB penetration is poor (`TPSA = 193.73 Å²`, HBD = 6, P-gp substrate; clinical failure of IV CNS therapy), and **zero experimental NLRP3 `IC50`/`Ki` data exist** (PubMed count = 0; ChEMBL *Homo sapiens* assays = 0). Crucially, chronic systemic repurposing is **blocked by antibiotic stewardship/microbiome toxicity (CDAD, AMR selection), acute hypofibrinogenemia (22.6% cohort incidence; FAERS ROR 73.74), pancreatitis (ROR 20.34), lactic acidosis/mitochondrial toxicity (ROR 57.80), hypertransaminasemia (ROR 58.42), and nonclinical bone marrow hypocellularity, lymphoid atrophy, irreversible bone discoloration, and male reproductive toxicity.**

*(Secondary PK sub-classification if safety were hypothetically decoupled: IV-only `PK_PULSE_ONLY` at `IC50 <= 100 nM`, `PK_LOW_EXPOSURE` at `IC50 >= 1 uM`, and `PK_LOW_EXPOSURE` for oral or CNS/microglial NLRP3.)*

---

## 1. Compound & Regulatory Identity

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| Generic / Brand / Code | Eravacycline (*Xerava*; eravacycline dihydrochloride) / TP-434 | FDA `NDA211109`, openFDA |
| Identifiers | `CHEMBL1951095` \| UNII `WK1NMH89VJ` \| ATC `J01AA13` \| SPL `a4b188d4-f467-470c-ad7b-25ffbdd8862a` (v14, Nov 2026) | ChEMBL, DailyMed, openFDA |
| Formula / MW (freebase) | `C27H31FN4O8` / **`558.56 g/mol`** | `CHEMBL1951095` |
| InChIKey | `HLFSMUUOKPBTSM-ISIOAQNYSA-N` | `CHEMBL1951095` |
| Physicochemical Profile | `aLogP = 0.29`, **`TPSA = 193.73 Å²`**, `HBA = 10`, `HBD = 6`, `RTB = 5`, Ro5 violations = 2, QED = 0.22 | `CHEMBL1951095` |
| Approval / Route | First approved 2018 (US & EU, cIAI only; **not** cUTI or HAP/VAP in US). `oral: false`, `parenteral: true`. | FDA `NDA211109`, `CHEMBL1951095`, `PMID:41869808` |
| Boxed Warning | None (`black_box_warning: 0`; Warnings & Precautions Sections 5.1–5.7 apply) | FDA `NDA211109`, `CHEMBL1951095` |

*Regulatory verification note:* Prescribing label PK/safety parameters are drawn directly from FDA `NDA211109` (DailyMed SPL v14); EMA EPAR structured JSON was unavailable (HTTP 404), so EU approval status is cross-referenced solely via peer-reviewed literature (`PMID:41869808`). Note also that `PMID:42618637` inaccurately refers to HAP/VAP as an approved indication; FDA `NDA211109` restricts approval strictly to adult cIAI.

---

## 2. Dosing Regimens, Oral Bioavailability (`%F`), and Food Effect

- **Approved Clinical Regimen (`NDA211109` §2.1–2.3):** **1 mg/kg IV** (actual body weight) infused over ~60 min **q12h** for **4–14 days**. Severe hepatic impairment (Child-Pugh C): `1 mg/kg q12h` Day 1, then `1 mg/kg q24h` Day 2+. Strong CYP3A inducer co-administration: increase to `1.5 mg/kg IV q12h`. No adjustment for mild/moderate hepatic impairment (Child-Pugh A/B) or ESRD.
- **Discontinued Oral Formulation & `%F`:** Tetraphase evaluated oral TP-434 step-down therapy (`200 mg PO q12h` after >=3 IV doses of `1.5 mg/kg q24h`) vs. levofloxacin (`750 mg IV->PO q24h`) in Phase 3 cUTI **IGNITE2 (`NCT01978938`, n=908)**. Estimated oral bioavailability is **`%F = 28%` (range 26–32%)** (`PMID:26863149`, `PMID:41575374`), consistent with poor passive permeability (`TPSA 193.73 Å²`, 6 HBD, MW 558.56 Da) and P-gp efflux.
- **Food Effect:** A **pronounced negative food effect** further reduced oral absorption and urinary exposure in IGNITE2 (`PMID:41575374`). Fasted dosing improved day-7 exposure (AUC0-24h reached 65% of Day 1 values), but IGNITE2 missed its `-10%` non-inferiority margin (micro-ITT responder difference **`-6.5%`, 95% CI `-14.1%` to `+1.2%`**; 180/280 vs. 202/293; `NCT01978938`). IGNITE3 (`NCT03032510`, n=1,205, cUTI vs. ertapenem) also failed.

---

## 3. Human Pharmacokinetics, ADME, and Tissue/BBB Distribution

| PK Parameter | Value (Verified) | Regimen / Population | Source |
| :--- | :--- | :--- | :--- |
| **`%F` (oral)** | **28% (range 26–32%)**; marked negative food effect | Single oral / IGNITE2 PK (no marketed PO product) | `PMID:26863149`, `PMID:41575374` |
| **`Cmax,total` (IV, Day 1)** | **2,125 ng/mL** (CV 15%; `3,804 nM` / `3.80 uM`) | `1 mg/kg IV` 60-min infusion, healthy adults | FDA `NDA211109` §12.3, `PMID:30150464` |
| **`Cmax,total` (IV, Day 10 ss)** | **1,825 ng/mL** (CV 16%; `3,267 nM` / `3.27 uM`) | `1 mg/kg IV q12h` × 10 d (~45% accumulation; ss day 5–7) | FDA `NDA211109` §12.3, `PMID:30150464` |
| **`Cmax,total` (PO, 200 mg SD)** | **230 ± 40 ng/mL** (`411.8 nM` / `0.412 uM`) | Single `200 mg PO` dose (`AUC0-inf = 3.34 ± 1.11 mg·h/L`) | `PMID:26863149` |
| **`Cmax,total` (IV, 2026 MD)** | **1,143 ± 202 ng/mL** (`2,046 nM` / `2.05 uM`) | Single `1 mg/kg IV` 60-min, healthy (n=10; `Tmax 0.95 h`) | `PMID:43062011` (`DOI:10.1093/jac/dkag397`) |
| **`fCmax` (measured unbound)** | **46 ± 13 ng/mL** (**`82.4 nM` / `0.082 uM`**) | Direct IV microdialysis (`fAUC0-12 = 0.251 mg/L·h`, implied `fu = 0.090`)* | `PMID:43062011` |
| **`AUC0-12,total`** | D1: **4,305** (CV 14%) \| D10 ss: **6,309 ng·h/mL** (CV 15%) | `1 mg/kg IV q12h`, healthy (`Cave,ss = 525.8 ng/mL`, `941 nM`) | FDA `NDA211109` §12.3, `PMID:30150464` |
| **Plasma Protein Binding** | **79–90% bound** (concentration-dependent, 100–10,000 ng/mL) | Human plasma → **`fu = 0.10–0.21`** (Connors D4 `fu = 0.169`†) | FDA `NDA211109` §12.3, `PMID:24468780` |
| **`Vd,ss`** | **~321 L** (~4.2 L/kg; mass-balance study: 217 L) | Extensive extravascular tissue partitioning | FDA `NDA211109`, `PMID:26863149`, `PMID:30559132` |
| **Elimination `t1/2` / `CL`** | **20 h** mean (FDA); **38.7 h** D10 terminal (CV 32.4%; popPK 48 h) \| `CL = 0.16 L/h/kg` (13.5 L/h) | Multi-exponential IV PK; dose-proportional 1–3 mg/kg SD | FDA `NDA211109`, `PMID:30150464`, `PMID:26863149` |
| **Metabolism & Excretion** | **CYP3A4- and FMO-mediated oxidation**; `[14C]` 60 mg IV: **34% urine** (20% unchanged), **47% feces** (17% unchanged) + metabolites | Hepatic/biliary predominant; minimal renal sensitivity | FDA `NDA211109` §12.3, `PMID:30559132` |
| **Transporters & DDIs** | Substrate: **P-gp, OATP1B1, OATP1B3** (not BCRP/OAT/OCT/MATE). Not CYP/transporter inhibitor or CYP inducer. Rifampin: `-35%` AUC, `+54%` CL. Itraconazole: `+5%` Cmax, `+32%` AUC0-t. | Clinical DDI + in vitro | FDA `NDA211109` §12.3, `PMID:30559132` |
| **Special Populations** | Age 18–86 yr: no clinically relevant PK shift. ESRD: Cmax `+8.8%`, AUC `-4.0%`. Hepatic AUC0-inf: mild `+22.9%`, mod `+37.9%`, **severe `+110.3%`**. QTc (`NCT01941446`, 1.5 mg/kg): negative. | FDA label + Phase 1 (`NCT02135302`, `NCT02135276`) | FDA `NDA211109` §8.5–8.7, §12.2–12.3 |
| **Soft Tissue & Lung PK** | Subcutis `fAUC/fplasma = 0.810` (`fCmax 59.1 nM`); Muscle **`1.553`** (`fCmax 84.1 nM`); ELF/free plasma **`6.44×`** (popPK `8.26×`); **AM `51.63×`** | Healthy microdialysis (`PMID:43062011`); BAL (`PMID:24468780`, `PMID:39878492`) | `PMID:43062011`, `PMID:24468780`, `PMID:39878492` |
| **Critically Ill PK** | CRAB 73-yr case (69 mg q12h): `Cmax 564 ng/mL` (`1.01 uM`), `AUC0-24,ss 6.42 mg·h/L`. HAP/VAP (n=16): `AUC0-12 2.35`, reported `fAUC 1.48 ug·h/mL`‡, ELF/fplasma `4.0×`. | Real-world ICU studies | `PMID:42956907`, `PMID:42580605` |
| **BBB / CNS Penetration** | **Poor BBB penetration**; IV failed intracranial CRAB, necessitating intrathecal salvage (2->5 mg/d). Rabbit CNS order: cerebrum > aqueous humor > CSF > choroid > vitreous. | Human case + NZW rabbit biodistribution + P-gp/TPSA | `PMID:42266956`, `PMID:29941646`, FDA §12.3 |

*Analytical notes:* \*Microdialysis blunts immediate post-infusion peak concentrations (`Tmax` shifted to 2.90 h vs. 0.95 h total plasma), though `fAUC0-12 / AUC0-12 = 0.090` tightly matches upper FDA binding (~90%). †Connors 2014 (`PMID:24468780`) measured Day 4 `AUC0-12 = 4.56 ± 0.94` and `fAUC0-12 = 0.77 ± 0.14 ug·h/mL` (`fu = 0.169`). ‡`PMID:42580605` implies `fu = 0.63`, strongly discordant with FDA 79–90% binding and microdialysis; likely reflects severe hypoalbuminemia in ICU sepsis or methodological reporting anomaly and should not replace healthy-volunteer `fu`.

---

## 4. Free-Concentration Target Engagement Math (`Cmax,u = Cmax,total × fu`)

Using verified freebase **`MW = 558.56 g/mol`** (`nM = [ng/mL] / 558.56 × 1000`):

| Scenario | `Cmax,total` | `fu` | `Cmax,u` (ng/mL) | **`Cmax,u` (nM / uM)** | `/ 100 nM` | `/ 1 uM` | `/ 10 uM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **FDA D1 IV** `1 mg/kg` | 2,125 ng/mL (3,804 nM) | 0.10–0.21 | 212.5–446.3 | **380.4–798.9 nM** (0.38–0.80 uM) | 3.80–7.99× | 0.38–0.80× | 0.038–0.080× |
| **FDA D1 IV** (Connors `fu`) | 2,125 ng/mL | 0.169 | 359.1 | **642.9 nM** (0.643 uM) | 6.43× | 0.64× | 0.064× |
| **FDA D10 IV ss** `1 mg/kg q12h` | 1,825 ng/mL (3,267 nM) | 0.10–0.21 | 182.5–383.3 | **326.7–686.1 nM** (0.33–0.69 uM) | 3.27–6.86× | 0.33–0.69× | 0.033–0.069× |
| **FDA D10 IV `Cave,ss`** | 525.8 ng/mL (941 nM) | 0.10–0.21 | 52.6–110.4 | **94.1–197.7 nM** (0.094–0.198 uM) | 0.94–1.98× | 0.09–0.20× | 0.009–0.020× |
| **2026 IV Microdialysis** (meas.) | 1,143 ng/mL (2,046 nM) | ~0.090* | 46.0 (meas.) | **82.4 nM** (0.082 uM) | **0.82×** | **0.082×** | **0.008×** |
| **Discontinued PO `200 mg` SD** | 230 ng/mL (412 nM) | 0.10–0.21 | 23.0–48.3 | **41.2–86.5 nM** (0.041–0.086 uM) | **0.41–0.86×** | **0.041–0.086×** | **0.004–0.009×** |
| **IV `1.5 mg/kg`** (CYP3A ind., scaled) | 3,188 ng/mL (5,707 nM) | 0.10–0.21 | 318.8–669.4 | **570.7–1,198 nM** (0.57–1.20 uM) | 5.71–11.98× | 0.57–1.20× | 0.057–0.120× |

**Interpretation vs. NLRP3 (`Q96P20`):**
1. **No experimental potency exists:** PubMed `eravacycline AND NLRP3` = **0 hits**; ChEMBL `CHEMBL1951095` has **0 *Homo sapiens* bioassays** (all 66 records are antibacterial/ADMET/rat). By contrast, validated NLRP3 inhibitor MCC950/CRID3 (`CHEMBL3183703`) shows **`IC50 = 5.0–8.1 nM`** on `CHEMBL1741208`.
2. **Free plasma coverage fails at `>=1 uM`:** Unbound peak exposure on standard IV `1 mg/kg q12h` fails to sustain 1 uM coverage (0.33–0.69× by label estimate; 0.082× by direct microdialysis), and discontinued oral `200 mg` fails even at `100 nM` (0.41–0.86×; `Cave,ss` IV = 94–198 nM).
3. **Intracellular macrophage caveat:** Alveolar macrophages (AM) accumulate **total** eravacycline to **`8.25 ug/mL` (14.8 uM)** at 2 h and **`1.42 ug/mL` (2.54 uM)** at 12 h (`AM/fplasma = 51.63×`, `PMID:24468780`). Because NLRP3 operates intracellularly in myeloid cells (cytosol/ER/Golgi/mitochondrion, `Q96P20`), high cellular uptake is mechanistically notable—yet amphiphilic/basic tetracyclines undergo substantial **lysosomal, mitochondrial, and membrane sequestration**, so total AM concentration markedly overestimates free cytosolic concentration engaging NLRP3's NACHT domain.
4. **Confounded anti-inflammatory literature:** Mouse CR-hvKP pneumonia data show lower serum IL-6, **IL-1beta**, MCP-1 and lung STAT1/p-STAT1 (`PMID:41728941`), which is confounded by bacterial clearance rather than direct NLRP3 inhibition. Other repurposing studies report ex vivo AIGA–IFN-gamma PPI disruption (`PMID:42031327`), mitochondrial respiration suppression in thyroid cancer (`PMID:42068240`), and PDAC xenograft POLK/mutant p53 downregulation (`PMID:42418827`).

---

## 5. Safety, Toxicology & Chronic Aging-Repurposing Liabilities

- **Antibiotic Stewardship & Microbiome Toxicity (Critical Blocker):** Last-resort MDR Gram-negative fluorocycline (`NDA211109` §1.2, §5.4, §5.6, §5.7). Chronic administration risks *Clostridioides difficile*-associated diarrhea (CDAD), fungal overgrowth, gut microbiome perturbation (`PMID:42989114`), and selection of resistance against CRE/CRAB reserve therapy.
- **Clinical Trial AEs (Phase 3 cIAI, n=520 vs. 517; §6.1):** Infusion-site reactions **7.7%** (vs. 1.9%), nausea **6.5%** (vs. 0.6%), vomiting **3.7%** (vs. 2.5%), diarrhea 2.3%, hypotension 1.3%, wound dehiscence 1.3%; discontinuation **2.1% (11/520)**. Serious `<1%` events: acute pancreatitis, pancreatic necrosis, ALT/GGT/amylase/lipase elevations, prolonged APTT, neutropenia, decreased WBC, hypocalcemia.
- **2026 Real-World Pharmacovigilance & Cohort Signals:**
  - **FAERS (`PMID:42618637`, n=158 suspect cases, 67.1% serious, 86.7% off-label):** Disproportionality signals for **decreased blood fibrinogen (`ROR 73.742`, 95% CI 42.954–126.598; n=16)**, **lactic acidosis (`ROR 57.803`; n=11)**, **hypertransaminasemia (`ROR 58.417`; n=10)**, and **pancreatitis (`ROR 20.338`; n=8)**. *(By contrast, FAERS showed 0 intracranial hypertension/pseudotumor cerebri reports vs. tetracycline ROR 79.29 and minocycline ROR 59.53; `PMID:41140025`.)*
  - **Retrospective Cohort (`PMID:43043403`):** **Hypofibrinogenemia (`<2.0 g/L`) in 7/31 (22.6%)** patients treated >=72 h (median onset 4 days, nadir 8 days), accompanied by D-dimer rise and thrombocytopenia.
- **Mitotoxicity & Nonclinical Chronic Toxicity (§13.1–13.2):** Impairs mitochondrial respiration (`PMID:42068240`), consistent with mitoribosomal inhibition underlying lactic acidosis. Repeat-dose animal studies (rats, dogs, monkeys) show **lymphoid depletion/atrophy** (nodes, spleen, thymus), **bone marrow hypocellularity / pancytopenia**, GI toxicity, **irreversible bone discoloration** (13-wk rat/monkey), and **reversible impaired male fertility/spermatogenesis** (NOAEL ~0.65 mg/kg/day ≈ 1.5× clinical AUC). Carcinogenicity studies have **not** been conducted (structurally related oxytetracycline/minocycline were oncogenic in rats). Tetracycline class warnings include tooth discoloration/enamel hypoplasia and bone growth inhibition (<8 yr, pregnancy).

---

## 6. ClinicalTrials.gov Landscape (22 Studies; `eravacycline` / `TP-434`)

All 22 registered studies target **bacterial infections, PK, or safety**—**0 trials address aging, longevity, senescence, frailty, inflammaging, or NLRP3/autoinflammatory diseases.** Key trials: `NCT01844856` (IGNITE1, Ph3 cIAI, n=541, completed), `NCT02784704` (IGNITE4, Ph3 cIAI, n=500, completed), **`NCT01978938`** (IGNITE2, Ph3 IV->PO cUTI, n=908, completed—missed `-10%` NI margin), `NCT03032510` (IGNITE3, Ph3 cUTI, n=1,205, completed), `NCT01265784` (Ph2 cIAI), `NCT01989949` (Ph1 BAL PK, n=20), `NCT01941446` (Ph1 tQT, n=54; note FDA label cites 60 subjects), `NCT02135302` (Ph1 hepatic PK, n=24), `NCT02135276` (Ph1 ESRD PK, n=12), `NCT03696550` (Ph1 IV PK), `NCT05537896` (Ph2 neutropenic prophylaxis, recruiting), `NCT06794541` (Ph2 pediatric cIAI, recruiting), `NCT06440304`/`NCT07004049` (Ph4 CRAB/MDR GNB, recruiting), and `NCT06223100` (MDRO in immunocompromised hosts).

---

## 7. Verdict & Translational Recommendation

**Verdict: `PK_SAFETY_BLOCK`**

Eravacycline is **unsuitable for repurposing as a chronic or geroprotective NLRP3 inhibitor**: (1) **IV-only** clinical supply with failed, poorly bioavailable oral development (`%F = 28%`, negative food effect); (2) **sub-micromolar unbound systemic exposure** (`82.4 nM` microdialysis `fCmax`; `327–686 nM` label ss estimate) and **poor BBB penetration**, insufficient for `>=1 uM` or CNS NLRP3 engagement; and (3) **prohibitive safety/stewardship barriers** for long-term dosing (reserve MDR antibiotic/AMR/CDAD, 22.6% hypofibrinogenemia, pancreatitis, lactic acidosis/mitotoxicity, hypertransaminasemia, marrow/lymphoid depletion, and reproductive/bone toxicity). **Recommendation:** Deprioritize eravacycline; retain only as a structural hypothesis if redesigned into a **non-antibiotic, non-mitotoxic, orally bioavailable, CNS-penetrant** scaffold with experimentally confirmed nanomolar NLRP3 inhibition (benchmarked against `CHEMBL3183703`).

**Key Verified References:** FDA `NDA211109` (Xerava SPL v14); `CHEMBL1951095`, `CHEMBL1741208`, `CHEMBL3183703`; `UniProt:Q96P20`; `PMID:26863149` (`DOI:10.1007/s40265-016-0545-8`); `PMID:30150464` (`DOI:10.1128/AAC.01174-18`); `PMID:30559132` (`DOI:10.1128/AAC.01810-18`); `PMID:24468780` (`DOI:10.1128/AAC.02036-13`); `PMID:43062011` (`DOI:10.1093/jac/dkag397`); `PMID:42580605` (`DOI:10.1016/j.ijantimicag.2026.107960`); `PMID:42956907` (`DOI:10.1016/j.ijantimicag.2026.108056`); `PMID:39878492` (`DOI:10.1128/aac.01065-24`); `PMID:42266956` (`DOI:10.3389/fmed.2026.1829527`); `PMID:29941646` (`DOI:10.1128/AAC.00275-18`); `PMID:42618637` (`DOI:10.1007/s00210-026-05811-x`); `PMID:43043403`; `PMID:41140025` (`DOI:10.1093/jac/dkaf395`); `PMID:41575374`; `PMID:41728941` (`DOI:10.1128/aac.01237-25`); `PMID:42031327` (`DOI:10.1016/j.trsl.2026.04.006`); `PMID:42068240` (`DOI:10.1002/ijc.70526`); `PMID:42418827` (`DOI:10.1093/bib/bbag353`); `PMID:43129700` (`DOI:10.2147/DDDT.S641108`); `PMID:42989114`; `PMID:41869808`.