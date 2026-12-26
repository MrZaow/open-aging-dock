# Tier 1 Primary Audit: GSK-1521498 (`CHEMBL4297383`) on 15-PGDH (`CHEMBL1293255`)

- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (pending biochemical validation on 15-PGDH, unbound PK characterization, and assessment of chronic MOR-blockade trade-offs)
- **Identifiers:** `CHEMBL4297383` | PubChem CID `24737629` | CAS `1007573-18-3` | MW `402.4 g/mol` | XLogP `4.9` | QED `0.5099`
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`)

---

## 1. Computational Binding & Scaffold Novelty
- **Docking & MD Stability:** Consensus binding score `-10.977 kcal/mol` (`conf1 = -11.075 kcal/mol`, `conf2 = -10.879 kcal/mol`), `14` contacts (`1` polar) across active-site residues (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A`), and MD classification `STABLE_BINDER` (`mean RMSD = 1.758 A`, `md_interaction_kcal = -37.65 kcal/mol`).
- **Chemical & Literature Novelty:** Low structural similarity to known 15-PGDH ligands (`max_tanimoto = 0.16`). PubMed searches return **0 publications** linking GSK-1521498 to `15-PGDH`, `HPGD`, or prostaglandin degradation (`25` total PubMed records exist for GSK-1521498, all focused on opioid pharmacology, ingestive behavior, or addiction).

## 2. ChEMBL Pharmacology & Off-Target Liability
- **15-PGDH Bioactivity Gap:** ChEMBL contains **0 quantitative bioactivity records (`nM`)** for `CHEMBL4297383` against `CHEMBL1293255` (UniProt `P15428`) or any other ChEMBL target (`chembl_total_nM_records = 0`).
- **Primary Known Pharmacology:** Annotated in ChEMBL (`mec_id: 7815`, `max_phase: 2`) as a potent, selective **mu-opioid receptor (`CHEMBL233`) antagonist / inverse agonist** (`PMID:23147384`, `PMID:26141191`, `PMID:24973897`). In vitro assays show `>10-fold` selectivity for human MOR over KOR and DOR (`PMID:21712426`).
- **Target Engagement Dominance Risk:** In healthy humans (`[11C]`-carfentanil PET, `PMID:21502953`), GSK-1521498 achieved `50%` brain MOR occupancy at a plasma `EC50 = 7.10 ng/mL` (`~17.6 nM` total plasma). Unless GSK-1521498 inhibits 15-PGDH at low-nanomolar unbound concentrations, systemic dosing for 15-PGDH inhibition will inevitably drive substantial central MOR blockade.

## 3. Human Pharmacokinetics & Exposure vs. Predicted Affinity
- **Oral Absorption & Kinetics:** Orally bioavailable in humans (`Tmax` median `2-5 h`, range `1-8 h`; `t1/2 ~22.7 h`; steady-state in `~7 days` on once-daily dosing; `PMID:22162534`). Single oral doses (`10-150 mg`) exhibited dose-proportional `Cmax` and `AUC` (`PMID:21610207`), while `2-10 mg` QD repeat dosing showed slightly greater-than-dose-proportional accumulation (`PMID:22162534`).
- **Plasma Exposure:** A single `20 mg` oral dose (`NCT01366573` / `PMID:23934621`) produced a mean total plasma `Cmax ~118 ng/mL` (`~293 nM`).
- **Critical PK Data Gaps:** Absolute human oral bioavailability (`%F`), first-pass hepatic extraction fraction, and human plasma unbound fraction (`fu`) are **not disclosed** in public ChEMBL or PubMed abstracts. Given high lipophilicity (`XLogP = 4.9`), free plasma `Cmax` at the tolerated `2-5 mg/day` Phase 2 doses is expected to be well below total `293 nM`, and cannot yet be benchmarked without an experimental `15-PGDH` `IC50` or `Ki`.

## 4. Clinical Safety, Trials & Commercial Status
- **Clinical Trial History:** Five completed Phase 1/2 trials (`NCT00857883` Phase 1 `n=56`; `NCT00976105` Phase 1 `n=49`; `NCT01195792` Phase 2 `n=60`; `NCT01366573` Phase 1; `NCT01738867` Phase 1; ClinicalTrials.gov `hasResults: False`).
- **Safety Profile:** No ChEMBL black-box warning (`black_box_warning = 0`), and no DILI, hematologic, vital-sign, or QTc/cardiac toxicity signals observed in human trials up to `100 mg` single dose (`PMID:21610207`), `10 mg` QD for 10 days (`PMID:22162534`), or `5 mg` QD for 28 days (`PMID:23147384`).
- **Dose-Limiting / On-Target CNS Effects:** At `10 mg` QD (`PMID:22162534`), GSK-1521498 caused mild-to-moderate impairments in attention and reductions in pressure pain threshold/tolerance; at `20 mg` with ethanol (`PMID:23934621`), mild transient alertness/mood changes occurred. Longer-term (`>28 days`) human safety data are lacking, supporting `INTERMITTENT_PULSE_ONLY` over chronic daily use until therapeutic margins are established.
- **Commercial & Regulatory Status:** Discontinued after Phase 2 proof-of-mechanism (`NCT01195792` showed no separation from placebo on body weight, fat mass, or binge-eating score at `2-5 mg/day`, `PMID:23147384`). **Not an approved drug or OTC product**; CAS `1007573-18-3` is available solely as a preclinical research reagent.

## 5. Required Next Experiments
1. Measure biochemical `15-PGDH` (`P15428`) `IC50`/`Ki` (and NAD+-dependence) alongside cellular `PGE2` stabilization.
2. Determine human plasma protein binding (`fu`) and hepatocyte/microsomal stability to establish unbound `Cmax / IC50` vs. the `17.6 nM` MOR occupancy `EC50`.