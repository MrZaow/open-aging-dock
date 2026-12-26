# Tier 1 Primary Audit — Fluprofylline (`CHEMBL2106362`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict:** `UNCERTAIN_NEEDS_DATA` | **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(conditional, pre-experimental; NOT cleared for human use or chronic daily dosing; high risk of downgrade to `REJECTED_CLINICAL_SAFETY` pending hERG/α1/potency tests)*

## 1. Executive Summary
Fluprofylline (`Sgd 144/80`, CAS `85118-43-0`, `CID 65636`) is a discontinued 1980s Siegfried AG xanthine–butyrophenone hybrid (`7-[3-[4-(4-fluorobenzoyl)piperidin-1-yl]propyl]theophylline`). Although ChEMBL/PubChem list `Max Phase = 2`, **0 ClinicalTrials.gov records, 0 ChEMBL indications/mechanisms, 0 FDA/EMA approvals, and 0 human PK publications exist**. Against **15-PGDH (`HPGD`, UniProt `P15428`)**, fluprofylline is novel (`0` target hits; `max_tanimoto = 0.28`) and docked contacts overlap **8/9 protein residues** of the `SW209415` Cryo-EM pocket (`PDB: 8CVN`). However, four critical gaps block `PROMISING_NOVEL`: (1) zero experimental 15-PGDH potency or MD data, with no catalytic-triad contacts (`SER138/TYR151/LYS155`); (2) negative/inconclusive fragment screening in `AID 894` (`148,480` cmpds); (3) zero human PK (`%F`, `Cmax,u`, `fu`, `t1/2`, CYP/UGT); and (4) compound α1-adrenoceptor antagonism (`PMID: 2872314`), class-level hERG/QTc alert (`ketanserin AC50 = 1,770 nM`), and 15-PGDH colon tumor-suppressor biology (`PMID: 16880406`).

## 2. Identity, Regulatory Status & Commercial Access
| Field | Verified Evidence |
| :--- | :--- |
| **Names / Codes** | Fluprofylline (`INN`), `fluprophylline`, `fluprofilina` (ES), `fluprofyllinum` (LA), `Sgd 144/80`, `Sgd 14480` |
| **Registry IDs** | CAS `85118-43-0`; `CHEMBL2106362`; `CID 65636`; UNII `6Y42K4JRBJ`; `DB20160`; NCIt `C65732`; `DTXSID70234254`; `IPSYNNODBHPDFB-UHFFFAOYSA-N` |
| **Properties** | `C22H26FN5O3`; MW `427.48 Da`; `alogP 1.56` (`XLogP 1.8`); `TPSA 82.13` (ChEMBL) / `78.8 Å²` (PubChem); `HBD 0`; `HBA 8`/`6`; `RTB 6`; `Ro5 = 0`; `QED 0.56`; `NP -1.54` |
| **Phase / Warnings** | `Max Phase = 2.0`; **0 CT.gov trials**; `0` ChEMBL indications/mechanisms/warnings; `withdrawn = false`; `black_box = 0` |
| **Regulatory / OTC** | **Unapproved**: OpenFDA Drugs@FDA/NDC `404`, RxNorm empty, no ATC/EMA approval, **no OTC/generic**. *(FDA GSRS `status: approved` is registry curation only, not drug approval.)* |
| **Lab / Vendors** | 45 PubChem SIDs (ChemIDplus `SID 135021722`); synonym catalog tags `HY-184666`, `T220437`, `PDSP1_000839`, `PDSP2_000826`, `Z2681892966`. Verify live stock/purity by quote; 1987 patent synthesis is straightforward. |
| **Patents (brief)** | 104 PubChem patent refs (e.g., `US-11266651-B2`, `EP-3727382-A1`, `CA-3038153-C`) plus expired 1987 Siegfried patent (*Alpha1-adrenergic-blocking theophylline derivatives*). Use-patent FTO needs legal review. |

## 3. Target Novelty, Literature & SAR Critique
**Target Aging Biology:** `15-PGDH` (`P15428`, 266 aa) degrades PGE₂ and drives sarcopenia (`PMID: 33303683`, *Science* 2021), denervation loss (`PMID: 37820010`), OA cartilage degeneration (`PMID: 41308124`, *Science* 2026), MASH fibrosis (`PMID: 40643509`), airway senescence (`PMID: 42419638`), and PD neuroinflammation (`PMID: 42398271`; mentions clinical `MF-300`).

**Novelty Corpus:** PubMed/EuropePMC searches across all synonyms (`fluprofylline`, `fluprophylline`, `Sgd 144/80`, `Sgd-14480`, `85118-43-0`) returned **0 hits** linking fluprofylline to `15-PGDH`/`HPGD`/PGE₂. Total primary experimental corpus:
- **Thiele et al. (*Arzneimittelforschung* 1984;34(1):1–4, `PMID: 6608355`):** Synthesis of `Sgd 19578` (flufylline) & `Sgd 14480` (fluprofylline); long-lasting hypotensive, 5-HT/histamine-antagonist, and broncholytic effects.
- ***Drugs of the Future* 1984;9:580 (`doi:10.1358/dof.1984.009.08.69986`):** Compound monograph.
- **Korstanje et al. (*J Pharm Pharmacol* 1986;38(5):374–9, `PMID: 2872314`, `doi:10.1111/j.2042-7158.1986.tb04590.x`):** Pithed-rat & rat-brain binding (`[³H]prazosin`/`[³H]yohimbine`/`[³H]mianserin`); *"a very selective though not very potent alpha 1-adrenoceptor antagonist"* *(Ki values paywalled)*.
- *(Non-experimental: `PMID: 32739642`, `doi:10.1016/j.jmgm.2020.107697` ACE2 virtual screen; `PMID: 8282781` only cites Korstanje.)*

| Compound | ID | 15-PGDH (`CHEMBL1293255` / PubChem) | SAR / Screening Note |
| :--- | :--- | :--- | :--- |
| **SW033291** | `CHEMBL4061483` (`CID 3337839`) | **`Ki 0.1 nM`**, `IC50 2.2 nM` (29 hits) | Benchmark (`PMID: 26068857`, *Science* 2015) |
| **Top ChEMBL** | `CHEMBL6170291`, `CHEMBL6151495` | **`IC50 0.05–0.30 nM`** (`pChEMBL 9.52–10.30`) | Rigid heterobicycles with H-bond donor `-OH` |
| **Fluprofylline** | `CHEMBL2106362` (`CID 65636`) | **Untested** (`0` ChEMBL / `0` AIDs) | Docking: `-10.735`/`-9.625` (mean `-10.18 kcal/mol`) |
| **Perbufylline** | `CHEMBL2105444` (`CID 3047833`) | **Untested** (`0` ChEMBL / `0` AIDs) | C4 linker (`96.3%` sim.); `Max Phase 2` |
| **Flufylline** | `CHEMBL2106778` (`CID 71255`) | **Untested** (SARS-CoV-2 `IC50 >20 µM`) | C2 linker (`89.1%` sim.); `Max Phase 2` |
| **Theophylline** | `CHEMBL190` (`CID 2153`) | **Inactive (4/4)** in `AID 894` (`n=148,480`) | Xanthine core inactive |
| **Caffeine** | `CHEMBL113` (`CID 2519`) | **Inactive (4/4)** in `AID 894` | Xanthine core inactive |
| **Pentoxifylline** | `CHEMBL628` (`CID 4740`) | **Inactive (4/4)** in `AID 894` | N-alkyl xanthine inactive |
| **Ketanserin** | `CHEMBL51` (`CID 3822`) / tartrate | ChEMBL `CHEMBL1201862`: Active `7.94 µM` (base), `3.55 µM` (tartrate); `AID 894`: Inconclusive (`0.56`, `39.8 µM`) | Shares `4-(4-F-benzoyl)piperidine`; **absent** from `AID 2429` (`n=86`) & thermal shift `AID 2427` (`n=42`) |
| **Ritanserin** | `CHEMBL34259` (`CID 5074`) | **Inactive (3/3)** `AID 894`; Inconclusive `25–35 µM` | Fails confirmation |

**Structural Critique (`PDB: 8CVN`, 2.4 Å Cryo-EM + `SW209415`; `PDB: 2GDZ`, 1.65 Å):** Docked fluprofylline contacts `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, PHE185_A` (8/9 overlapping `SW209415`/`SWL302_A`), plus `ILE194_A` and `NAD302_A`. Crucially, it **omits all three catalytic-triad residues** (`SER138_A`, `TYR151_A`, `LYS155_A`; `P15428`, `PMID: 42654074`). With `HBD = 0` (neutral form), all `5` polar contacts are acceptors (plus potentially protonated piperidine N at pH 7.4). Thus, high docking affinity likely reflects hydrophobic tunnel packing rather than true catalytic-triad anchoring, requiring explicit-solvent MD and biochemical/DSF verification (to exclude `AID 894`-style fluorescence artifacts).

## 4. Human PK, Free-Concentration Math & Delivery
| Parameter | Fluprofylline (`CHEMBL2106362`) | Ketanserin Comparator (`CHEMBL51`, 395.4 Da)* |
| :--- | :--- | :--- |
| **Dose / Regimen** | **NO DATA** (`0` human trials) | 20–40 mg single p.o. (`PMID: 6196551`, `6617728`) |
| **Oral `%F`** | **NO DATA** (`oral = false` in ChEMBL) | `51 ± 6%` (20 mg p.o.; `6196551`) |
| **Metabolism / CL** | **NO DATA** (CYP/UGT/SULT uncharacterized) | `CLp.o. 829 ± 228 mL/min`; `<4%` unchanged urine (`6617728`) |
| **Binding / `fu`** | **NO DATA** | `94.0 ± 1.8%` (`fu 0.060`; `6617728`) / `fu 0.0936 ± 0.0056` (`6196551`) |
| **Total `Cmax`** | **NO DATA** (`1 µM = 427.5 ng/mL`) | `193 ± 98.2 µg/L` = **`488.1 nM`** (`Tmax 0.5–4 h`; `6617728`) |
| **Unbound `Cmax,u`** | **NO DATA** | **`29.3–45.7 nM`** (`fu = 0.060–0.0936`) |
| **`t1/2` / `Vss`** | **NO DATA** | `12.4–18.5 h` p.o.; `Vss 3.3 ± 1.1 L/kg` |
| **CNS / BBB** | **NO DATA** (`TPSA 78.8–82.1 Å²`, `HBD 0`, `XLogP 1.8`: moderate passive potential; P-gp unknown) | CNS-active (`TPSA 69.7 Å²`, `XLogP 2.6`) |

*\*Non-equivalent structural-motif comparator only (`4-(4-F-benzoyl)piperidine`); does NOT substitute for fluprofylline PK.*

**Free-Concentration Math (`Cmax,u` vs. `Kd`/`IC50`):**
- Raw uncalibrated docking `ΔG = -10.18 kcal/mol` (`-10.735` to `-9.625`) converts via `exp(ΔG / 0.5925)` (298 K) to a theoretical lower bound **`Kd ≈ 34.5 nM`** (`13.5–88.1 nM`)—typically 30–200× optimistic without MD calibration.
- Illustrative total `Cmax` needed for `Cmax,u = Kd` (50% occupancy) assuming `fu = 0.09`: `Kd = 35 nM` → `389 nM` (`166 ng/mL`); `Kd = 1,000 nM` → `11,111 nM` (**`4.75 µg/mL`**); ketanserin-like `Kd = 3,548 nM` → `39,422 nM` (**`16.85 µg/mL`**).
- **Comparator check (ketanserin, 40 mg p.o.):** `Cmax,u = 29.3–45.7 nM` yields `9–114×` `5-HT2A` occupancy (`Ki 0.4–5.1 nM`), only `39–60×` below `hERG AC50` (`1,770 nM`; ratio `0.017–0.026`), and only **`0.0058–0.0129×`** its weak 15-PGDH qHTS hit (`3.55–7.94 µM`). Oral formulation tweaks (liposome/phytosome/sublingual) cannot fix a potency/selectivity deficit; only potent `<50 nM` activity or local (e.g., intra-articular) delivery avoids systemic CV toxicity.

## 5. Safety, Off-Target Profile & Regimen Fit
| Domain | Status / Evidence | Risk |
| :--- | :--- | :--- |
| **α1 / 5-HT / H1** | Verified (`PMID: 6608355`, `2872314`) | **HIGH (elderly):** α1 blockade → orthostasis, dizziness, falls, syncope; H1/5-HT adds sedation |
| **Class GPCRs** | `CHEMBL553331` (`63.5%` sim., `PMID: 7562938`) | **MOD–HIGH:** `5-HT1A 38 nM`, `D2 43 nM`, `α1 59 nM`, `H1 220 nM`, `M1 670 nM` (CNS/EPS alert) |
| **hERG / QTc** | **No drug data.** Ketanserin `AC50 1,770 nM` vs. pentoxifylline `>30,000 nM` (`CHEMBL5291721`) | **MOD–HIGH alert:** `4-(4-F-benzoyl)piperidine` is a classic hERG motif; patch-clamp mandatory |
| **DILI / Cyto / Ames** | **NO DATA** (`ChemIDplus` RTECS table unavailable; `0` ChEMBL warnings) | **UNKNOWN** — HepG2, Ames/MNT, reactive metabolites required |
| **CYP / DDI** | **NO DATA** | **UNKNOWN** — test CYP1A2/2D6/3A4 inhibition & clearance |
| **Tumorigenesis** | Target biology (`PMID: 15574495`, `16880406`) | **HIGH for chronic systemic use:** `15-PGDH` KO increases `ApcMin` colon tumors **7.6-fold** & AOM neoplasia |
| **Endocrine / Repro** | **NO DATA** (PGE₂ modulates parturition) | **UNKNOWN** — caution in pregnancy/repro-age |

**Regimen Classification:** `INTERMITTENT_PULSE_ONLY` *(not `CHRONIC_DAILY_CANDIDATE` due to 15-PGDH colon tumor-suppressor liability + α1 hypotension/hERG alerts).*

## 6. Minimum-Cost De-Risking Gate
1. **MD/MM-GBSA:** 100–200 ns simulation in `PDB: 8CVN` monitoring `TYR151/SER138/LYS155` stability vs. `SW209415`.
2. **Wet-lab (~$2–5k):** Recombinant human 15-PGDH `IC50` (+`SW033291` control) + DSF thermal shift. **Go:** `IC50 <200 nM`, `ΔTm ≥+2 °C`.
3. **Safety/ADME:** Manual hERG (`IC50 >10 µM` or `>100×` 15-PGDH), α1/5-HT2A/D2/H1 panel, HLM `CLint`, CYPs, HepG2, and `fu`. If `IC50 >1 µM`, pivot away from the fluorobenzoylpiperidine core or restrict to local intermittent dosing.

**Key Verified Citations:** `PMID: 6608355`, `2872314`, `32739642`, `7562938`, `6196551`, `6617728`, `26068857`, `33303683`, `37820010`, `41308124`, `40643509`, `42419638`, `42398271`, `42654074`, `15574495`, `16880406`; `doi:10.1358/dof.1984.009.08.69986`; `CHEMBL2106362`, `CHEMBL1293255`, `CHEMBL4061483`, `CHEMBL51`, `CHEMBL553331`, `CHEMBL2105444`, `CHEMBL2106778`, `CHEMBL5291721`, `CHEMBL1201862`; `PDB: 8CVN`, `2GDZ`; UniProt `P15428`; `AID 894`, `2429`, `2427`, `2407`.