# Primary Audit Dossier: Capeserod (`CHEMBL2027925`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** *(provisional; unsuitable for `CHRONIC_DAILY_CANDIDATE` until 15-PGDH enzymatic potency and $5\text{-HT}_4$ selectivity margins are established; not `REJECTED_CLINICAL_SAFETY` as no severe human toxicity/black-box warning is documented).*
- **Rationale:** Capeserod (`SL65.0155`) is a novel *in silico* scaffold for human 15-PGDH (`UniProt:P15428`, `HPGD`) with strong consensus docking and stable MD binding, zero prior literature linking it to 15-PGDH, and historical Phase 2 clinical exposure. However, it lacks any experimental 15-PGDH $IC_{50}/K_i$ validation, has zero publicly disclosed human oral bioavailability (`%F`) or unbound plasma $C_{\max}$ data, and exhibits sub-nanomolar potency at its primary target, the $5\text{-HT}_4$ receptor ($K_i = 0.6\text{ nM}$), creating a major off-target pharmacology barrier for systemic repurposing.

---

## 2. Compound Identity, CAS Verification & Commercial Status
| Parameter | Verified Value | Source |
| :--- | :--- | :--- |
| **Preferred Name / Synonyms** | Capeserod (INN), `SL65.0155`, `SL-65.0155`, `SL650155` | PubChem / ChEMBL |
| **ChEMBL IDs** | `CHEMBL2027925` (free base); `CHEMBL2022742` (HCl salt) | ChEMBL |
| **PubChem CID / UNII** | `9805719` / `8163770L8P` (`DTXSID60998277`) | PubChem |
| **CAS Registry Number** | `769901-96-4` (verified free base) | PubChem |
| **Formula / MW** | $\text{C}_{23}\text{H}_{25}\text{ClN}_4\text{O}_4$ / `456.93` g/mol (`456.9`) | ChEMBL / PubChem |
| **Physicochemical Profile** | ALogP `3.39` (XLogP `3.8`), TPSA `95.75` Å², HBD `1`, HBA `8`, RotBonds `5`, Ro5 violations `0`, QED `0.5876` | ChEMBL / Task JSON |
| **Approval & OTC Availability** | **Unapproved / Not OTC.** Discontinued Phase 2 CNS asset (Sanofi); later out-licensed for GI repurposing. Available only as a research reagent (e.g., `HY-160921`, `BDBM86038`, `T68035`). | ChEMBL / PubChem / Web |

---

## 3. Target Rationale & PubMed Novelty
- **Aging Target Validation:** Human 15-PGDH (`CHEMBL1293255`, `UniProt:P15428`, EC `1.1.1.141`) degrades prostaglandin $\text{E}_2$ ($\text{PGE}_2$) and is a validated gerozyme whose age-related upregulation drives skeletal muscle atrophy; pharmacological 15-PGDH inhibition (e.g., SW033291, $K_i \approx 0.1\text{ nM}$) restores $\text{PGE}_2$ signaling, muscle mass, and strength in aged mice (`PMID:33303683`).
- **Literature Novelty:** PubMed queries return **9 publications** for Capeserod / `SL65.0155` (`PMID:12130738`, `PMID:14965243`, `PMID:15489027`, `PMID:17011531`, `PMID:18075492`, `PMID:18485752`, `PMID:18765258`, `PMID:19596038`, `PMID:21745655`)—all focused on $5\text{-HT}_4$ agonism, cognition, Alzheimer's models, or antidepressant-like activity—and **0 publications** linking Capeserod to `15-PGDH` or `HPGD`.
- **Structural & Computational Evidence:** Capeserod is structurally distinct from known 15-PGDH inhibitors (`max_tanimoto = 0.2184`), achieves a consensus docking score of `-10.252 kcal/mol` (`conf1 = -10.769`, `conf2 = -9.735 kcal/mol`) with `17` contacts (`2` polar) engaging `NAD302_A` and active-site residues (`LEU139_A`, `ALA140_A`, `MET143_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`), and remains a `STABLE_BINDER` in MD (`md_rmsd_mean_A = 2.126` Å, `md_interaction_kcal = -54.03 kcal/mol`).

---

## 4. Pharmacology, Off-Targets & Exposure-to-Affinity Gap
- **Primary Pharmacology ($5\text{-HT}_4$):** Capeserod is a potent partial agonist at human $5\text{-HT}_4$ receptors with $K_i = 0.6\text{ nM}$ and 40–50% maximal cAMP stimulation relative to serotonin in $5\text{-HT}_{4(b)}$/$5\text{-HT}_{4(e)}$ cells (`PMID:12130738`), and acts as a $5\text{-HT}_4$ antagonist in rat esophagus ($pK_b = 8.81$).
- **Secondary Off-Targets:** While reported >100-fold selective over other tested receptors (`PMID:12130738`), ChEMBL mechanism annotations and PubChem bioassays (`PMID:12130738`) record micromolar affinity/activity across additional serotonergic receptors ($5\text{-HT}_{1A}$, $5\text{-HT}_{1B}$, $5\text{-HT}_{1D}$, $5\text{-HT}_{2A}$, $5\text{-HT}_{2B}$, $5\text{-HT}_{2C}$, $5\text{-HT}_6$, $5\text{-HT}_7$). Any $5\text{-HT}_{2B}$ or cardiac $5\text{-HT}_4$ engagement requires explicit profiling if higher systemic concentrations are needed for 15-PGDH inhibition.
- **Oral Bioavailability (`%F`) & Human $C_{\max}$ vs. Affinity:** Preclinical studies confirm oral activity (`0.001–0.1 mg/kg p.o.` in rat object recognition, `PMID:12130738`) and blood-brain barrier penetration (`PMID:14965243`). However, `clinicaltrials_count = 0` on ClinicalTrials.gov, and **human oral `%F`, unbound plasma $C_{\max}$, $t_{1/2}$, and Phase 2 dose levels are unpublished** in peer-reviewed sources. Because no experimental 15-PGDH $IC_{50}/K_i$ exists, free plasma $C_{\max} / IC_{50}$ cannot be computed. Moreover, achieving micromolar 15-PGDH exposure would saturate $5\text{-HT}_4$ receptors ($K_i = 0.6\text{ nM}$) by >1,000-fold.

---

## 5. Clinical Safety & Next Gating Experiments
- **Clinical Safety Status:** ChEMBL records `max_phase: 2.0` and `black_box_warning: 0`. Sanofi evaluated `SL65.0155` in Phase 1/2 memory/dementia studies (`PMID:14965243`; reportedly >600 subjects in corporate/trade disclosures) before discontinuing CNS development (~2009); it was later licensed (First Wave BioPharma / Entero Therapeutics) for gastroparesis. No DILI, carcinogenicity, or clinical safety failure is published, though detailed Phase 2 adverse-event, hERG/QT, and GI tolerability datasets remain proprietary/unpublished.
- **Why `INTERMITTENT_PULSE_ONLY`:** Chronic daily systemic dosing (`CHRONIC_DAILY_CANDIDATE`) is currently inadvisable given sub-nanomolar $5\text{-HT}_4$ partial agonism (risk of GI dysmotility, receptor desensitization, and serotonergic/cardiac liabilities), whereas intermittent pulse dosing aligns with transient $\text{PGE}_2$ muscle-regeneration biology if potency is confirmed.
- **Required Next Steps:** (1) Biochemical human 15-PGDH (`UniProt:P15428`) $IC_{50}/K_i$ assay; (2) hERG patch-clamp and $5\text{-HT}_{2B}$ functional agonist counter-screen; (3) Retrieval/measurement of human `%F`, $f_u$, and unbound $C_{\max}$ to determine whether a therapeutic window exists below $5\text{-HT}_4$ saturation.