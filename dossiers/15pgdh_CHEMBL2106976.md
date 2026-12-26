# Tier 1 Primary Audit — MILENPERONE (`CHEMBL2106976`) vs 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either chronic daily or intermittent pulse geroprotective use)  
**Audit Date:** 2026-12-26 | **Auditor Role:** OpenAgingLab Senior Scientific Auditor (Deep Research Pro)

---

## 1. Executive Summary & Chemical Identity

Milenperone (`R-34009` / `R 34,009`; Janssen, USAN 1977) is a discontinued **Phase 2 4'-fluoro-4-piperidinobutyrophenone / 5-chloro-benzimidazol-2-one neuroleptic antipsychotic** never approved by the FDA or EMA. Although consensus docking assigns a seemingly attractive score (`-10.169 kcal/mol`) against human 15-PGDH (`CHEMBL1293255`, UniProt `P15428`) with high scaffold novelty (`max_tanimoto = 0.2338`), translational pharmacology and clinical safety disqualify it as a repurposing candidate. First, **zero experimental evidence** links milenperone or any butyrophenone/benzimidazolone analog to 15-PGDH inhibition. Second, milenperone carries the **canonical cationic amphiphilic hERG (`KCNH2`) pharmacophore** and **dopamine D2 / 5-HT2A antagonist pharmacophore** (`PMID:9342550`) shared by structurally close analogs possessing **18–162 nM hERG IC50s**, **0.027–8.5 nM DRD2 Kis**, **FDA Black Box Warnings** (fatal QT/TdP for droperidol; 1.6–1.7× dementia mortality for haloperidol), acute dystonia/EPS, tardive dyskinesia, and endocrine disruption (milenperone rapidly elevates cortisol in dogs, `PMID:3090584`). Third, analog-scaled unbound human exposure at clinical anti-aggressive doses (`2 × 10 mg/day` PO) yields `Cmax,u ≈ 0.6–2.9 nM` — insufficient for 15-PGDH engagement (`Cmax,u / Kd,dock ≈ 0.02–0.08`) yet already saturating CNS D2 receptors and threatening the cardiac Redfern margin.

| Identifier / Property | Verified Value | Source |
| :--- | :--- | :--- |
| ChEMBL ID / Max Phase | `CHEMBL2106976` / Phase 2 (`oral=False`, `withdrawn_flag=False`, unapproved) | ChEMBL |
| PubChem CID / CAS / EC | `65489` / `59831-64-0` / `261-947-5` | PubChem |
| UNII / DrugBank / KEGG / NCI | `9GC5JKP4BD` / `DB20423` / `D02628` / `C66151` | PubChem, KEGG |
| InChIKey / DSSTox / Research Code | `DBESQBZOXMCXPV-UHFFFAOYSA-N` / `DTXSID60208560` / `R-34009` | PubChem |
| IUPAC Name | `6-chloro-3-[3-[4-(4-fluorobenzoyl)piperidin-1-yl]propyl]-1H-benzimidazol-2-one` | PubChem |
| Formula / MW / Heavy Atoms | `C22H23ClFN3O2` / `415.90 Da` (monoisotopic `415.15 Da`) / `29 HA` | ChEMBL, PubChem |
| LogP / TPSA / HBD / HBA / RotB | `ALogP 4.11` (`XLogP 3.7`) / `58.10 Å²` (`52.7 Å²` PubChem) / `1` / `4` / `6` | ChEMBL, PubChem |
| Ro5 Violations / QED / NP-likeness | `0` / `0.6163` (`0.62` ChEMBL) / `-1.70` (3 aromatic rings, synthetic) | ChEMBL, task |

---

## 2. Target Novelty, Binding Pose & Benchmark SAR (`15-PGDH`)

**Literature & Database Novelty:** PubMed, EuropePMC, ChEMBL, and PubChem BioAssay searches returned **0 hits** linking milenperone (or `R-34009`, `59831-64-0`) to 15-PGDH (`HPGD`), prostaglandin degradation, sarcopenia, or tissue regeneration. Checking all 8 close/classic butyrophenone and benzimidazolone analogs in ChEMBL (`CHEMBL1293255`) confirmed **0 bioactivity records** on human 15-PGDH. Thus, novelty is nominally high but entirely unvalidated (*in silico* only).

**Structural Biology & Docking Realism (`P15428`, 266 aa):** Key reference structures in RCSB PDB are `2GDZ` (1.65 Å, NAD+), `8CVN` (2.4 Å, SW209415), `8CWL` (2.9 Å, SW222746), `8FD8` (3.3 Å, NADH), `9PFL` (1.65 Å), and `9PFM` (1.88 Å). Canonical substrate/inhibitor recognition involves the catalytic proton acceptor **`Tyr151`**, substrate anchors **`Ser138`** and **`Gln148`**, and the NAD+ cofactor cleft (`12–20, 36–37, 63–65, 91, 151–155, 186–188`; UniProt `P15428`; `PMID:34641449`). Milenperone's docked pose (18 contacts, 6 polar) engages **`GLN148_A`**, **`NAD302_A`**, **`LEU139_A`**, **`ALA140_A`**, **`MET143_A`**, **`GLY184_A`**, **`PHE185_A`**, **`ILE190_A`**, **`LEU191_A`**, and **`ILE194_A`** — occupying the substrate/cofactor entry channel adjacent to the catalytic triad (`Ser138`/`Tyr151`/`Lys155`, though no direct `Tyr151` or `Ser138` contact is reported).

| Docking Metric | Value | Thermodynamic Conversion (298.15 K, `RT = 0.5925 kcal/mol`) |
| :--- | :--- | :--- |
| Conformer 1 / Conformer 2 | `-10.591` / `-9.747 kcal/mol` (`Δ = 0.844`) | `Kd,calc ≈ 17.2 nM` / `71.7 nM` |
| Consensus Score | `-10.169 kcal/mol` | `Kd,calc ≈ 35.2 nM` (`LE = 0.351 kcal/mol/HA`; `LLE_est ≈ 3.35` at `ALogP 4.11`) |
| Reference: SW033291 (`CHEMBL4061483`) | `CID 3337839`, MW `412.6`, `XLogP 5.7`, `TPSA 132 Å²` | **Measured:** `Ki = 0.1 nM` (`pChEMBL 10.00`), `IC50 = 2.2 nM` (`pChEMBL 8.66`) |

*Caveat:* Empirical docking scores frequently overestimate potency by 1–3 orders of magnitude, especially for flexible (`RotB = 6`), lipophilic (`ALogP = 4.11`) tertiary amines bridging hydrophobic subpockets (`LEU139/MET143/PHE185/ILE190/LEU191/ILE194`). By contrast, validated 15-PGDH regenerative inhibitors such as SW033291 (`PMID:26068857`, `PMID:33303683`) and soluble second-generation `(+)-SW209415` (`PMID:29472361`, `10,000×` higher solubility) represent far more polar, non-neuroleptic scaffolds (`TPSA 132 Å²` for SW033291 vs `52.7–58.1 Å²` for milenperone). Recent 2026 reviews underscore 15-PGDH's promise in sarcopenia and osteoarthritis (`PMID:43176735`, `PMID:43017731`), raising the bar for clean off-target safety in older adults.

---

## 3. Structural Pharmacology & Analog SAR (Regioisomeric Trap)

Milenperone is the **inverted regioisomer** relative to classic butyrophenones: it places the **4-fluorobenzoyl** group at piperidine **C4** and the **5-chloro-benzimidazol-2-one** on piperidine **N** via a propyl linker (`declenperone`, `CHEMBL2104228`, Tanimoto `75.9%`, is its exact des-chloro analog; `butanserin`, `CHEMBL1742433`, `62.5%`, swaps in a quinazoline-2,4-dione; `flumeridone`, `CHEMBL2107287`, `67.7%`, is the `5-F` analog of domperidone). Crucially, 3D conformational modeling (`PMID:9342550`) confirmed that **milenperone maps directly onto the spiperone/butyrophenone dopamine D2 antagonist pharmacophore**. Direct ChEMBL assay data for milenperone are sparse (`6` records total, all from `CHEMBL4651402` / PubChem `AID 1671498–1671500`): **SARS-CoV-2 `IC50 > 100,000 nM`** (4 replicates, inactive) and **Vero-E6 `CC50 = 32,400 nM` (`pCC50 = 4.49`)**. No ChEMBL mechanism, indication, DRD2, HTR2A, or hERG records exist for milenperone itself.

| Compound (`ChEMBL`, `CID`) | Scaffold Relation / Status | `DRD2` (`CHEMBL217`) | `HTR2A` (`CHEMBL224`) | `hERG` (`CHEMBL240`) | `15-PGDH` Records / Major Warnings |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Milenperone** (`CHEMBL2106976`, `65489`) | C4 4-F-benzoyl / N-propyl 5-Cl-benzimid-2-one; Phase 2 (abandoned) | ND (D2 model: `PMID:9342550`) | ND | ND *(pharmacophore positive)* | `0` / Unapproved; Vero `CC50 32.4 µM`; dog cortisol spike |
| **Declenperone** (`CHEMBL2104228`, `71744`) | Des-chloro milenperone (sim `75.9%`); Phase 2 | ND | ND | ND | `0` / Unapproved |
| **Benperidol** (`CHEMBL297302`, `16363`) | Swapped regioisomer; Phase 4 oral (EU) | `Ki = 0.027 nM` | `Ki = 1.2 nM` | ND (less QTc than haloperidol IV, `p=0.049`, `PMID:28791627`) | `0` / Acute dystonia (2/5 healthy men, `4 mg` PO) |
| **Droperidol** (`CHEMBL1108`, `3168`) | Tetrahydropyridine regioisomer; Phase 4 IV (`withdrawn_flag=True`) | `Ki = 0.802 nM` | `Ki = 0.738 nM` | `IC50 = 32.2–32.4 nM` (`77.3 nM`, `PMID:18349188`) | `0` / **FDA BBW: fatal QT/TdP** |
| **Domperidone** (`CHEMBL219916`, `3151`) | Identical **5-Cl-benzimid-2-one** ring; Phase 4 oral (ex-US) | `Ki = 0.88–1.3 nM` | `Ki = 11 nM` | `IC50 = 162 nM` | `0` / EU PRAC QT/sudden-death limits (`PMID:31325111`) |
| **Haloperidol** (`CHEMBL54`, `3559`) | Classic 4'-F-butyrophenone; Phase 4 oral (FDA 1967) | `Ki = 5.6–8.5 nM` | `Ki = 25–166 nM` | `IC50 = 28.1–32.0 nM` | `0` / **FDA BBW: 1.6–1.7× dementia mortality**; TdP |
| **Pimozide** (`CHEMBL1423`, `16362`) | Benzimid-2-one + bis-F-phenylbutyl; Phase 4 oral (FDA 1984) | `Ki = 1.4–12.0 nM` | ND | `IC50 = 18.0 nM` | `0` / Baseline/periodic ECG & TD warnings (FDA) |
| **Spiperone** (`CHEMBL267930`, `5265`) | Classic 4'-F-butyrophenone; Phase 2 | `Ki = 0.06–0.20 nM` | `Ki = 1.59–2.9 nM` | ND | `0` / Unapproved |

---

## 4. Quantitative Human Oral PK, Delivery & Free-Concentration Math

**Critical Data Gap:** **Zero human PK studies** (`%F`, `Cmax`, `AUC`, `fu`, `t1/2`, `CL`, `Vd`, CYP/UGT/SULT phenotyping) exist for milenperone in PubMed, EuropePMC, ChEMBL, KEGG, or openFDA. Three small 1984–1985 European clinical reports establish **oral activity at `5–10 mg` BID (`10–20 mg/day`)**:
- `PMID:2863777` (De Cuyper et al., 1985, *Neuropsychobiology* 13:1–6; `n=20` non-psychotic psychogeriatric patients, RCT): `2 × 5 mg/day` PO (3 wk) → `2 × 10 mg/day` PO (3 wk); significant reduction on Paranoid Belligerence Scale only at `20 mg/day`.
- `PMID:3900796` (De Cuyper et al., 1985, *Neuropsychobiology* 13:101–105; `n=21` oligophrenic patients, RCT): `2 × 10 mg/day` PO for 6 wk; non-significant trend vs placebo.
- `PMID:6146246` (Gelders et al., 1984, *Acta Psychiatr Belg* 84:151–159; `n=34` alcoholic/epileptic patients, 8-wk open label): low oral doses. *(No trials exist in ClinicalTrials.gov; both 2004 Cochrane reviews `PMID:15266428`/`15494985` found insufficient RCT evidence.)*

**Analog-Anchored PK Benchmark Table:**

| Parameter | **Milenperone** (Observed / Est.) | **Benperidol** (Measured, `PMID:7701049`, `3366499`) | **Droperidol** (`PMID:3963455`) / **Class Notes** |
| :--- | :--- | :--- | :--- |
| Oral Dose | `5–10 mg` BID (`10–20 mg/day` PO) | `6 mg` PO single dose (`n=13`) / `4 mg` PO (`n=5`) | `2.5 mg` IM/IV max initial (FDA label); `150 µg/kg` IV |
| Oral `%F` | **ND** *(class est. ~15–50%)* | **`40.2%` (tablet), `48.6%` (liquid)**; high variability | Domperidone has low `%F` via gut/liver first-pass (`PMID:33944662`) |
| `tmax` / `Cmax,total` | **ND** *(est. `~29 nM` @ `10 mg` PO scaled from benperidol)* | `2.7 h` / `7.3 ng/mL` (`19.1 nM`, tab); `1.0 h` / `10.2 ng/mL` (`26.7 nM`, liq) | Hepatic clearance dominates (`0.1%` urinary unchanged) |
| `t1/2` / `Vd` / `CL` | **ND** *(est. `~5–8 h`)* | `t1/2β = 4.7–5.8 h` (`7.65 h` volunteers); `Vd = 4.21–5.19 L/kg`; `CL = 0.50 L/(h·kg)` | Droperidol `t1/2β = 1.73 h` (`103.8 min`), `Vdβ = 2.04 L/kg`, `CL = 14.1 mL/min/kg` |
| First-Pass / CYP | **ND** *(likely oxidative N-dealkylation via CYP3A4/2D6)* | High first-pass suspected (`0.1 ± 0.007%` urinary unchanged) | Domperidone (`PMID:15327587`, `Km 11.9–12.4 µM`) & pimozide (`PMID:9580580`, `Km1 0.73 µM`) undergo N-dealkylation |
| CNS / BBB Penetration | **High** (lipophilic `ALogP 4.11`, `TPSA 52.7–58.1 Å²`, `HBD 1`, CNS-active) | High (neuroleptic; central D2 PET ligand) | High (contrast: domperidone has restricted BBB entry, `PMID:6756878`) |

**Free-Concentration Math (`Cmax,u` vs Predicted `Kd` & Off-Targets):**  
Linearly scaling benperidol's 6 mg PO tablet `Cmax` (`7.3 ng/mL`) to a `10 mg` milenperone dose (MW `415.90`) gives **`Cmax,total ≈ 29.3 nM`**. Assuming typical lipophilic basic-amine plasma protein binding (`fu = 0.02–0.10`):
- **At `10 mg` PO (clinical dose):** `Cmax,u ≈ 0.59–2.93 nM` → **`Cmax,u / Kd,dock(35.2 nM) = 0.017–0.083`** (**~2–8% theoretical occupancy** — sub-therapeutic even under the optimistic docking assumption, and **<1%** if real `IC50` is ≥350 nM).
- **At hypothetical `100 mg` PO (10× clinical dose, unviable):** `Cmax,total ≈ 293 nM`, `Cmax,u ≈ 23.4 nM` (at `fu = 0.08`), `Cmax,u / Kd,dock ≈ 0.66`.
- **Cardiac hERG Safety Margin (Redfern ≥30× rule):** Even *assuming* milenperone hits 15-PGDH at `Kd,dock = 35.2 nM` unbound, the class hERG `IC50` span (`18.0–162 nM`) yields **`IC50,hERG / Cmax,u(target) = 0.51–4.6×`** — failing the 30-fold torsadogenic margin by **6.5–59×**.
- **Delivery Workarounds:** Liposomal/sublingual/phytosome delivery cannot rescue an unacceptable intrinsic therapeutic index: boosting oral `%F` worsens peak-driven hERG block, CNS D2 blockade, and EPS/dystonia. (Only a heavily redesigned, peripherally restricted, non-basic derivative removing the hERG/D2 pharmacophores would avoid this trap — effectively requiring a new chemical entity rather than repurposing.)

---

## 5. Comprehensive Clinical Safety & Toxicology Assessment

| Safety Domain | Assessment | Evidence / Severity |
| :--- | :--- | :--- |
| **hERG / QT / TdP** | **CRITICAL (Class Showstopper)** | Retains tertiary piperidine amine (`pKa` est. `~7.5–8.5`) + fluorinated/chlorinated aromatics. Close analogs block hERG at `18–162 nM` (pimozide `18 nM`, haloperidol `28–32 nM`, droperidol `32–77 nM` w/ FDA BBW, domperidone `162 nM` w/ EU PRAC limits). |
| **CNS D2 / 5-HT2A / Motor** | **CRITICAL (Contradicts Sarcopenia)** | Pharmacophore superimposes on spiperone D2 model (`PMID:9342550`); peers show `Ki = 0.027–8.5 nM`. Drives EPS, acute dystonia (2/5 volunteers on `4 mg` benperidol, `PMID:3366499`), potentially irreversible tardive dyskinesia, sedation, and fall risk. |
| **Elderly Mortality** | **CRITICAL (Target Population)** | FDA Black Box Warning on haloperidol (and antipsychotics class-wide): **`1.6–1.7×` increased mortality** in elderly dementia-related psychosis. Unacceptable in healthy aging/sarcopenia trials. |
| **Endocrine / HPA Axis** | **HIGH (Verified for Milenperone)** | Directly caused **rapid, long-lasting plasma cortisol elevation** in conscious dogs (`PMID:3090584`), opposing anabolic muscle regeneration; D2 blockade also drives hyperprolactinemia. |
| **Cytotoxicity** | Low-Moderate at nM, Positive at µM | Vero-E6 48 h **`CC50 = 32.4 µM`** (`pCC50 = 4.49`, `CHEMBL4651402` / `AID 1671500`); `~920×` above `Kd,dock`, but `SI < 0.32` vs SARS-CoV-2. |
| **DILI / Genotox / CYP DDI** | **UNKNOWN (Data Gap)** | No published DILI, Ames, carcinogenicity, or CYP inhibition data for milenperone; peer substrates (pimozide/domperidone) carry strong CYP3A4/2D6 DDI liabilities driving fatal QT events. |

*Note on early pilot trials:* Small 1984–1985 studies (`n=20–34`, 6–8 wk, `PMID:2863777`, `PMID:3900796`, `PMID:6146246`) reported no major side-effect increases vs baseline/placebo, but lacked ECG/QTc monitoring, prolactin/cortisol labs, long-term tardive dyskinesia follow-up, and adequate statistical power — providing zero modern safety reassurance.

---

## 6. Commercial Availability, Regulatory Status & Patents

- **Regulatory / OTC Status:** **NOT approved, NOT OTC, NOT a cheap generic** in US/EU/global markets (`0` openFDA labels/NDCs/FAERS entries; `0` ClinicalTrials.gov studies). Development halted in Phase 2 after mid-1980s European trials.
- **Commercial Lab Availability (CAS `59831-64-0`):** **Available strictly as a research chemical** across PubChem's `75` Substance records (`SIDs`), including Biosynth (`FM26004`), AKos Consulting & Solutions (`AKOS040747166`), MolPort (`Molport-049-233-952`), Ambinter (`Amb22055869`), Mcule (`MCULE-8808914345`), ZINC (`ZINC538006`), and catalog codes `HY-121898`, `CS-0083625`, `T25813`, `TRC-M344300` (`5MG`/`50MG`).
- **Patent Landscape:** PubChem links `664` patent documents mentioning milenperone (earliest US applications sampled in PubChem xref list include `US-20010002404-A1`, `US-20010023254-A1`); composition-of-matter IP for the 1970s Janssen compound is long expired, though FTO is moot given clinical disqualifiers.

---

## 7. Recommendation & Next Steps

**Do NOT advance milenperone into cellular, *in vivo*, or clinical geroprotection studies.** While its lack of a direct `15-PGDH` assay leaves its biochemical `IC50` formally unmeasured, even a positive sub-100 nM hit would remain **clinically untranslatable** due to class-defining hERG/TdP cardiotoxicity, potent D2/5-HT2A neuroleptic toxicity, cortisol elevation (`PMID:3090584`), elderly mortality risk, and inadequate predicted free exposure (`Cmax,u / Kd,dock ≈ 0.02–0.08`). If computational curiosity warrants closure, a single-concentration (`10 µM`) cell-free recombinant 15-PGDH counter-screen may verify whether docking is a false positive — otherwise deprioritize entirely in favor of non-neuroleptic 15-PGDH scaffolds (e.g., `SW209415` series, `PMID:29472361`).

**Primary Verified References:** `CHEMBL2106976`, `CHEMBL1293255`, `CHEMBL4061483`, `CHEMBL297302`, `CHEMBL1108`, `CHEMBL219916`, `CHEMBL54`, `CHEMBL1423`, `CHEMBL267930`, `CHEMBL4651402`; PubChem `CID 65489`/`3337839`, `AID 1671498–1671500`; UniProt `P15428`; PDB `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`; `PMID:2863777`, `PMID:3900796`, `PMID:6146246`, `PMID:3090584`, `PMID:9342550`, `PMID:15266428`, `PMID:15494985`, `PMID:7701049`, `PMID:3366499`, `PMID:3963455`, `PMID:18349188`, `PMID:28791627`, `PMID:31325111`, `PMID:33944662`, `PMID:9580580`, `PMID:15327587`, `PMID:26068857`, `PMID:29472361`, `PMID:33303683`, `PMID:34641449`, `PMID:43176735`, `PMID:43017731`.