# Tier 1 Primary Audit: Vafidemstat (`CHEMBL4802155`) × 15-PGDH (`CHEMBL1293255`)

**Overall Verdict:** `UNCERTAIN_NEEDS_DATA` *(with direct high-dose oral repurposing >2.5 mg/day classified `REJECTED_CLINICAL_SAFETY` due to KDM1A-driven thrombocytopenia)*  
**Regimen Classification:** `INTERMITTENT_PULSE_ONLY` at clinical CNS doses (`1.2 mg/day`, 5-days-on/2-days-off); **`REJECTED_CLINICAL_SAFETY`** for dose escalation ≥`4.0 mg/day` or unmonitored chronic daily high-dose exposure.

---

## 1. Executive Summary & Target-Match Critique

Vafidemstat (`ORY-2001`; `CAS 1357362-02-7`; PubChem `CID:66714983`; DrugBank `DB16446`; `UNII-LZ82JLT4UP`) is a Phase 2, orally bioavailable, brain-penetrant **irreversible dual KDM1A (LSD1) / MAO-B inhibitor** developed by Oryzon Genomics S.A. for neuropsychiatric disorders. This docking hit against **15-hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, UniProt `P15428`, `CHEMBL1293255`)** is **computationally novel** (`max_tanimoto = 0.2609`, zero published links to `15-PGDH`) and displays favorable physicochemical properties (`MW 336.4`, `XLogP 2.2`, `TPSA 86.2 Å²`, `QED 0.6898`).

However, **two major translational barriers block straightforward clinical repurposing**:
1. **Mechanism-of-action / cofactor mismatch:** Vafidemstat's *trans*-2-phenylcyclopropylamine (TCP) warhead is a **mechanism-based covalent suicide inhibitor of FAD-dependent amine oxidases** via cyclopropyl ring opening onto the flavin cofactor (`PMID:32469975`). `15-PGDH` is an **`NAD+`-dependent short-chain dehydrogenase/reductase (SDR)**, not a flavoprotein, so covalent suicide inactivation cannot occur. Any binding must be strictly reversible and non-covalent.
2. **Hard PK/PD exposure ceiling set by on-target thrombocytopenia:** At the tolerated Phase 2 regimen (`1.2 mg/day` Mon–Fri), interpolated steady-state free plasma exposure is only **`Cmax,u ≈ 1.54 nM`** (`fu = 0.029`). Human dose escalation is capped at **`MTD = 2.5 mg/day`** (`Cmax,u = 4.30 nM`, `-21%` mean platelets) and **`MID = 4.0 mg/day`** (`Cmax,u = 9.46 nM`, **`>50%` platelet drop in 3/3 subjects**, `PMID:33755924`). Reaching `50–80%` reversible `15-PGDH` occupancy at the docking-implied `Kd` (`43.2–83.3 nM`) would require **`43–333 nM` free (`~34–260 mg/day`!)**—**`4.5–35×` above the platelet-depleting MID**.

Without wet-lab human `15-PGDH` enzymatic validation (`IC50`/`Ki`) and MD verification (`md_verdict: null`), this candidate cannot advance as a repurposing lead; it merits at most a **low-cost biochemical counterscreen** (to rule in/out unexpected sub-`5 nM` reversible potency) or **TCP-warhead-free scaffold hopping**.

---

## 2. Chemical Identity, Docking Pose & Target Structure

| Parameter | Value / Identifier | Source |
| :--- | :--- | :--- |
| Name / Code / INN | Vafidemstat (`ORY-2001`, `vafidemstat [INN]`) | PubChem / ChEMBL |
| Identifiers | `CHEMBL4802155` · `CID:66714983` · `CAS 1357362-02-7` · `DB16446` · `DTXSID501385171` | PubChem / DrugBank |
| InChIKey | `XBBRLCXCBCZIOI-DLBZAZTESA-N` | PubChem |
| IUPAC Name | `5-[[[(1R,2S)-2-(4-phenylmethoxyphenyl)cyclopropyl]amino]methyl]-1,3,4-oxadiazol-2-amine` | PubChem |
| Formula / MW / Charge | `C19H20N4O2` / `336.4 g/mol` (calc. `336.39`) / `0` | PubChem |
| Lipophilicity / Polarity | `XLogP = 2.2` · `TPSA = 86.2 Å²` · `HBD = 2` · `HBA = 6` · `RotB = 7` · `HA = 25` | PubChem |
| Docking Score | Consensus `-10.047 kcal/mol` (conf1 `-10.178`, conf2 `-9.917`); `QED 0.6898` | Task JSON |
| MD Status | Not run (`md_verdict: null`, `RMSD: null`, `interaction kcal: null`) | Task JSON |
| Contacted Residues | `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A` (`16` total, `2` polar) | Task JSON |

**Structural Assessment (`P15428`; PDB `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`, `12YV`):** UniProt `P15428` defines `TYR151` as the catalytic proton acceptor, `SER138` and `GLN148` as key substrate-binding residues (mutagenesis at `GLN148`, `TYR151`, or `LYS155` abolishes/reduces activity), and `NAD+` motifs spanning `12–20`, `36–37`, `63–65`, `91`, `151–155`, and `186–188`. While the docked pose contacts `GLN148_A`, `NAD302_A`, and hydrophobic pocket walls (`LEU139`, `ALA140`, `ILE190`, `LEU191`, `ILE194`, `PHE185`), it records **only 2 polar contacts** and lacks reported contacts with catalytic **`SER138`** or **`TYR151`**, consistent with hydrophobic π-packing by the `4-(benzyloxy)phenyl` tail rather than confirmed catalytic-triad hydrogen bonding.

**Benchmark Comparison (`CHEMBL1293255`, 476 entries):** Reference `15-PGDH` inhibitor **`SW033291`** (`CID:3337839`, `C21H20N2OS3`, `MW 412.6`, `XLogP 5.7`, `TPSA 132 Å²`, `PMID:26068857`) is far more lipophilic/polar and structurally unrelated; ChEMBL potent hits include thiazolidinediones such as `CHEMBL1800139` (`IC50 = 8.0 nM`), `CHEMBL1800140` (`19.0 nM`), and `CHEMBL1800138` (`25.0 nM`), matching the low `max_tanimoto = 0.2609`. Note the `15-PGDH` geroscience rationale is validated preclinically in aged sarcopenia (`PMID:33303683`), cartilage regeneration (`PMID:41308124`), and GLP-1-associated muscle recovery (`PMID:42228536`), with no clinical small-molecule `15-PGDH` inhibitors yet approved (ClinicalTrials.gov lists mainly vitamin D/fish oil/observational studies).

---

## 3. PubMed / EuropePMC Novelty & Primary Pharmacology

| Query / Scope | Hits | Key Verified Findings |
| :--- | :---: | :--- |
| `("vafidemstat" OR "ORY-2001") AND ("15-PGDH" OR "HPGD" OR "PGE2")` | **0** | No direct or indirect published link (PubMed & EuropePMC) |
| `("KDM1A" OR "LSD1") AND ("15-PGDH" OR "HPGD" OR "15-hydroxyprostaglandin")` | **0** | No PubMed evidence of class crossover |
| `("oxadiazole" OR "cyclopropylamine") AND ("15-PGDH" OR "HPGD")` | **0** | Novel chemotype hypothesis |
| TCP / MAO-B class + `15-PGDH` | **1** | `PMID:7008090` (1980) = false positive (TCP used as PGI2 synthase blocker in `15-PGDH`-negative cells) |
| `1357362-02-7` (CAS) in PubMed | **0** | All clinical literature indexes by INN/code |
| `("vafidemstat" OR "ORY-2001") AND aging/muscle/fibrosis` | **2** | `PMID:32469975` (SAMP8 accelerated-aging cognition), `PMID:40104333` (PMS) — unrelated to `15-PGDH`/sarcopenia |

**Verified Target & Off-Target Pharmacology:**
- **Primary biochemical potency (`PMID:32469975`, DOI `10.1371/journal.pone.0233468`):** Pure recombinant **KDM1A `IC50 = 101 ± 40 nM`** (`kinact/Ki = 14,509 M⁻¹s⁻¹`; covalent FAD ring-opening adduct confirmed by UV-Vis & MALDI-TOF MS; does not bind free FAD). **MAO-B `IC50 = 73 ± 34 nM`**. Cellular THP-1 **KDM1A TE `EC50 ≈ 1 nM`** (24 h chemoprobe assay) and **CD11B induction `EC50 = 21 nM`**. *(Note: Secondary ChEMBL/PubChem review extractions list lower KDM1A/LSD1 `IC50` values—`AID 1872409`: `0.14 nM` [`PMID:35101649`]; `AID 1964559`/`2067108`: `1.6 nM` [`PMID:36537915`, `PMID:38043489`]; `AID 1974569`: `20 nM` [`PMID:37086699`]; `AID 2098711`: MAO-B `73 nM` [`PMID:38214982`]—reflecting assay/preincubation differences inherent to irreversible inhibitors.)*
- **Selectivity panels at `10 µM` (`PMID:32469975`):** 19-target epigenetic panel: **all `<15%` inhibited**. 86-target CEREP pharmaceutical panel: only **MAO-B (`94%`)** and **imidazoline I2 receptor (`71%`)** exceeded `50%`; **MAO-A = `37%`** inhibited at `10 µM`.
- **In vivo selectivity dissociation (`PMID:33755924`):** Despite near-equipotent *in vitro* KDM1A and MAO-B `IC50` values, **no platelet MAO-B inhibition** was detected ex vivo across human clinical doses (`0.2–4.0 mg/day`), whereas **PBMC KDM1A TE reached `~70–90%`**.

---

## 4. Human Oral PK, Free-Concentration Math & Clinical Safety

### A. Quantitative Human Oral PK (`EudraCT 2015-003721-33`; `PMID:33755924`, `PMC7985749`, `N=110`)
- **Absorption & `%F`:** Rapid oral absorption (`tmax ≈ 0.9–2.8 h` SAD; `1.2–2.3 h` MAD D5 at ≥`0.6 mg`). **Absolute human oral bioavailability (`%F`) is not publicly reported.** ChEMBL/PubChem `AID 2098712` (plasma `t½`) has no posted value.
- **Distribution & Protein Binding:** Plasma fraction unbound **`fu = 0.029`** (`97.1%` bound; equilibrium dialysis, HTDialysis). Apparent `Vd/F = 203–260 L` (Table 2; article prose cites `150 L`), `CL/F = 5.34–7.20 L/h`, terminal **`t½ = 20–28 h`** (MAD `20–23 h`), accumulation ratio `RAC = 1.79–1.92` (steady state by days 5–7).
- **Clearance / First-Pass Metabolism:** Quantitative human CYP/UGT/SULT reaction phenotyping and mass-balance metabolite data are **unpublished** (key data gap). Slight supra-proportional exposure increase ≥`2.5 mg/day` MAD suggests possible saturation of clearance/absorption.
- **CNS / BBB Penetration:** Single-dose CSF substudy (`2 mg` and `4 mg`, `n=3`/timepoint): `CSF` `169.7–239.4 pg/mL` (`0.50–0.71 nM`) at `2 mg` and `387.3–733.8 pg/mL` (`1.15–2.18 nM`) at `4 mg`; **`CSF/plasma_u = 0.69–0.92` (mean `0.81`)**, indicating excellent BBB penetration and minimal efflux.

| Human MAD Day 5 Regimen | `Cmax,ss` (ng/mL) | `Cmax,ss` Total (nM) | `Cmax,u` Free (nM)* | `Cavg,u` (nM)* | `AUC0–t,ss` (ng·h/mL) | `t½` (h) | Platelet / Clinical Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `0.2 mg/day` (`n=6`) | 2.32 | 6.9 | **0.20** | 0.14 | 37.69 | 22 | No PLT change |
| `0.6 mg/day` (`n=6`) | 7.65 | 22.7 | **0.66** | 0.41 | 113.68 | 22 | Phase 2 low (`ETHERAL-US`) |
| `1.0 mg/day` (`n=6`) | 14.11 | 41.9 | **1.22** | 0.71 | 198.74 | 23 | No PLT change |
| **`1.2 mg/day`** *(interp.)* | **~17.9** | **~53.2** | **~1.54** | **~0.86** | **~239** | **~23** | Phase 2 (`PORTICO`, `REIMAGINE`); `~70–80%` KDM1A TE |
| `1.5 mg/day` (`n=6`) | 23.61 | 70.2 | **2.04** | 1.07 | 298.69 | 22 | Mean PLT **`-11%`** (192 h), rebound `+15%` |
| **`2.5 mg/day` MTD** (`n=6`, young) | 49.92 | 148.4 | **4.30** | 2.28 | 634.21 | 22 | Mean PLT **`-21%`** (192 h), rebound `+18%` |
| `2.5 mg/day` (`n=3` active, older†) | 41.00 | 121.9 | **3.53** | 1.59 | 442.23 | 23 | Comparable PK in older adults |
| **`4.0 mg/day` MID** (`n=3`) | 109.73 | 326.2 | **9.46** | 3.57 | 994.50 | 20 | **PLT `<50%` baseline in 3/3 subjects** (240–264 h) |

*\*Calculated with `MW = 336.4` and `fu = 0.029`; `Cavg,u = (AUC0–t,ss / 24) / 336.4 × 1000 × 0.029`. †Note minor source-table discrepancy: `PMC7985749` text reports `n=3` active at `2.5 mg/day` while Table 2 header prints `n=6`.*

### B. Free-Concentration vs Predicted `15-PGDH` Affinity Math

Converting the docking score thermodynamically (`ΔG = RT ln Kd`, caveat: docking scores carry typical **`±2 kcal/mol`** error and are not true `ΔG_bind`):
- Consensus **`-10.047 kcal/mol`** → **`Kd = 43.2 nM` (298 K)** or **`83.3 nM` (310 K)** (conf1/conf2 range: `34.6–102.8 nM`).

| Assumed Reversible `15-PGDH` `Ki` | Occ. @ `1.2 mg/day` (`1.54 nM` free) | Occ. @ `2.5 mg/day` MTD (`4.30 nM` free) | Occ. @ `4.0 mg/day` MID (`9.46 nM` free) | Free `[L]` Needed for `50% / 80%` Occ. |
| :--- | :---: | :---: | :---: | :---: |
| `10 nM` *(optimistic)* | `13.3%` | `30.1%` | `48.6%` | `10 / 40 nM` (`116 / 464 ng/mL` tot.) |
| **`43.2 nM`** *(dock 298 K)* | **`3.5%`** | **`9.1%`** | **`18.0%`** | **`43.2 / 173 nM`** (`501 / 2,004 ng/mL` tot.) |
| **`83.3 nM`** *(dock 310 K)* | **`1.8%`** | **`5.0%`** | **`10.3%`** | **`83.3 / 333 nM`** (`966 / 3,865 ng/mL` tot.) |
| `1,000 nM` *(weak hit)* | `0.2%` | `0.4%` | `0.9%` | `1,000 / 4,000 nM` |

**Interpretation:** Even at the platelet-depleting `MID` (`4.0 mg/day`), unbound `Cmax,u` is **`4.6–8.8×` below `Kd`** (`10–18%` occupancy). Achieving `80%` reversible `15-PGDH` inhibition requires **`173–333 nM` free (`~112–216×` above `1.2 mg/day` `Cmax,u`)**, which is **clinically unattainable** with intact vafidemstat because KDM1A/GFI1 disruption depletes platelets at `9.5 nM` free. Only an extraordinarily potent, experimentally confirmed `Ki ≤ 1.5 nM` could achieve ≥`50%` occupancy at `1.2 mg/day`.

### C. Clinical Safety, Trials & Risk Matrix

| Safety Domain | Status / Quantitative Evidence | Source |
| :--- | :--- | :--- |
| **Phase 2b `PORTICO` (`NCT04932291`, N=211, BPD)** | `1.2 mg/day` Mon–Fri × 12 wk + 2 wk placebo run-out. Missed primaries (`CGI-S A/A` `-0.16`, `p=0.2266`; `BPDCL` `-3.44`, `p=0.3839`); nominal secondary gains (`BEST` `p=0.026`; `STAXI-2 Trait` `p=0.0071`). Deaths `0/106` vs `0/104`; SAE `1/106` (kidney infection) vs `0/104`; AEs ≥5%: headache `13` vs `17`, tension headache `5` vs `6`, nasopharyngitis `9` vs `18` | ClinicalTrials.gov |
| **Phase 2a `REIMAGINE` (`PMID:39936839`, N=32)** | `1.2 mg/day` 5-on/2-off × 8 wk. `0` SAEs, `0` safety dropouts; `43` drug-related mild ARs (`15` pts), incl. **`1/32` mild spontaneously resolved thrombocytopenia**; reduced C-SSRS suicidal ideation in BPD | `PMC12047063` |
| **Other Phase 2 Trials** | `NCT03867253` (`ETHERAL-US`, AD, `0.6`/`1.2 mg`, N=24, no posted results); `EudraCT 2017-002838-23` (MS), `2017-004893-32` (AD), `2018-002140-88`, `2019-001436-54`, `2020-001618-39` (COVID-19). Review notes `1.0%` SAE parity vs placebo across 7 Phase 2 trials and FDA clearance for Phase 3 BPD | `PMID:33755924`, `PMID:41181218` |
| **Hematologic / On-Target DLT** | **Dose-limiting thrombocytopenia** via KDM1A–GFI1 axis: `-11%` (`1.5 mg`), `-21%` (`2.5 mg`), **`>50%` drop in 3/3 (`4.0 mg`)**. Nonclinical NOAEL: rat `0.200 mg/kg`, dog `0.075 mg/kg` | `PMID:33755924`, `PMID:32469975` |
| **hERG / QT / ECG / DILI** | No clinical ECG/vital-sign/biochemistry/urinalysis abnormalities (`0.2–4.0 mg/day`, N=110); **no dedicated published hERG `IC50`, TQT, or CYP/DDI package** | `PMID:33755924` |
| **FDA Warnings / Black-Box / Withdrawn** | None (unapproved investigational NCE; openFDA label 404; ChEMBL `drug_warnings = []`) | ChEMBL / openFDA |
| **MAO / Tyramine / Serotonin** | In vivo MAO-B inhibition absent in humans (`0.2–4.0 mg`); weak MAO-A (`37%` @ `10 µM`). Caution persists if dosed higher or co-administered with serotonergic agents | `PMID:33755924`, `PMID:32469975` |
| **Reproductive / Oncogenicity / `PGE2` Risk** | KDM1A is essential for embryogenesis/hematopoiesis; no published GLP carcinogenicity/teratogenicity data. Separately, chronic systemic `15-PGDH` inhibition raises `PGE2` (theoretical GI/neoplasia risk; favors intermittent/local dosing) | `PMID:32469975`, `PMID:26068857` |

---

## 5. Commercial Access, IP & Recommended Next Steps

- **Regulatory / Access Status:** Investigational **Phase 2/Phase 3-ready NCE** — **NOT FDA/EMA-approved, NOT OTC, NOT a cheap generic**.
- **CAS & Lab Vendors:** `CAS 1357362-02-7` is available solely as a **research chemical** from **`34` PubChem-listed chemical vendors** (e.g., AA Blocks, BLD Pharm, Adooq BioScience, CymitQuimica, Molport, DC Chemicals, Glixx Labs).
- **Patent / FTO Note:** Oryzon Genomics S.A. holds issued/pending patent families cited in `PMC7985749` (`WO2012/013728`, `WO2017/158136`, `WO2017/212061`, `WO2019/025588`), covering composition-of-matter/uses for `XBBRLCXCBCZIOI-DLBZAZTESA-N`.

**Decision-Gating Next Steps:**
1. **Do NOT prioritize direct human repurposing** for `15-PGDH` modulation unless sub-`2 nM` potency is demonstrated experimentally.
2. **Low-cost biochemical gate:** Run a single `10`-point recombinant human `15-PGDH` (`P15428`) enzymatic `IC50` assay (with `SW033291` positive control, ± preincubation to verify non-covalency) using commercial `CAS 1357362-02-7`. **Stop rule:** discontinue if `IC50 > 50 nM`.
3. **If active (`IC50 ≤ 100 nM`):** Run ≥`100 ns` explicit-solvent MD on PDB `2GDZ`/`9PFL` to verify stability near `TYR151`/`SER138`/`GLN148`, then **medicinal chemistry redesign replacing the TCP/FAD warhead** to eliminate KDM1A-driven thrombocytopenia and exit Oryzon patent claims.