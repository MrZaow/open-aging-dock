# Tier 1 Primary Audit: OXABOLONE CIPIONATE (`CHEMBL2105318`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` longevity regimens)

---

## 1. Compound Identity, Regulatory Status & Commercial Availability
* **Name / Synonyms:** Oxabolone cipionate (oxabolone cypionate, 4-hydroxy-19-nortestosterone 17β-cyclopentanepropionate, FI 5852; historical European brands *Steranabol Depo*, *Steranabol Ritardo*, *Esterbol Depo*)
* **Identifiers:** `CHEMBL2105318` (`max_phase: 2.0`, `withdrawn_flag: false`), PubChem `CID 68952`, CAS `1254-35-9`, ATC `A14AB03` (anabolic steroids for systemic use), UNII `5RXY50Q01N`
* **Physicochemical Profile:** Formula `C26H38O4`, MW `414.59 g/mol`, ChEMBL `alogp: 5.90` (PubChem `XLogP: 5.7`), `PSA: 63.60 Å²`, `HBD: 1`, `HBA: 4`, `QED: 0.5821`, 1 Lipinski Rule-of-5 violation (`alogp > 5`)
* **Commercial / OTC Availability:** **Not available OTC.** Historical European clinical injectable formulations are largely discontinued/obsolete, and oxabolone / oxabolone cipionate is a controlled **WADA-prohibited anabolic-androgenic steroid (AAS)** (`PMID: 31989581`), currently supplied primarily as a restricted analytical reference standard.

---

## 2. Target Biology & PubMed Novelty (`EPHX2` / `CHEMBL2409`)
* **Target:** Human Bifunctional Epoxide Hydrolase 2 (`EPHX2`, soluble epoxide hydrolase / sEH; UniProt `P34913`; `CHEMBL2409`). Inhibition of the C-terminal epoxide hydrolase domain preserves anti-inflammatory epoxyeicosatrienoic acids (EETs) and is mechanistically linked to mitigating age-related vascular cognitive decline (`PMID: 25277097`) and cellular senescence / ER stress (`PMID: 36901999`).
* **PubMed / Literature Novelty:** **No experimental evidence** links oxabolone or oxabolone cipionate to `EPHX2`/sEH inhibition or modulation. A EuropePMC search for `"oxabolone"` yields 13 records (mostly AAS abuse surveillance `PMID: 31989581`, androgen receptor qHTS `PMID: 28478275`, and historical 1960s clinical/animal reports such as `PMID: 13990996`), while `"oxabolone" AND ("epoxide hydrolase" OR "EPHX2" OR "sEH")` returns only a single false-positive full-text hit (`PMID: 39676967`, a glycyrrhetin-urea STING paper).
* **Structural Docking Assessment (Unvalidated In Silico Only):**
  * Consensus score `-11.28 kcal/mol` (`conf1: -11.699 kcal/mol`, `conf2: -10.862 kcal/mol`), `12` total contacts (`6` polar), `max_tanimoto: 0.175` (structurally distinct from canonical urea/amide sEH inhibitors).
  * Docked contacts include catalytic nucleophile `ASP335_A` and epoxide-stabilizing `TYR383_A` alongside pocket residues (`GLN384_A`, `TRP336_A`, `TRP525_A`, `PHE267_A`, `MET339_A`, `LEU408_A`, `LEU417_A`, `MET419_A`), but **no MD validation** (`md_verdict: null`) and **0** experimental `nM`/`uM` `IC50` or `Ki` records in ChEMBL (`chembl_total_nM_records: 0`).

---

## 3. Pharmacology, Off-Targets & Human PK / Bioavailability Mismatch
* **Primary Pharmacology & Off-Target Liability:** ChEMBL lists `0` bioactivity records and `0` annotated mechanism entries for `CHEMBL2105318`, and `clinical_trials_count: 0`. However, oxabolone (4-hydroxy-19-nortestosterone) is a well-established **androgen receptor (AR) agonist** (`PMID: 28478275`, `PMID: 13990996`). Any putative sEH interaction would be completely overshadowed by potent systemic AR activation at clinically relevant exposures.
* **Oral Bioavailability (`%F`) & Prodrug Hydrolysis:** In ChEMBL, `oral: false`. Oxabolone cipionate is an **intramuscular (IM) oil-based depot ester prodrug** (`PMID: 13990996`, `PMID: 15967305`), not an orally bioavailable drug. Non-17α-alkylated 19-nortestosterone steroids undergo extensive hepatic first-pass metabolism (glucuronidation/sulfation/reduction) when dosed orally, and the C17β cypionate ester itself is cleaved by systemic esterases into free oxabolone (`4-hydroxy-19-nortestosterone`) plus cyclopentanepropionic acid. Consequently, the intact ester pose scored by docking (`-11.28 kcal/mol`) is **metabolically unstable in vivo**.
* **Unbound Plasma `Cmax` vs. Predicted Affinity:** No modern human plasma `Cmax` or unbound fraction (`fu`) data exist in PubMed or ClinicalTrials.gov (`clinical_trials_count: 0`) for oxabolone cipionate. High lipophilicity (`alogp: 5.90`) implies high plasma protein binding and negligible unbound intact-ester exposure, preventing attainment of selective sEH engagement without saturating systemic AR signaling.

---

## 4. Clinical Safety Evaluation
Oxabolone cipionate carries severe class-wide **anabolic-androgenic steroid (AAS)** toxicities incompatible with preventive or longevity repurposing (`PMID: 31989581`, `PMID: 24427297`):
1. **Endocrine & Reproductive Toxicity:** Potent AR agonism suppresses the hypothalamic-pituitary-testicular (HPT) axis, causing endogenous testosterone suppression, testicular atrophy, oligospermia/azoospermia, and prostatic hypertrophy in men, and irreversible virilization (voice deepening, hirsutism, clitoromegaly, menstrual disruption) in women.
2. **Cardiometabolic Toxicity:** Marked dyslipidemia (HDL-cholesterol suppression, LDL elevation), hypertension, and elevated risk of premature atherosclerosis and cardiovascular events.
3. **Hepatic & Behavioral Risks:** Although IM cypionate esters avoid the acute first-pass cholestatic toxicity of 17α-alkylated oral steroids, chronic AAS exposure remains associated with transaminase elevations, hepatometabolic strain, and psychiatric/behavioral adverse effects (mood instability, aggression, dependence).

---

## 5. Conclusion
Despite a high in silico docking score (`-11.28 kcal/mol`) at `EPHX2` (`CHEMBL2409` / UniProt `P34913`), **oxabolone cipionate (`CHEMBL2105318`, CAS `1254-35-9`)** is a discontinued, WADA-prohibited IM depot androgenic steroid prodrug with zero experimental sEH bioactivity (`0` ChEMBL `IC50`/`Ki` records), in vivo ester cleavage of the docked scaffold, poor oral suitability, and unacceptable endocrine, cardiovascular, and hepatometabolic safety liabilities. **Verdict: `REJECTED_CLINICAL_SAFETY`.**