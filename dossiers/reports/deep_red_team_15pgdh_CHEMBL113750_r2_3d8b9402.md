<!-- task_key=deep_red_team:15pgdh_CHEMBL113750:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier (Tier 6, Round 2): `CHEMBL113750` vs. 15-PGDH (`CHEMBL1293255`)

**Verdict: `DOWNGRADE_RISK`** *(Downgraded from Round 1 `PROMISING_NOVEL`)*  
**Identity:** `4-benzyl-1-[3-(1H-indol-5-yl)prop-2-yn-1-yl]piperidine` | SMILES: `C(#Cc1ccc2[nH]ccc2c1)CN1CCC(Cc2ccccc2)CC1` | InChIKey: `BNDIBKWJLYSUCC-UHFFFAOYSA-N` | Formula: `C23H24N2` | Phase: Catalog (`max_phase: null`; 0 ClinicalTrials.gov records)  
**Target:** Human 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (`HPGD`, UniProt `P15428`, `HGNC:5154`, `CHEMBL1293255`, PDB `2GDZ`, 1.65 Å, `PMID:21072165`)  
**Data-access note:** PubChem PUG REST returned `HTTP 429` both in pre-fetch and live retry; physicochemical and bioactivity records below are independently verified via ChEMBL REST, UniProt, RCSB PDB, EuropePMC, ClinicalTrials.gov v2, and patent indices.

---

## Executive Summary

Round 1 flagged `CHEMBL113750` as `PROMISING_NOVEL` based on low similarity to known 15-PGDH chemotypes (`max_tanimoto = 0.1519`), a single weak NMDA readout (`15 uM`), an MD-stable pose (`STABLE_BINDER`, `RMSD = 1.975 Å`, `-36.79 kcal/mol`), and `NAD302` contact. **Tier 6 red-teaming refutes that benign risk profile on four independent fronts:**

1. **Public-domain prior art / no CoM patentability (but NOT a `PATENT_BLOCK`):** `CHEMBL113750` was disclosed in 2000 by Warner-Lambert/CoCensys (`PMID:10978188`). Late-1990s piperidine NMDA patents have expired, and active 15-PGDH patents (`US11345702B1`, `WO2021151014A1`, `WO2024158931A1`, `WO2023137353A1`, `WO2021236779A1`) center on distinct carboxamide or sulfinyl-heteroaryl scaffolds. Composition-of-matter (CoM) IP on the parent itself is unavailable; only method-of-use FTO friction remains.
2. **Severe close-analog polypharmacology cliff (`>=0.70` Tanimoto) & ChEMBL curation error:** A single +1 CH2 spacer (`CHEMBL114514`, 80.77%) boosts functional NR1A/2B potency **24×** (`IC50 = 630 nM`). A single indole→indazole bioisostere swap (`CHEMBL114644`, 70.91%) boosts functional NR1A/2B **39×** (`IC50 = 380 nM`) and exhibits **human GluN2B `Ki = 11.0 nM`, sigma-2 `Ki = 11.0 nM`, and sigma-1 `Ki = 26.0 nM`** (`PMID:37580890`).
3. **Classic cationic amphiphilic drug (CAD) / hERG / CNS / MBI liability with zero safety data:** `CHEMBL113750` and all 40 ChEMBL analogs (`>=50%` Tanimoto) have **0 records** for hERG, CYP3A4, CYP2D6, MAO-A/B, or 15-PGDH. Reference 4-benzylpiperidine drugs exhibit potent hERG block (`17.8–1,995 nM`), placing the projected Redfern safety margin below `30×` across realistic potency scenarios. The aryl-propargylamine motif adds CYP mechanism-based inactivation (MBI) and reactive-metabolite/DILI risk.
4. **Target-engagement & on-target aging biology gaps:** Docking contacts omit the catalytic triad (`Ser138`/`Tyr151`/`Lys155`), and chronic systemic 15-PGDH inhibition carries documented GI/colon carcinogenesis and EMT risks (`PMID:16880406`, `PMID:27864128`, `PMID:36288851`).

---

## 1. Patent Landscape, Prior Art & Freedom-to-Operate (FTO)

| Patent / Prior Art | Assignee / Authors | Priority / Status | Core Scaffold vs. `CHEMBL113750` | FTO Impact |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL1133639` (`PMID:10978188`, `DOI:10.1021/jm000023o`) | Wright et al., Warner-Lambert / CoCensys | Published 2000 (*J. Med. Chem.* 43:3408) | Exact 1-(heteroarylalkynyl)-4-benzylpiperidine series incl. `CHEMBL113750` | **Destroys CoM novelty** for parent; pure prior art |
| `US6124317`, `US6124323`, `US6130222`, `US6046213` | Warner-Lambert / CoCensys (Pfizer) | Filed mid/late 1990s (**Expired**) | Substituted 4-benzylpiperidine NMDA antagonists | Expired (>20 yr); no active CoM block |
| `WO2003010159A1` | Richter Gedeon | Published 2003 (**Expired/lapsed era**) | Piperidine NR2B antagonists | Expired; non-15-PGDH indication |
| `US11345702B1` / `WO2021151014A1` (`CHEMBL5729136`) | Myoforte Therapeutics / Epirium Bio | Prio. Jan 2020; Issued May 2022 (**Active**) | 5,6-/6,6-fused bicyclic **carboxamides** (e.g., `CHEMBL5915247`: `O=C(c1ccc2c(ccn2-c2cccc(Cl)c2)c1)N1CCCCC1`, `IC50 = 0.5 nM`; Cmpd A-32/A-70) | **Low CoM overlap** (neutral amide, no alkyne/4-benzyl), **moderate MoU caution** |
| `WO2024158931A1` | Epirium Bio, Inc. | Published 2024 (**Active**) | PGDH inhibitors & methods for muscle/sarcopenia disorders | **Method-of-use FTO review required** |
| `WO2021236779A1` | Rodeo Therapeutics / UT System (Amgen acq. 2021) | Published 2021 (**Active**) | Sulfinyl-thienopyridine / benzothiophene / quinoxaline SDR modulators (cf. `SW033291`/`CHEMBL4061483`) | Distinct chemotype; low CoM overlap |
| `WO2023137353A1` | Ventyx Biosciences, Inc. | Published Jul 2023 (**Active**) | Heterocyclic 15-PGDH inhibitors (IBD/ulcerative colitis) | Check full Markush claims (no exact benzylpiperidine-alkyne hit) |
| `WO2023088425A1` / `PMID:40104792` | Various (*ACS Med. Chem. Lett.* 2025 highlight) | 2023–2025 (**Active**) | 5,6-/6,6-fused bicyclic/azaindole modulators (`CHEMBL6151495`, `IC50 = 0.05 nM`) | Distinct biaryl-alcohol core; low CoM overlap |

**FTO Conclusion:** No active patent explicitly claims `4-benzyl-1-[3-(1H-indol-5-yl)prop-2-yn-1-yl]piperidine` for 15-PGDH; Google Patents full-text pairing of `"15-PGDH"` with `"benzylpiperidine"`/`"prop-1-ynyl"`/`"alkynyl"` returned no explicit hits (only generic Markush definitions of alkynyl/propargyl). However, parent CoM is unpatentable (anticipated by `PMID:10978188`), and **novel analogs moving toward amide linkers or azaindoles risk infringing `US11345702B1` / `WO2023088425A1`**. Counsel claim-charting is required before MoU filing.

---

## 2. ChEMBL Close-Analog Selectivity (`>=0.70` Tanimoto) & Curation Audit

ChEMBL similarity search from `CHEMBL113750` returned **`3` compounds at `>=0.70`**, **`15` at `>=0.60`**, and **`40` at `>=0.50`** (`0` clinical candidates; `0` records across `CHEMBL1293255` [15-PGDH], `CHEMBL240` [hERG], `CHEMBL340` [CYP3A4], `CHEMBL289` [CYP2D6], `CHEMBL1951` [MAO-A], `CHEMBL2039` [MAO-B], `CHEMBL220` [AChE], `CHEMBL228` [SERT], `CHEMBL238` [DAT], or `CHEMBL217` [human D2]).

| ChEMBL ID | Tanimoto | Modification vs. Parent | ALogP / PSA / MW | Key Verified Bioactivities (nM) | Source |
| :--- | :---: | :--- | :---: | :--- | :--- |
| `CHEMBL113750` | 100.0% | Parent (5-indolyl-C≡C-CH2-pip-Bn) | 4.47 / 19.03 / 328.46 | NR1A/2B\* `IC50 = 15,000` (`pChEMBL 4.82`); 2A/2C `>100,000` | `CHEMBL1133639` (`PMID:10978188`) |
| `CHEMBL114514` | **80.77%** | +1 CH2 spacer (but-1-yn-1-yl) | 4.86 / 19.03 / 342.49 | NR1A/2B\* `IC50 = 630` (**24×**; `pChEMBL 6.20`); 2A/2C `>100,000` | `CHEMBL1133639` (`PMID:10978188`) |
| `CHEMBL114644` | **70.91%** | 5-indole → 5-indazole (1× CH→N) | 3.87 / 31.92 / 329.45 | NR1A/2B `IC50 = 380` (**39×**); **hGluN2B `Ki = 11.0`**; **sigma-1 `Ki = 26.0`**; **sigma-2 `Ki = 11.0`**; **meas. `LogD7.4 = 4.17`** | `CHEMBL1133639` & `CHEMBL5360654` (`PMID:37580890`) |
| `CHEMBL117533` | 69.09% | Regioisomer indole +1 CH2 | — | NR1A/2B\* `IC50 = 6,100` | `CHEMBL1133639` |
| `CHEMBL116223` | 65.52% | 2-thio-benzimidazole +1 CH2 | — | NR1A/2B\* `IC50 = 16.0` (`pChEMBL 7.80`) | `CHEMBL1133639` |
| `CHEMBL117260` | 65.52% | Benzimidazolone +1 CH2 | — | NR1A/2B\* `IC50 = 5.3`; **α1 `IC50 = 500`**; **rat D2 `IC50 = 2,600`**; 6-OHDA rat **MED `10 mg/kg PO`** | `CHEMBL1133639` (`PMID:10978188`) |
| `CHEMBL5435626` | 64.91% | Indazole isomer | — | GluN2B `Ki = 53`; **sigma-1 `Ki = 12`**; sigma-2 `Ki = 520` | `CHEMBL5360654` (`PMID:37580890`) |
| `CHEMBL79904` | 61.54% | 4-OH-phenyl (phenol parent) | — | NR1A/2B `IC50 = 100`; α1 `IC50 = 1,500`; rat D2 `IC50 = 1,700` | `CHEMBL1132273` (`PMID:10395488`) |
| `CHEMBL5403196` | 61.02% | N-Me-indazole +1 CH2 | — | GluN2B `Ki = 136`; **sigma-1 `Ki = 23`**; **sigma-2 `Ki = 63`** | `CHEMBL5360654` (`PMID:37580890`) |

*\*ChEMBL curation bug detected:* `CHEMBL1133639` assay text reads `"NR1A/2AB"` (typo for **NR1A/2B**, confirmed by `PMID:10978188`), which ChEMBL erroneously mapped to `CHEMBL2015` (NMDA 1/GluN1) for `CHEMBL113750`/`CHEMBL114644` and `CHEMBL401` (NMDA 2C) for `CHEMBL114514`. The `15 uM` readout therefore represents **GluN2B (ifenprodil-site) negative allosteric modulation**, not GluN1 antagonism.

**SAR Takeaway:** Single-atom changes in this exact privileged `4-benzylpiperidine` scaffold trigger **24–1,364× shifts** onto **GluN2B (`11 nM`), sigma-1 (`12–26 nM`), sigma-2 (`11–63 nM`), α1-adrenergic (`500 nM`), and D2 (`1.7–2.6 uM`)**. Moreover, sigma-2 ligands directly inhibit cardiac inwardly rectifying K+ channels (`PMID:17460149`), adding non-hERG cardiac repolarization risk.

---

## 3. Structural Alerts, Assay Interference & Target-Pose Audit

- **PAINS / Colloidal Aggregation:** Manual SMARTS inspection (no RDKit in runtime) finds **no canonical Baell PAINS motifs** (no rhodanine, catechol, quinone, enone, 2-aminothiazole, or hydroxamate). However, extreme lipophilicity (`ALogP = 4.47`, **projected `LogD7.4 ≈ 4.5–4.8`** calibrated from `CHEMBL114644` whose measured `LogD7.4 = 4.17` exceeded `ALogP = 3.87` by `+0.30`) raises **aqueous insolubility and colloidal aggregation** risk; detergent-shift verification (`±0.01% Triton X-100`) is mandatory.
- **Internal Aryl-Propargylamine (`-C≡C-CH2-N<`) — CYP MBI & DILI:** While distinct from terminal MAO-A/B suicide substrates (rasagiline/selegiline), **aryl-alkynes** are established alerts for **CYP3A4/CYP2D6/CYP2A6 mechanism-based inactivation (MBI)** via oxidative formation of reactive oxirene/ketene intermediates that alkylate heme or apoprotein (`PMID:15762770`, `PMID:17125252`, `PMID:19583257`), driving time-dependent DDIs and idiosyncratic DILI.
- **Unsubstituted `1H-Indole` Metabolism & Reactivity:** The C2/C3 bond of 5-substituted indoles is prone to CYP epoxidation/bioactivation and high clearance. In `CHEMBL5360654`, close indazole analogs retained only **`~67%` intact parent after 90 min** in NADPH-supplemented rat liver microsomes (`CHEMBL5417143`, `CHEMBL5435354`) and underwent **direct N1-glucuronidation** (`CHEMBL5435194`). `CHEMBL113750` (higher `LogD7.4`) likely faces rapid oxidative clearance (`CLint` high) plus reactive-metabolite alerts; **Ames ± S9** and **GSH-trapping** are required.
- **Cationic Amphiphilic Drug (CAD) / Phospholipidosis:** Tertiary `4-benzylpiperidine` (basic amine, class `pKa ~8.5–9.0`) + `ALogP = 4.47` (`TPSA = 19.03 Å²`) crosses classic **lysosomal trapping / drug-induced phospholipidosis (DIPL)** thresholds (`cLogP > 4`, basic `pKa > 7.5`; `PMID:23378628`, `PMID:15088636`, `PMID:17428028`), predicting high `Vss` and tissue accumulation upon chronic dosing.
- **15-PGDH Structural Audit (`P15428`, PDB `2GDZ`):** UniProt `P15428` confirms the catalytic triad `Ser138` / `Tyr151` (proton acceptor) / `Lys155` and essential substrate-binding `Gln148` (mutagenesis abolishes activity / reduces `NAD+` and `PGE2` affinity). `CHEMBL113750`'s contact list (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A`) hits `Gln148`, `NAD302`, and the hydrophobic lid (`Gly184–Phe185–Ile190–Ile194`) **without engaging `Ser138`/`Tyr151`/`Lys155`**, consistent with hydrophobic promiscuity (Round 1 docking dispersion = `0.925 kcal/mol`). Benchmark 15-PGDH inhibitors achieve **sub-nM potency** (`CHEMBL4061483` [SW033291]: `Ki = 0.1 nM`, `PSA = 61.97`, `QED = 0.38`; `CHEMBL4070789`: `Ki = 0.06 nM`, `PSA = 92.68`; `CHEMBL5915247`: `IC50 = 0.5 nM`, `HBD = 0`, neutral).

---

## 4. Quantitative PK, Free-Concentration (`Cmax,u`) & Safety-Margin Analysis

**No human or rodent PK, `fu,p`, or hERG `IC50` exists for `CHEMBL113750`.** Because `4-benzylpiperidine` is a privileged hERG pharmacophore, ChEMBL-verified reference compounds anchor the safety-margin math against Redfern's provisional **`>=30×` `hERG IC50 / Cmax,u` threshold** (`PMID:12667944`):

- **Reference hERG potencies (ChEMBL `CHEMBL240`):** `Eliprodil` (`CHEMBL28564`, Ph2): `17.8 nM` (`CHEMBL1201862`); `Ifenprodil` (`CHEMBL305187`, Ph2): **`100 nM`** (`CHEMBL1671772`, `AC50 = 670 nM`, `CHEMBL5291721`); `Donepezil` (`CHEMBL502`, Ph4): **`640–8,718 nM`** (`1,995 nM` `CHEMBL1671772`, `640 nM` `CHEMBL5046241`, `8,718 nM` `CHEMBL5036340`, `AC50 = 2,220 nM` `CHEMBL5291721`).

Assuming target engagement of `>=80%` at `Cmax,u ≈ 4 × IC50_15PGDH` and plausible `fu,p = 0.01–0.05` (lipophilic basic amine, `LogD7.4 ≈ 4.5–4.8`; `MW = 328.46 Da`):

| Scenario: Hypothetical 15-PGDH `IC50` | Required `Cmax,u` (`4 × IC50`) | Est. Total `Cmax` (`fu,p = 0.01–0.05`) | Margin vs. Ifenprodil-like hERG (`100 nM`) | Margin vs. Donepezil-like hERG (`640 nM`) | Margin vs. GluN2B/σ2 Analog Floor (`11 nM`) | Redfern `>=30×`? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **10 nM** *(optimistic, 100× weaker than SW033291)* | `40 nM` | `0.8–4.0 uM` (`263–1,314 ng/mL`) | **`2.5×`** | **`16×`** | **`0.28×`** | **FAIL** |
| **100 nM** *(solid hit)* | `400 nM` | `8–40 uM` (`2.6–13.1 ug/mL`) | **`0.25×`** | **`1.6×`** | **`0.028×`** | **FAIL** |
| **1,000 nM** *(typical unoptimized VS hit)* | `4,000 nM` | `80–400 uM` (`26–131 ug/mL`) | **`0.025×`** | **`0.16×`** | **`0.0028×`** | **FAIL** |

Even at a `10 nM` biochemical `IC50` and a benign `1,995 nM` donepezil-like hERG `IC50`, margin reaches `50×`—**leaving zero room for potency loss (`>=17 nM` fails `30×`!)**, while high BBB penetration (`TPSA = 19.03 Å²`, `MW = 328`) exposes CNS GluN2B/sigma-1/α1/D2 targets (risk of ataxia, dissociation, orthostatic hypotension).

---

## 5. Comprehensive FTO & Liability Matrix

| Liability Domain | Evidence / Anchor | Severity | Status / Action |
| :--- | :--- | :---: | :--- |
| **CoM Patentability** | Exact disclosure in Wright et al. 2000 (`PMID:10978188`) | **High (IP value)** | Unpatentable CoM; requires analog redesign |
| **FTO / Blocking Patents** | Warner-Lambert expired; `US11345702B1` / `WO2024158931A1` / `WO2023137353A1` distinct | **Low–Moderate** | MoU claim-chart review before muscle/sarcopenia filings |
| **Close-Analog Off-Targets** | `CHEMBL114644` (70.9%): GluN2B/σ2 `Ki = 11 nM`, σ1 `26 nM`; `CHEMBL117260`: α1 `500 nM`, D2 `2.6 uM` | **CRITICAL** | Screen `CHEMBL113750` on GluN2B, σ1/σ2, α1, D2 |
| **hERG / QT / Arrhythmia** | Class hERG `17.8–1,995 nM` (`CHEMBL305187`/`28564`/`502`); σ2 IK1 block (`PMID:17460149`) | **CRITICAL** | Automated + manual hERG patch clamp mandatory |
| **CYP MBI / DILI / Ames** | Aryl-alkyne (`PMID:15762770`, `17125252`) + unsubstituted indole; `~67%` RLM stability in analog | **High** | CYP3A4/2D6/2C9 TDI (`IC50` shift), GSH trap, Ames ±S9 |
| **DIPL / PK / CNS** | Projected `LogD7.4 ≈ 4.5–4.8`, basic `N`, `TPSA = 19.03 Å²` (`PMID:23378628`, `15088636`) | **High** | Kinetic/thermodynamic solubility, `fu,p`, HLM/RLM, DIPL |
| **On-Target 15-PGDH Carcinogenesis** | `HPGD` colon/lung tumor suppressor (`PMID:15574495`, `16880406`, `18593902`); YAP/EMT (`PMID:27864128`, `36288851`) | **High (chronic)** | Favor **pulse/time-bounded** dosing (cf. `MF-300` `NCT07921420` 24 wk) |
| **NLRP3 Counter-Screen** | Prior-round flag; 90 co-mentions in inflammaging context, no direct structural hit | **Low (portfolio)** | Run only *after* confirming 15-PGDH `IC50 < 1 uM` |

---

## 6. Clinical Translation Context & Go/No-Go Gate Protocol

Clinical validation of the target class is accelerating: Epirium Bio's oral 15-PGDH inhibitor **`MF-300`** completed Phase 1 SAD/MAD (`NCT07613684`, n=100, Oct 2025, healthy adults 18–65 & >65–75) and registered Phase 2b sarcopenia **`NCT07921420`** (est. n=225, ≥65 yr, **24-week QD**, `NOT_YET_RECRUITING`). Second-generation `(+)-SW209415` (`PMID:29472361`) and `SW033291` (`PMID:26068857`, `PMID:33303683`, 5–10 mg/kg IP) validate **time-bounded regenerative** utility, not indefinite lifelong dosing given `HPGD` tumor-suppressor biology (`PMID:16880406`, `PMID:27864128`).

**Mandatory Gating Cascade (kill-criteria before any medicinal chemistry or in vivo work):**
1. **Biochemical 15-PGDH (`HPGD`) `IC50` ± `0.01%` Triton X-100:** Kill if `IC50 > 500 nM` or `>3×` detergent shift (aggregation artifact). Confirm reversibility and `NAD+` competition mode.
2. **Immediate Liability Panel:** hERG manual patch clamp (`IC50 >= 10 uM` or `>=30×` over `Cmax,u`), GluN2B (`[3H]ifenprodil`), sigma-1/sigma-2, α1-adrenergic, D2, and MAO-A/B (`>=100×` selectivity vs. 15-PGDH `IC50`).
3. **ADME-Tox Gate:** CYP3A4/CYP2D6 TDI (`IC50` shift `<1.5×` ±NADPH), GSH trapping, HLM/RLM `CLint`, `fu,p`, thermodynamic solubility (`>=50 uM` pH 7.4), and Ames ±S9.
4. **Medicinal Chemistry Rescue (only if Gate 1 passes):** Replace the aryl-alkyne linker (remove MBI + rigid GluN2B vector), drive `LogD7.4` from `~4.6` to `<2.5` (add polar substituents / 4-OH piperidine, which lowered α1/D2 in `PMID:10978188`), and attenuate amine basicity while avoiding `US11345702B1` carboxamides.