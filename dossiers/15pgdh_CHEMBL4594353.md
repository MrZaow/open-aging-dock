# Primary Scientific Audit: UNESBULIN (`CHEMBL4594353`) on 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`
**Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective dosing).

---

## 1. Candidate & Target Identity
- **Candidate:** Unesbulin (`PTC596`), `CHEMBL4594353`, PubChem `CID:74223469`, CAS `1610964-64-1` (MW `420.3 Da`, XLogP `4.7`, 3 rotatable bonds, QED `0.4679`).
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`), `CHEMBL1293255`, UniProt `P15428`.
- **Availability & Regulatory Status:** Investigational oncology agent (PTC Therapeutics); **not FDA/EMA-approved** and **not commercially or OTC available** (research reagent only). Pivotal Phase 2/3 leiomyosarcoma trial `NCT05269355` was **terminated** ("Business decision"); other oncology trials include `NCT03605550` (pediatric DIPG/HGG, Phase 1), `NCT03206645` (ovarian cancer, Phase 1 completed), and `NCT03761095` (LMS, Phase 1 completed).

## 2. Novelty & Computational Binding Summary
- **PubMed Novelty:** **High novelty (0 hits)** — pre-fetched PubMed novelty query returned `[]`, with no published experimental link between unesbulin (`PTC596`) and `15-PGDH` (`P15428`).
- **In Silico Docking & MD:** Consensus score `-10.339 kcal/mol` (`conf1: -10.421`, `conf2: -10.258`), low structural similarity to known `15-PGDH` actives (`max_tanimoto = 0.2208`), `16` contacts (`3` polar) engaging `LEU139_A, ALA140_A, MET143_A, PRO144_A, GLN148_A, GLY184_A, PHE185_A, LEU191_A, MET213_A, NAD302_A`, and `STABLE_BINDER` MD profile (`RMSD 1.075 Å`, `interaction -27.34 kcal/mol`).

## 3. Pharmacology & Off-Target Liability (ChEMBL / PubMed)
- **ChEMBL Bioactivity:** `chembl_total_nM_records = 0` for `CHEMBL4594353` (no quantitative `IC50`/`Ki` records in ChEMBL37; entered via `ChEMBL37-Clinical`).
- **Primary Mechanism (Oncology Off-Target):** X-ray crystallography and mechanistic profiling (`PMID:34315764`) established that unesbulin is a **cytotoxic, antimitotic tubulin-binding agent** targeting the **colchicine-binding site of tubulin**, inhibiting microtubule polymerization and inducing G2/M mitotic arrest and apoptosis (with secondary downregulation of BMI1 and MCL-1; `PMID:33440067`, `PMID:34315764`). Unlike taxanes/vinca alkaloids, it is not a P-gp substrate (`PMID:34315764`).

## 4. Human Pharmacokinetics, Oral %F & Exposure vs. Predicted Affinity
- **Oral Absorption & %F:** Orally bioavailable (`PMID:33440067`, `PMID:34315764`; preclinical oral bioavailability up to ~79% in rats; formal human absolute `%F` is not reported in the cited Phase 1 abstracts). Rapidly absorbed (`Tmax = 2–4 h` across `0.65–7.0 mg/kg`), with `t1/2 = 12–15 h` (`~20 h` at `10.4 mg/kg`), AUC proportional to weight-adjusted dose, less-than-dose-proportional `Cmax` above `2.6 mg/kg`, and no accumulation on twice-weekly (BIW) dosing up to `7.0 mg/kg` (`PMID:33440067`).
- **Free Exposure vs. Predicted Affinity:** Human plasma protein binding is very high at **`99.2%`** (`fu ≈ 0.008`; `PMID:34315764`). Clinical total plasma `Cmax` reaches low-micromolar concentrations (`~1–5 µM`; mouse efficacious `Cmax = 1,445 ng/mL ≈ 3.44 µM`), yielding an unbound peak `fCmax` of roughly **`~8–40 nM`**. While comparable to a theoretical `-10.34 kcal/mol` docking estimate (`~26 nM`), this concentration directly drives systemic microtubule disruption and myelosuppression.

## 5. Clinical Safety & Regimen Rejection Rationale
- **Myelosuppression & Dose-Limiting Toxicities (DLTs):** In Phase 1b (`NCT03761095`, `PMID:38684039`), escalating oral unesbulin BIW + dacarbazine yielded **75% (3/4) DLTs at `400 mg` BIW** and **15.8% (3/19) DLTs at the RP2D (`300 mg` BIW)**, dominated by **Grade 3/4 thrombocytopenia and neutropenia**. In Phase 1 monotherapy (`PMID:33440067`), reversible neutropenia/thrombocytopenia DLT occurred at `10.4 mg/kg` BIW alongside high rates of GI toxicity: **diarrhea (54.8%)**, **nausea (45.2%)**, **vomiting (35.5%)**, and **fatigue (35.5%)**.
- **CYP1A2 Drug-Drug Interaction Liability:** Clinical PK (`PMID:38129988`) showed acute **CYP1A2 inhibition** (reducing dacarbazine metabolite AIC exposure by `66.7%` on co-administration) followed by **CYP1A2 induction** upon repeated BIW dosing (increasing AIC `Cmax` by `69.4%` and `AUCinf` by `57.9%`).
- **Conclusion:** Repurposing a **colchicine-site cytotoxic tubulin poison** that induces mitotic arrest, Grade 3/4 neutropenia/thrombocytopenia, >50% GI toxicity, and CYP1A2 induction/inhibition for `15-PGDH` (`P15428`) tissue-regeneration or chronic/intermittent aging indications carries an unacceptable risk-benefit ratio. Classified **`REJECTED_CLINICAL_SAFETY`**.