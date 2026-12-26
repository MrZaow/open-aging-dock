# Tier 1 Primary Audit: Regorafenib (`BROAD_03706`) on NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY`

## 1. Compound & Docking Summary
* **Compound:** Regorafenib (`CHEMBL1946170`, PubChem CID `11167602`, CAS `755037-03-7`, MW `482.8 g/mol`, XLogP `4.2`, rotatable bonds `5`)
* **Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3, `CHEMBL1741208`)
* **Docking Score & Novelty Metric:** Consensus `-9.292 kcal/mol` (Conf1 `-9.014 kcal/mol`, Conf2 `-9.570 kcal/mol`); `max_tanimoto = 0.2969`, `QED = 0.4074`
* **Binding Site Interactions:** `12` total contacts (`2` polar) involving `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, PHE575_A, PRO352_A, THR439_A, THR524_A, TYR443_A`.
* **MD Status:** Not run (`md_verdict: null`).

## 2. PubMed Novelty & Target Literature
* **Prior NLRP3 Modulation Already Published:** `PMID:39895416` (*FEBS Open Bio*, Mar 2025) already demonstrated that regorafenib (noted as a senomorphic candidate) inhibits NLRP3 inflammasome activation and suppresses cytokine signaling in SARS-CoV-2-infected K18-hACE2 mice. Thus, functional NLRP3 inflammasome inhibition by regorafenib is not novel.
* **Additional Inflammasome/Oncology Context:** `PMID:35530283` (*Am J Cancer Res*, 2022) evaluated the NLRP3 inhibitor RRx-001 alongside regorafenib to mitigate regorafenib-induced toxicity in colorectal cancer xenografts, while `PMID:38672578` (*Cancers*, 2024) examined tyrosine kinase inhibitor induction/modulation of inflammasome pathways in HCC.

## 3. ChEMBL Pharmacology & Off-Target Potency
Regorafenib (`CHEMBL1946170`) is an FDA-approved oral multikinase inhibitor (Stivarga) for metastatic colorectal cancer, GIST, and HCC. Biochemical cell-free assays demonstrate single-digit nanomolar potency against multiple oncogenic and angiogenic kinases:
* **RET:** `IC50 = 1.5 nM`
* **RAF1 (c-RAF):** `IC50 = 2.5 nM`
* **VEGFR2:** `IC50 = 4.2 nM`
* **KIT:** `IC50 = 7 nM`

At any pharmacologically active exposure for NLRP3 engagement, regorafenib completely saturates VEGFR2, RAF1, RET, and KIT signaling, driving systemic anti-angiogenic and antiproliferative toxicity.

## 4. Oral Bioavailability, Metabolism & Clinical PK Realism
* **Oral Absorption & Food Effect:** Relative oral bioavailability of Stivarga tablets vs. oral solution is `69%–83%` (FDA label; food-effect trial `NCT01002378`). Administration is recommended after a low-fat meal (<30% fat) to stabilize absorption and limit peak-driven toxicity.
* **Metabolism & Enterohepatic Circulation:** Hepatic oxidative metabolism via **CYP3A4** and glucuronidation via **UGT1A9**, generating active metabolites M-2 and M-5 with extensive enterohepatic recirculation (`PMID:43153797`), producing secondary peaks and prolonged systemic exposure.
* **Plasma Protein Binding & Unbound Cmax:** At the standard oncology dose of `160 mg/day` (21 days on / 7 days off; PK studies `NCT00960258`, `NCT01002378`), steady-state geometric mean total `Cmax` is `3.9 µg/mL` (`~8.08 µM` at MW `482.8`). However, regorafenib is `99.5%` plasma protein-bound (`fu ≈ 0.005`; M-2 `99.8%`, M-5 `99.95%`), yielding an **unbound parent `Cmax` of `~40.4 nM`**. While `~40 nM` free drug far exceeds the `1.5–7 nM` `IC50` values of its primary kinase targets, it provides zero safety margin for selective NLRP3 modulation.

## 5. Regimen & Safety Fit (`REJECTED_CLINICAL_SAFETY`)
Regorafenib is categorically unsuitable for aging/longevity repurposing—either as a chronic daily agent or as an intermittent pulse regimen:
* **FDA Boxed Warning (Hepatotoxicity / DILI):** Severe and fatal drug-induced liver injury occurs clinically, requiring baseline and frequent liver function monitoring (`FDA Stivarga label`).
* **Severe Class/Target Toxicities:** Severe and fatal hemorrhage, gastrointestinal perforation/fistula, severe hand-foot skin reaction (HFSR), severe hypertension, and cardiac ischemia.
* **Conclusion:** Unacceptable risk-benefit ratio for non-oncology indications; high-affinity off-target multikinase inhibition cannot be separated from any putative NLRP3 effect.

## 6. Lab & OTC Access
* **CAS:** `755037-03-7`
* **Access:** Strictly **prescription-only (`Rx`)** oncology medication (Stivarga, specialty pharmacy distribution; not OTC or a cheap longevity generic). Available from standard biochemical suppliers for in vitro/tool-compound assays only.