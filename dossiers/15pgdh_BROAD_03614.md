# Scientific Audit Dossier: 15pgdh_BROAD_03614 (`pruvanserin`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH` / `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `pruvanserin` (`EMD-281014`, `LY-2422347`, `BROAD_03614` -> parent `CHEMBL1215661` / HCl salt `CHEMBL2104980`) | Phase: `Phase 2` (`BroadHub`)  
**SMILES:** `N#Cc1c[nH]c2c(C(=O)N3CCN(CCc4ccc(F)cc4)CC3)cccc12` | **InChIKey (parent):** `AQRLDDAFYYAIJP-UHFFFAOYSA-N` | **PubChem CID:** `6433122` (HCl `9887933`)  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`pruvanserin` (`EMD-281014`, `LY-2422347`, `CHEMBL1215661`, `max_phase = 2.0`) exceeds the `15-PGDH` Vina cutoff (`-9.74 kcal/mol`) at **`-10.595 kcal/mol`** (`9PFL`: **`-10.859`**, `9PFM`: **`-10.330`**, spread `0.529 kcal/mol`, `15` contacts / `1` polar; `MD = null`). However, live ChEMBL and literature evidence show **zero `15-PGDH` (`HPGD`) wet-lab activity** (`0/162` active PubChem assays) and identify pruvanserin as a **CNS-penetrant (`PSA = 63.13 Å²`), sub-nanomolar serotonin `5-HT2A` receptor inverse agonist/antagonist (`Ki = 0.48–2.64 nM`, `PMID 20684606`)** developed for insomnia (`PMID 18673166`, `15007535`). It additionally binds **`Sigma-1` (`Ki = 178.4 nM`)**, **dopamine `D4` (`Ki = 181.2 nM`)**, **`5-HT1D` (`588.3 nM`)**, **`5-HT2C` (`645 nM`)**, and shares `75.8%` Tanimoto similarity with close analogue **`CHEMBL207566`, which directly blocks `KCNH2`/hERG (`Ki = 1,268.0 nM`, `PMID 16632354`)**. **REJECTED_CLINICAL_SAFETY** is assigned because chronic systemic administration of a `0.48 nM` BBB-penetrant `5-HT2A` sleep/sedative agent (plus `Sigma-1`/`D4` and class hERG risk) for peripheral `15-PGDH` muscle regeneration creates unacceptable geriatric CNS/fall and cardiac liability.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL1215661` parent free base; `CHEMBL2104980` HCl salt):
- **Formula / MW:** `C22H21FN4O` / `376.44 Da` (`28` heavy atoms; `max_tanimoto = 0.1765` vs. known `15-PGDH` actives).
- **Drug-Likeness & Polarity:** `QED = 0.7607` (`0.76` ChEMBL weighted), `ALogP = 3.18`, `PSA = 63.13 Å²` (CNS-penetrant), `HBD = 1`, `HBA = 3`, `RTB = 4`, `3` aromatic rings, `0` Ro5 violations, `0` structural alerts.

---

## 3. ChEMBL, PubChem, Cousins & Literature Evidence
- **Primary CNS Pharmacology & Polypharmacology (`CHEMBL1215661`, `160` ChEMBL rows):**
  - **Human `5-HT2A` (`CHEMBL224`):** **`Ki = 0.48 nM`** (`PMID 20684606`) and **`2.638 nM`** (`CHEMBL5442175`); `100.0%` inhibition (`CHEMBL5442219`).
  - **Secondary CNS & Transporter Off-Targets (`CHEMBL5442175` / `CHEMBL5442219`):** `Sigma-1` (`CHEMBL287`) `Ki = 178.38 nM` (`87.6%` inh), `D4` (`CHEMBL219`) `Ki = 181.18 nM` (`81.9%` inh), `5-HT1D` (`CHEMBL1983`) `Ki = 588.3 nM` (`61.7%`), `5-HT2C` (`CHEMBL225`) `Ki = 645.0–1,472.65 nM`, `5-HT2B` (`CHEMBL1833`) `Ki = 1,039.92 nM`, `SERT` (`CHEMBL228`) `Ki = 1,100.27 nM`, `Sigma-2` `Ki = 1,184.95 nM`, `5-HT7` `Ki = 2,387.81 nM`, `NET` `Ki = 2,517.97 nM`.
  - **PubChem (`CID 6433122`):** `0/162` active bioassays; `0` `15-PGDH` assays.
- **Close Cousin hERG Liability (`CHEMBL207566`, `sim = 75.8%`, `PMID 16632354`):**
  - Alongside `5-HT2A Ki = 0.87 nM` and `5-HT2C Ki = 557.0 nM`, `CHEMBL207566` directly inhibits **`KCNH2`/hERG with `Ki = 1,268.0 nM` (`1.27 µM`)** — flagging direct hERG liability in the fluorophenethyl-piperazine indole-carboxamide series, whereas pruvanserin itself lacks hERG testing.
- **PubMed & ClinicalTrials.gov (`20` PubMed papers for `pruvanserin`/`EMD 281014`/`LY2422347`; `0` NCTs):**
  - Human PET confirms potent central `5-HT2A` occupancy (`PMID 15007535`); developed as an insomnia/slow-wave-sleep inverse agonist (`PMID 18673166`, `17059817`, `20732355`, `21459634`) and studied in Parkinsonian dyskinesia/psychosis (`PMID 29969592`, `30298296`, `33485945`), but **never reached FDA approval** (`0` ClinicalTrials.gov records, discontinued Phase 2).

---

## 4. 15-PGDH Pocket Engagement & Geriatric Safety Verdict
- **Docking:** Consensus **`-10.595 kcal/mol`** (`15` contacts, only `1` polar contact) across `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `MET143_A`, `NAD302_A`, `PHE185_A`, `SER138_A` (`MD = null`).
- **Safety Verdict:** **REJECTED_CLINICAL_SAFETY.** Systemic dosing of a `0.48 nM` BBB-penetrant `5-HT2A` insomnia/sedative inverse agonist with `Sigma-1`/`D4` off-targets, `1.27 µM` class hERG (`KCNH2`) liability (`CHEMBL207566`), discontinued Phase 2 history, and `0` `15-PGDH` evidence is unsafe for chronic geriatric peripheral `15-PGDH` inhibition.