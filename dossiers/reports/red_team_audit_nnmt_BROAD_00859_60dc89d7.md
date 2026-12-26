<!-- task_key=red_team_audit:nnmt_BROAD_00859 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: `nnmt_BROAD_00859` — `(3R)-3-n-butylphthalide` vs. Human NNMT

**Task:** `red_team_audit:nnmt_BROAD_00859` | **Target:** Nicotinamide *N*-methyltransferase (`NNMT`, `CHEMBL2346486`, `UniProt: P40261`)  
**Audited Verdict:** **`DOWNGRADE_RISK`** *(overrides `prior_verdict: UNCERTAIN_NEEDS_DATA`)*

### Executive Challenge to `prior_verdict` / `prior_reason`
While `prior_reason` rightly flags missing NNMT `IC50`/`Ki` data, 1 polar contact, and heavy CYP first-pass clearance, it **understates five disqualifying translational and chemical-identity risks** that downgrade priority from *uncertain* to *high risk*:
1. **Stereochemistry mismatch:** The docked SMILES (`CCCC[C@H]1OC(=O)c2ccccc21`) is **`(3R)-3-n-butylphthalide` (`d-NBP`, `CHEMBL249818`)**, *not* the NMPA-launched racemate (`dl-NBP`, `CHEMBL248594`) and *not* the more potent natural celery-seed enantiomer **`(3S)-3-n-butylphthalide` (`l-NBP`, `CHEMBL250205`)**.
2. **Pharmacophore mismatch (`HBD = 0`):** NNMT (`PDB: 3ROD`, `5YJI`) anchors nicotinamide-site ligands via a tight polar H-bond triad (**`Asp197`, `Ser201`, `Ser213`**). The candidate lacks any H-bond donor (`TPSA = 26.30 Å²`), misses `Asp197` in the docked pose, and poses high false-positive risk for hydrophobic MD stability (`-26.39 kcal/mol`).
3. **Free-concentration (`Cmax,u`) deficit:** Conventional oral soft capsules have **`~15%` absolute bioavailability** and extensive first-pass clearance (81.6% renal recovery as metabolites; `PMID: 23169608`). Estimated `(3R)-NBP` `Cmax,u` (`27–118 nM` fasted 200 mg) demands `IC50 ≤ 118 nM` (`LE ≥ 0.67–0.74 kcal/mol/HA`), implausible for a greasy 14-heavy-atom lactone with zero H-bond donors.
4. **Potent off-target / primary pharmacology confounding:** `l-NBP` potently inhibits **`TREK-1` (`KCNK2`, `CHEMBL3817718`) at `IC50 = 60 ± 30 nM`** (`PMID: 21293470`), alongside antiplatelet activity (`PMID: 17632002`), directly overlapping clinical plasma exposures.
5. **Regulatory & chronic safety overstatement:** Not approved by **FDA or EMA** (NMPA China 2002 only; FDA Orphan Drug Designation for ALS). Transient ALT/AST elevations occur in **`1.4%–17.5%`** of patients, and Phase 2 US stroke trial **`NCT02905565`** (`800 mg/day`, 400 mg BID) completed without posted results.

---

## 1. Chemical Identity, Stereochemistry & ChEMBL Curation Audit

| Identifier / Form | Stereochem / Status | InChIKey | MW / ALogP / TPSA | HBD / HBA / HA | Regulatory / Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`BROAD_00859` / `CHEMBL249818`** *(task SMILES)* | **`(3R)-3-n-butylphthalide` (`d-NBP`)** | `HJXMNVQARNZTEE-LLVKDONJSA-N` | 190.24 / 3.09 / 26.30 Å² | 0 / 2 / 14 | `max_phase: None`; `QED: 0.6845` (task) |
| **`CHEMBL250205`** (`CCCC[C@@H]1OC(=O)c2ccccc21`) | **`(3S)-3-n-butylphthalide` (`l-NBP`)** | `HJXMNVQARNZTEE-NSHDSACASA-N` | 190.24 / 3.09 / 26.30 Å² | 0 / 2 / 14 | Natural celery isomer; more active preclinically |
| **`CHEMBL248594`** (`CAS: 6066-49-5`, `PubChem CID: 61361`) | **Racemic `dl-NBP`** *(50:50 R/S)* | `HJXMNVQARNZTEE-UHFFFAOYSA-N` | 190.24 / 3.09 / 26.30 Å² | 0 / 2 / 14 | NMPA 2002 launched; ChEMBL `max_phase: 3.0`; **no FDA/EMA** |
| **`CHEMBL4206972`** (`JBSNF-000088`, ref. NNMT inh.) | Achiral `6-methoxynicotinamide` | *verified SMILES* `COc1ccc(C(N)=O)cn1` | 152 (approx.) | 1 (NH2) / 3 / 11 | Tool inhibitor, hNNMT `IC50 = 1.39–2.37 µM` (`PMID: 29483571`) |

- **Critical ChEMBL curation error detected:** `CHEMBL248594` erroneously lists a **GluN2B/NMDA receptor `Ki = 14.8 nM`** (`activity_id=24790906`, `CHEMBL5131388`, `PMID: 34710748`, *Eur J Med Chem* 2022, DOI `10.1016/j.ejmech.2021.113876`). Cross-checking the primary paper confirms **`14.80 nM` is the comparator `ifenprodil`'s `Ki`**, *not* butylphthalide's.
- **Secondary curation caution:** In `CHEMBL1139765` (`PMID: 17632002`, *Bioorg Med Chem Lett* 2007), the abstract explicitly states antiplatelet potency ranks `l-isomer > dl-isomer > d-isomer`, yet ChEMBL maps lower human PRP `IE50` values to `CHEMBL249818` (`13.25 µM` AA; `94.72 µM` ADP) than to `CHEMBL250205` (`16.12 µM` AA; `193.06 µM` ADP)—indicating possible enantiomer inversion during curation.

---

## 2. Novelty & Target Evidence Audit

- **PubMed (pre-fetched):** **`0` hits** for direct butylphthalide–NNMT linkage.
- **EuropePMC:** `2` hits (`(butylphthalide OR "3-n-butylphthalide") AND (NNMT OR "nicotinamide N-methyltransferase")`) — both broad narrative reviews with **no direct biochemical binding or inhibition data**: `PMID: 33537809` (*Mol Med Rep* 2021, DOI `10.3892/mmr.2021.11873`, hypertensive nephropathy) and `PMID: 42164724` (*Cardiovasc Diagn Ther* 2026, DOI `10.21037/cdt-2025-438`, mitophagy in CVDs).
- **ChEMBL (`CHEMBL2346486`):** **`397` total `IC50`/`Ki` records**, **`0`** for `CHEMBL248594`, `CHEMBL249818`, or `CHEMBL250205`.
- **Verdict on novelty:** Genuinely novel scaffold (`max_tanimoto = 0.1236`), **purely *in silico* hypothesis**—zero experimental target engagement exists.

---

## 3. Structural Biology, Pharmacophore & SAR Critique

All 10 docking residues were verified against human NNMT **`UniProt: P40261`** (`264 aa`): `TYR20, LEU164, ASP167, ALA168, ALA198, SER201, TYR204, SER213, ALA247, ASN249`. This confirms placement inside the **nicotinamide/Pocket C** region adjacent to the SAM site (`P40261` annotates SAM-binding positions `20, 25, 63, 69, 85, 90, 142–143, 163`, and nicotinamide-binding **`Asp197`, `Ser213`**).

| Feature | Human NNMT Requirement (`PDB: 3ROD` 2.72 Å, `5YJI` 1.99 Å, `6PVE` 2.30 Å) | `(3R)-NBP` (`BROAD_00859`) | Red-Team Assessment |
| :--- | :--- | :--- | :--- |
| **Canonical H-bond triad** | `Asp197`, `Ser201`, `Ser213` engage amide/NH2 + pyridine core (`Asp197` critical for catalysis) | `HBD = 0`; lactone ester only (`1` polar contact; **`Asp197` absent**) | **Major flaw:** severe desolvation/enthalpy penalty mismatch |
| **Aromatic core / π-stacking** | Planar heteroaromatic clamped by `Tyr20` / `Tyr204` / `Leu164` | Planar benzo-γ-lactone + flexible *n*-butyl chain | Plausible steric fit, non-specific vdW |
| **Benchmark non-covalent potencies** | `JBSNF-000088` (`CHEMBL4206972`): `IC50 = 1.39–2.37 µM` (`LE = 0.71`, `HA = 11`, `PMID: 29483571`); `5-amino-1MQ`: `IC50 ≈ 1.2 µM` | **Unmeasured**; to match `Cmax,u` requires `LE = 0.67–0.74` (`HA = 14`) | Unlikely without polar triad |
| **Bisubstrate reference** | `CHEMBL4445337` (`Ki = 1.6–6.8 nM`); `II399` (`Ki ≈ 5.9 nM`, cell `IC50 ≈ 1.9 µM`) | Occupies only ~1/3 of bisubstrate volume | Cannot compete robustly with mM/µM intracellular SAM/NAM |
| **MD score sanity** | Consensus `-8.825 kcal/mol`, RMSD `1.267 Å`, interaction `-26.39 kcal/mol` | Neutral, `ALogP = 3.09`, aqueous solubility `540 µM` (ChEMBL) | Classic greasy-fragment entrapment in enclosed pocket; **not** validated enthalpy |

*Overlooked rescue hypothesis:* Major circulating hydroxylated metabolites **`3-OH-NBP`** and **`10-OH-NBP`** acquire **`HBD = 1`** (secondary/primary OH) and reach **2.9× and 10.3× higher human AUC** than parent NBP (`PMID: 23169608`), though they still lack an amide/heteroaromatic N mimic.

---

## 4. Human Pharmacokinetics, Metabolism & Free-Concentration Math

| Parameter | Verified Human / Preclinical Value | Source / Caveat |
| :--- | :--- | :--- |
| **Oral bioavailability (`%F`)** | **`~15%`** (conventional oil soft capsule; ~21% rat suspension) | ACS review secondary citation; `PMID: 42377822` |
| **Single 200 mg oral fasted `Cmax`** | **`204.7 ± 149.0 ng/mL`** (`1.08 µM` racemate; **`0.54 µM` `(3R)-NBP`**); `Tmax = 1.25 h`; `AUC0-t = 323.8 ± 201.0`, `AUC0-∞ = 460.5 ng·h/mL` | Phase 1 summary *(secondary source; verify primary CSR)*; food delays `Tmax` to ~4 h & lowers exposure. Separate secondary report cites `4.4 µM` (unconfirmed; likely alternate dose/metabolite — modeled below as upper bound) |
| **Elimination & steady state** | `t1/2 ≈ 13.8 h` oral (`18.3 h` IV); SS in ~3 d, **slight accumulation** (implies multiphasic kinetics; monoexp `τ = 8 h` would give 3.0×) | Clinical PK literature |
| **Metabolism & excretion** | **23 metabolites**; **`81.6%` urinary recovery** (`M5-2` + glucuronides). **CYP3A4, CYP2E1, CYP1A2** (+ ADH/ALDH; CYP2C19 implicated secondarily; weak/no direct CYP2C19/3A4 inhibition) | **`PMID: 23169608`** (Diao et al., *Drug Metab Dispos* 2013); `[14C]NBP` rat ADME: `PMID: 34500404` |
| **Circulating metabolite AUC / NBP** | **`10-OH-NBP` (`M3-2`): `10.3×`**; **`NBP-11-oic acid` (`M5-2`): `4.1×`**; **`3-OH-NBP` (`M3-1`): `2.9×`**; **`10-keto-NBP` (`M2`): `1.6×`** | **`PMID: 23169608`** |
| **Plasma protein binding (`fu`)** | **Parent human `fu`: NOT disclosed** (data gap). Rat metabolite `fu`: `3-OH-NBP` **`0.22 ± 0.023`** (78% bound), `10-OH-NBP` **`0.60 ± 0.052`** (40% bound; lower P-gp/BCRP efflux than `3-OH-NBP`) | Lipophilic parent (`ALogP = 3.09`) expected **more bound**: human `fu ≈ 0.05–0.15` |

### Free-Concentration (`Cmax,u`) Target-Engagement Sensitivity (`MW = 190.24`, `HA = 14`)

| Exposure Scenario (`(3R)-NBP` = 50% of `dl-NBP`) | Assumed `fu` | `(3R)-NBP` `Cmax,u` | Required `IC50` for `Cmax,u/IC50 ≥ 1` | Required `LE` (kcal/mol/HA) | `Cmax,u / IC50` if `IC50 = 1 µM` / `10 µM` / `100 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **A. Fasted 200 mg (`0.538 µM` `(3R)`)** | **0.05** | **26.9 nM** | ≤ 27 nM | **0.74** | 0.027 / 0.0027 / 0.0003 |
| **A. Fasted 200 mg (`0.538 µM` `(3R)`)** | **0.10** | **53.8 nM** | ≤ 54 nM | **0.71** | 0.054 / 0.0054 / 0.0005 |
| **A. Fasted 200 mg (`0.538 µM` `(3R)`)** | **0.15** | **80.7 nM** | ≤ 81 nM | **0.69** | 0.081 / 0.0081 / 0.0008 |
| **A. Fasted 200 mg (`0.538 µM` `(3R)`)** | **0.22** *(3-OH proxy)* | **118.4 nM** | ≤ 118 nM | **0.67** | 0.118 / 0.0118 / 0.0012 |
| **B. Upper bound (`2.20 µM` `(3R)`)** | **0.10** | **220 nM** | ≤ 220 nM | **0.65** | 0.22 / 0.022 / 0.0022 |
| **B. Upper bound (`2.20 µM` `(3R)`)** | **0.22** | **484 nM** | ≤ 484 nM | **0.62** | 0.48 / 0.048 / 0.0048 |

Even with optimistic `1.5–2×` steady-state accumulation at 200 mg TID (`fu = 0.10`), `(3R)-NBP` `Cmax,ss,u` is only **`~81–108 nM`**—**10–120× below** realistic fragment potency (`1–10 µM`) and **>900× below** a weak `100 µM` binder. Note by comparison `JBSNF-000088` achieved mouse oral `%F ≈ 40%` and `Cmax ≈ 3,568 ng/mL` at 10 mg/kg (`t1/2 ≈ 0.4 h`).

---

## 5. Off-Target Selectivity, Safety & Clinical/Regulatory Profile

- **Primary / Off-target pharmacology:**
  - **`TREK-1` (`KCNK2`, `CHEMBL3817718`):** `l-NBP` (`CHEMBL250205`) **`IC50 = 60 ± 30 nM`** (`pChEMBL = 7.22`), 70% max inhibition at `10 µM`, depolarizing CHO resting potential from `-55.3` to `-42.9 mV` (more potent than `d-NBP`/`dl-NBP`; `PMID: 21293470`, `PMID: 26588045`). **Acute exposure overlap.**
  - **Antiplatelet / bleeding:** Human PRP `IE50 = 13.25–16.12 µM` (AA) / `94.72–193.06 µM` (ADP) (`PMID: 17632002`); rabbit platelet `IC50 = 420–700 nM` (`PMID: 38704941`). Rat 100 mg/kg prolongs bleeding time ~2.1×. Rare severe thrombocytopenia reported.
  - **Clean ChEMBL targets (`CHEMBL248594`):** hMAO-A (`11.2%` @ 10 µM), hMAO-B (`18.2%` @ 10 µM), hAChE/rat BuChE (`<5%` @ 10 µM), Aβ42 aggregation (`<5%` @ 25 µM), hHDAC6 (inconsistent `-47.8%` / `4.45%` artifact). *Note:* microbial metabolites inhibit MAO-A (`PMID: 37445788`).
  - **hERG / QT:** **No public hERG `IC50`**; preclinical ECG & clinical QTc monitoring show no major proarrhythmia signal.
- **Clinical & chronic safety:**
  - **BAST RCT (`PMID: 37358859`, *JAMA Neurol* 2023, `n = 1,216`, 90 d, `NCT03539445`):** mRS favorable outcome `56.7%` vs `44.0%` placebo (`OR 1.70`, `P < 0.001`); 90-d SAEs `10.1%` vs `12.0%` placebo.
  - **Hepatic/GI/heme AEs:** Systematic reviews report **ALT/AST elevations in `1.4%–17.5%`** (mostly mild/transient; severe idiosyncratic DILI rare, but chronic geroprotection needs routine LFT surveillance), GI upset `1%–6%`, rash `0%–2%`.
  - **ClinicalTrials.gov (`34` total butylphthalide trials):** `NCT02905565` (US Ph2 AIS, CSPC-NBP, `n = 177`, **400 mg BID**, COMPLETED, **`HasResults: False`**); `NCT03804229` (Ph3 VaD, `n = 707`, 200 mg TID, ACTIVE_NOT_RECRUITING); `NCT07518810` (Ph2/3 MSA, `n = 150`, 200 mg TID, RECRUITING); `NCT07193277` (Ph4 epilepsy cognition), `NCT07528456` (Ph4 brain edema), `NCT04091412` (Ph4 occlusion, UNKNOWN), `NCT06061926` (Ph2 celery seed/metabolic syndrome, UNKNOWN).
  - **BBB:** High lipophilicity/low TPSA (`26.30 Å²`) enables CNS entry; `10-OH-NBP` achieves greater unbound brain exposure than `3-OH-NBP`.
  - **Regulatory:** **NMPA approved (2002)**; **FDA ALS Orphan Drug Designation only** (no approval); **EMA not approved**.

---

## 6. Formulation, Prodrug & FTO Considerations

- **Delivery workarounds:** Water-soluble ring-opened prodrug **`PHPB`** (potassium 2-(1-hydroxypentyl)-benzoate) converts via pH/Ca²⁺/paraoxonase to NBP, increasing oral AUC ~60% (rat) and ~170% (dog) with higher brain exposure; **SMEDDS / cyclodextrins / cholate-appended liposomes** improve solubility and absorption (`PMID: 42377822`), though hepatic CYP extraction still limits oral parent exposure.
- **IP / FTO:** Foundational 1990s/early-2000s racemic compound & stroke patents expired (China generics exist), limiting composition-of-matter exclusivity, while newer CSPC formulation, `l-NBP`, and NAD⁺-precursor combination filings extend toward the 2040s.

---

## 7. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Potency / Novelty** | Zero biochemical NNMT `IC50`/`Ki` data; 2 review co-mentions only | **CRITICAL** | ChEMBL `0/397`; PubMed `0`; `PMID: 33537809`, `42164724` |
| **Stereochemistry Identity** | Task SMILES is `(3R)-NBP` (`d-NBP`), not racemate or active `(3S)-l-NBP` | **HIGH** | `CHEMBL249818` vs `250205` vs `248594` |
| **Pharmacophore / SAR Fit** | `HBD = 0`, `TPSA = 26.30 Å²`, misses essential `Asp197` H-bond | **HIGH** | `UniProt: P40261`; `PDB: 3ROD`, `5YJI`, `6PVE` |
| **PK / Oral Bioavailability** | `~15%` `%F`; 23 metabolites; `10-OH-NBP` AUC `10.3×` parent; CYP3A4/2E1/1A2 | **HIGH** | `PMID: 23169608`; `PMID: 42377822` |
| **Free Exposure (`Cmax,u/IC50`)** | `27–118 nM` `(3R)` fasted requires implausible `IC50 ≤ 118 nM` (`LE ≥ 0.67`) | **CRITICAL** | Phase 1 `204.7 ng/mL`; rat `fu` proxy `0.22` |
| **Off-Target Confounding** | `TREK-1` `IC50 = 60 nM` (`l-NBP`); antiplatelet/bleeding risk; MAO-A metabolites | **HIGH** | `PMID: 21293470`, `17632002`, `38704941` |
| **Database Curation Trap** | ChEMBL NMDA `Ki = 14.8 nM` is **ifenprodil**, not butylphthalide | **MEDIUM** | `CHEMBL5131388` / `PMID: 34710748` |
| **Hepatic / Chronic Safety** | Transient ALT/AST elevations `1.4%–17.5%`; rare thrombocytopenia | **MEDIUM** | RCT systematic reviews; `PMID: 37358859` |
| **Cardiac (`hERG`/`QTc`)** | No public hERG `IC50`; no clinical QTc signal reported | **LOW–MED** | Public data gap; trial ECG monitoring |
| **Regulatory / FTO** | No FDA/EMA approval (`NCT02905565` no results); expired racemate / active CSPC IP | **MEDIUM** | CT.gov; FDA ALS ODD; patent landscape |

---

## 8. Minimal Decisive Gating Experiment

Do **not** advance to cellular/aging models until a low-cost biochemical screen resolves both enantiomers and major circulating metabolites:
- **Assay:** Recombinant hNNMT (`P40261`) methyltransferase assay (e.g., MTase-Glo or LC-MS MNA readout, `K_m` SAM/NAM), 10-point dose-response (`0.01–200 µM`) testing **`(3R)-NBP`**, **`(3S)-NBP`**, **`3-OH-NBP`**, **`10-OH-NBP`**, and **`NBP-11-oic acid`** vs. positive control **`JBSNF-000088`** (`IC50 ≈ 1.8 µM`), plus orthogonal DSF/SPR confirmation and `KCNK2` (`TREK-1`) `(3R)` vs. `(3S)` selectivity.
- **Kill / Rescue criteria:** **Kill** if parent `(3R)-NBP` and metabolites show **`IC50 > 5 µM`** (no viable `Cmax,u/IC50` window) or fail SPR orthogonality. **Re-open** only if `(3R)-NBP` (or `10-OH-NBP`, given `10.3×` AUC and rat `fu = 0.60`) demonstrates reproducible **`IC50 < 1 µM`** with clean `>10×` margin over `TREK-1` and verified human parent `fu` by equilibrium dialysis.