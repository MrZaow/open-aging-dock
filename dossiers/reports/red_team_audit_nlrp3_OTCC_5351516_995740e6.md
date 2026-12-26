<!-- task_key=red_team_audit:nlrp3_OTCC_5351516 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit Dossier: Ergosterol Peroxide (`OTCC_5351516`) vs. NLRP3 (`Q96P20`)

**Verdict:** `DOWNGRADE_RISK` (rebuts `prior_verdict: UNCERTAIN_NEEDS_DATA` and downgrades the proposed `INTERMITTENT_PULSE_ONLY` OTC repurposing rationale)  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, 1036 aa)  
**Candidate:** Ergosterol peroxide (`OTCC_5351516` | PubChem CID `5351516` | `CHEMBL434750` | CAS `2061-64-5` | InChIKey `VXOZCESVZIRHCJ-KGHQQZOUSA-N`)  
**Audited Inputs:** `consensus_kcal = -9.526 kcal/mol` (Tanimoto `0.1111`), `md_verdict = null`, `ClinicalTrials.gov = 0` studies.

---

## 1. Executive Challenge to Prior Verdict

The prior rationale (`UNCERTAIN_NEEDS_DATA`; `INTERMITTENT_PULSE_ONLY`) substantially **overestimates NLRP3 target validity and translational feasibility** while overlooking four major disqualifiers:

1. **Indirect, oncology-confounded inflammasome readout:** `PMID:30560887` (`PMC6298985`) provides **no direct NLRP3 binding, ATPase, or macrophage IC50**. It reports IL-1β attenuation in **A549 lung adenocarcinoma cells at `20 µM`**, partially reversed by autophagy inhibitor `3-MA`, occurring *simultaneously* with ROS-dependent mitochondrial apoptosis (`IC50 = 23 ± 1.5 µM`).
2. **Potency inversion & off-target dominance:** `CHEMBL434750` (67 curated records; **0 direct NLRP3 assays**) displays **23-fold stronger potency at nuclear receptor FXR/RXRα (`EC50 = 850 nM`, `PMID:22014750`)** than the `20 µM` A549 IL-1β readout, alongside `iNOS`, `NTCP`, `NOX`, and broad cancer cytotoxicity (`6–31 µM`).
3. **Unbridgeable unbound exposure gap:** Zero human clinical trials or IV/PO PK studies exist. Modeled human `Cmax,u` from realistic OTC mushroom doses (`0.1–0.9 mg/day` EP) is `≤0.21 nM` — **`≥95,000×` below `20 µM`** — and even a hypothetical `$11,920` pure `500 mg` bolus misses `20 µM` by `170× to 38,000×`.
4. **Hidden gut bioactivation & OTC toxicity:** Rat oral dosing and fecal microbiota convert EP to **cytotoxic `5α,6α`-epoxy metabolites `M1–M3` (`PMID:18451525`)**, with `M2`/`M3` *more* cytotoxic than EP in colorectal cells. Sourcing via *Chaga* powder adds documented **human oxalate nephropathy / ESRD risk** (`PMID:32419395`, `PMID:35451393`).

Balanced caveat: Parent EP is *not* acutely hepatotoxic or cardiotoxic in mice (`MTD = 300–500 mg/kg p.o.`, `hERG IC50 > 30 µM`, `PMID:39246459`). Nevertheless, as an oral OTC anti-inflammaging NLRP3 candidate, `DOWNGRADE_RISK` is warranted.

---

## 2. Compound Identity, Physicochemistry & Structural Critique

Verified canonical SMILES (`CHEMBL434750`):  
`CC(C)[C@@H](C)/C=C/[C@@H](C)[C@H]1CC[C@@H]2[C@]1(C)CC[C@H]1[C@]23C=C[C@]2(C[C@@H](O)CC[C@]12C)OO3`

| Parameter | Ergosterol Peroxide (`CHEMBL434750`) | MCC950 / CRID3 Benchmark (`CHEMBL3183703`) | Red-Team Assessment |
| :--- | :--- | :--- | :--- |
| Formula / MW | `C28H44O3` / `428.66 Da` | `C20H24N2O5S` / `404.49 Da` | Similar MW, radically different polarity |
| Lipophilicity | `ALogP 6.47`, `XLogP 6.7`, `cLogP 6.51` | `ALogP 2.99` | **1 Ro5 violation**; severe solubility/PPB risk |
| TPSA / HBD / HBA | `38.69 Å²` / `1` / `3` (`RTB 4`) | `108.64 Å²` / `3` / `5` (`RTB 4`) | Lacks H-bond donors for polar Walker/NACHT pocket |
| QED / NP-likeness | `0.41` / `3.36` | `0.73` / `-0.31` | Poor synthetic lead-likeness (`LiPE = -1.28`) |
| Structural Alert | **`5α,8α`-endoperoxide (`-O-O-`)** | Furan ring (`CA2` off-target, `PMID:34003636`) | Redox/Fe²⁺-cleavable warhead; PAINS-adjacent |
| NLRP3 Potency | **None measured** (docking `-9.526 kcal/mol`) | `IC50 = 7.5 nM` (mBMDM, `pChEMBL 8.12`) | Uncalibrated `ΔG → Ki ≈ 104 nM` is likely artifactual |

**Structural critique:** NLRP3 (`Q96P20`, 28 PDB entries incl. `7ALV` `2.835 Å`, `8RI2` `2.8 Å` w/ NP3-562, `8WSM`, `9GU4`, `9HG4`) binds diarylsulfonylurea inhibitors via a polar salt-bridge/H-bond network inside the closed NACHT domain. EP (Tanimoto `0.1111`, `TPSA 38.69 Å²`, 0 aromatic rings, 1 HBD) lacks the anionic sulfonylurea pharmacophore; Vina-type docking of rigid hydrophobic sterols routinely returns `-9` to `-10 kcal/mol` via nonspecific desolvation/buried surface area without conferring enthalpy-driven selectivity or MD stability (`md_verdict = null`).

---

## 3. Novelty & Mechanism Audit (PubMed / EuropePMC)

- **NLRP3 novelty (`TITLE_ABS` query = 1 hit):** Only `PMID:30560887` (`PMC6298985`, *Sci Rep* 2018, `DOI:10.1038/s41598-018-36411-2`) explicitly links EP to NLRP3. EP (`20 µM`) lowered LPS/ATP-stimulated IL-1β secretion, proliferation, and migration in **A549** cells, *partially rescued by `3-MA`*, implicating **ROS-induced autophagy** rather than direct NLRP3 blockade. In parallel, EP activated pro-oxidant ROS (reversed by `NAC`) and depleted EGFR, HSP27, AKT1, mTOR, NF-κB, and HIF1-α — classic pleiotropic stress signaling.
- **Canonical innate-immune studies (indirect):** EP suppresses LPS-induced TNF-α/IL-1α/β, NF-κB, C/EBPβ, MAPKs (p38/JNK/ERK), LDLR, and HMGCR in RAW264.7 (`PMID:17160010`, `PMC2042906`), blocks MyD88/VCAM-1/IL-1β/IL-6/TNF-α in THP-1 (`PMID:23336512`), and reduces GI NF-κB p65/p38 in PDCoV-infected piglets (`PMID:34127062`, `PMC8201433`).
- **ChEMBL data-integrity catch:** `CHEMBL434750` lists RAW264.7 NO `IC50 = 28.7 µM` (2019 entry), whereas primary abstract `PMID:20363114` (*Phytomedicine* 2010) reports **NO `IC50 = 2.5 µM`**, **PGE2 `IC50 = 28.7 µM`**, and **TNF-α `IC50 > 100 µM` (inactive)** — a curation swap illustrating weak/variable cytokine inhibition.

---

## 4. ChEMBL Polypharmacology, Off-Targets & Patent/FTO

| Target / Assay (`CHEMBL434750`) | Activity | Source | Translational Implication |
| :--- | :--- | :--- | :--- |
| **Mouse FXR/RXRα (HEK293)** | **`EC50 = 850 nM`** (`pChEMBL 6.07`) | `PMID:22014750` / `CHEMBL1914293` | **23× more potent** than A549 IL-1β; alters bile acids/lipids |
| RAW264.7 / BV2 `iNOS` (NO) | `IC50 = 2.5–9.4 µM` (`6.3 µM` BV2) | `PMID:20363114`, `PMID:21115251` | Upstream transcriptional/NF-κB effect |
| `hNTCP` (HBV/HDV entry) | `EC50 = 9.64 µM` (75% @ `20 µM`) | `PMID:36111355`, `PMID:38154274` | Membrane/bile-acid transporter disruption |
| Human PMN `NOX` ROS | `IC50 = 20.3 µM` (`pChEMBL 4.69`) | ChEMBL `CHEMBL612545` | Redox modulation overlapping cytotoxicity |
| Cancer lines (SUM149, A549, MCF-7, HepG2, HeLa) | `IC50/EC50 = 6.0–31.0 µM` | `PMID:39246459`, `PMID:30560887`, ChEMBL | Endoperoxide-driven mitochondrial ROS apoptosis |
| Normal lines (BJ, Beas-2b, Raw264.7) | `>50 µM` (BJ), `222 µM`, `174 µM` | `PMID:39246459`, `PMID:30560887` | `TI ≈ 8–10×` (acute in vitro only) |
| *T. cruzi* / *L. amazonensis* | `EC50 = 4.0–16.8 µM` | `PMID:31547423`, ChEMBL | Free-radical cleavage of `-O-O-` bridge |

**Redox/PAINS liability:** Mechanistic studies (`PMID:31547423`, `PMID:39106712`, `PMID:43093752`) show the `5α,8α`-endoperoxide undergoes Fe²⁺/reducing homolytic scission generating ROS/radical bursts — incompatible with clean, chronic non-covalent NLRP3 inhibition.  
**Patent/FTO landscape:** Pure EP is a long-known natural product (public domain; **no composition-of-matter exclusivity**). IP protection is restricted to semi-synthetic C3-conjugates (sulfates, `TPP+`, quinolines) and phospholipid nanoformulations, whereas clinical NLRP3 IP is dominated by synthetic sulfonylureas/pyridazines.

---

## 5. Oral Bioavailability, ADME Anomalies & Free-Concentration Math

### 5.1 Preclinical In Vitro ADME (`PMID:39246459`, `PMC11375702`, unless noted)
- **Stability & Permeability:** SGF `t1/2 > 48 h` (stable in gastric acid/pepsin); plasma stability `>48 h` (mouse/human). Microsomal `t1/2` = `5.63 h` (mouse) and `2.74 h` (human) in prose (**Table 2 cells blank for cpd `2`!**). Caco-2 `Papp A→B = 342.21 nm/s`, `B→A = 319.20 nm/s`, **efflux ratio `0.93`** (vs carbamazepine `375.73 nm/s`, `ER 0.74`) — no overt P-gp efflux. PAMPA `Pe = 65.31 × 10^-6 cm/s` (`%R = 81.9%`; authors label "low" amid unit inconsistency vs verapamil control).
- **Solubility disconnect:** `PMC11375702` Table 1 lists UV/vis limit `21.42 µg/mL` (`50.0 µM`, likely co-solvent/kinetic), whereas neutral sterol thermodynamic solubility is severely limited (`ALOGPS` predicts `~0.02 µg/mL`, `~47 nM`). Free IV EP (`2.5 mg/kg` mouse) clears sharply, **nearly undetectable at 24 h** (`PMID:43093752`, `PMC13807324`).
- **CRITICAL PPB Anomaly (`fu`):** `PMC11375702` prose reports RED dialysis PPB = `86%` (mouse, `fu,m = 0.14`) and `72%` (human, `fu,h = 0.28`), yet **Table 2 omits these values** and analog cpd `7` (`cLogP 7.86`) shows **`99.83%` mouse / `99.38%` human PPB (`fu,h = 0.0062`)**. For `XLogP 6.7`, `fu,h = 0.28` is physically anomalous and likely reflects nonspecific membrane binding/incomplete recovery.
- **No measured in vivo `%F`, `Cmax`, `AUC`, or `Vd`:** Even `PMC11375702` dosed efficacy at **`100 mg/kg i.p. 3×/week`**, bypassing oral absorption. Analog **ergosterol** (`MW 396.65`) at `100 mg/kg p.o.` in rats reached `Cmax,tot = 2.27 µg/mL` (`5.72 µM`); related fungal sterols (e.g. inotodiol) show `%F < 0.5%`.
- **Gut-flora first-pass toxification (`PMID:18451525`):** Rat oral EP yields three `5α,6α`-epoxy metabolites (`M1–M3`); `M2` and `M3` are **more cytotoxic** than EP against Caco-2/WiDr/DLD-1/Colo320.

### 5.2 Modeled Human Free-Concentration Math (`Cmax,u` vs Potency)
*Assumptions (explicitly extrapolated, **no measured human EP PK**): 70 kg adult, `MW = 428.66`, `Vd = 140 L` (`2 L/kg`), `F = 1%–5%`. Ergosterol-scaled linear proxy (`5.72 µM` at `100 mg/kg` rat) yields virtually identical totals (`0.7 nM`, `40.9 nM`, `408.6 nM`).*

| Oral Scenario (Human) | Modeled `Cmax,tot` (`F=1%–5%`) | `Cmax,u` (`fu=0.28`*) | `Cmax,u` (`fu=0.0062`†) | Fold vs `20 µM` A549 (NLPR3) | Fold vs `850 nM` FXR |
| :--- | :--- | :--- | :--- | :--- | :--- |
| OTC *Chaga*/*Reishi* 3 g (`0.3 mg/g` = `0.9 mg`) | `0.1–0.7 nM` | `0.04–0.21 nM` | `0.001–0.005 nM` | **`5×10^-8` to `1×10^-5×`** | `1×10^-6` to `2.5×10^-4×` |
| Enriched extract (`50 mg` EP) | `8.3–41.7 nM` | `2.3–11.7 nM` | `0.05–0.26 nM` | `2.6×10^-6` to `5.8×10^-4×` | `6×10^-5` to `0.014×` |
| Hypothetical pure bolus (`500 mg` EP) | `83.3–416.6 nM` | `23.3–116.6 nM` | `0.52–2.58 nM` | **`2.6×10^-5` to `0.0058×`** | `6×10^-4` to `0.14×` |

*\*Reported `PMC11375702` prose (unverified recovery). †LogP-consistent comparator (cpd `7` `99.38%` PPB).*

To achieve free `20 µM` would require `Cmax,tot = 71.4 µM` (`fu=0.28`) or **`3,226 µM` (`fu=0.0062`)** — exceeding `CYP2C8 IC50 (9.9 µM)` by **`7.2×–326×`** and breaching solubility limits. Even an idealized `100 nM` direct NLRP3 potency would require `0.36–16.1 µM` total plasma EP.

**Delivery workarounds:** C3-sulfate salts (`PMID:39246459`), `~98 nm` soybean phosphatidylcholine nanoformulations (prolonged IV half-life, `p < 0.001` at 8–24 h, `PMID:43093752`), or lipid/phytosome/SNEDDS oral carriers could lift exposure, though **none bypass endoperoxide reactivity or `M1–M3` microbial transformation** unless chemically protected or dosed parenterally.

---

## 6. Safety, Regimen Classification, Benchmarks & OTC Access

- **Preclinical organ safety (favorable acute profile):** `hERG` `18.72%` block at `30 µM` (`IC50 > 30 µM`; E-4031 `0.03 µM`). CYPs: `3A4` (midazolam/testosterone), `2C9`, `2D6`, `2B6` `>25 µM`; **`CYP2C8 = 9.9 µM`**, `CYP1A2 = 16.3 µM`, `CYP2C19 = 19.9 µM`. Mouse oral **MTD `300 & 500 mg/kg`** (`HED ≈ 1.7–2.9 g/70 kg`), normal ALT/AST/body weight (non-dose-related `-6%` albumin @ `300 mg/kg`, `-19%` TG @ `500 mg/kg` males only, `PMID:39246459`). Spares hiPSC-derived cardiomyocytes (`PMID:40429733`, `PMC12111164`).
- **Regimen fit:** **Reject `CHRONIC_DAILY_CANDIDATE`** due to uncharacterized chronic endoperoxide geno-/oxidative toxicity, `FXR/RXRα` metabolic perturbation, gut `5α,6α`-epoxy metabolites, and `CYP2C8` DDI risk at active exposures. Classify strictly as **`NOT_VIABLE_AS_OTC_ORAL`**; purified nanoformulated EP could only be reconsidered as **`INTERMITTENT_PULSE_ONLY` (preclinical tool)** if direct NLRP3 potency is proven `<100 nM`.
- **Lab & OTC access:** Natural mushroom content is low and unstandardized (`~0.1–0.3 mg/g` dry weight; no pure EP OTC SKU). Chaga carries human oxalate nephropathy risk (`~14.2 g/100 g` oxalate in case material, `PMID:32419395`, `PMID:35451393`). Lab reagents are costly (TargetMol `T1743`: `$106/1 mg`, `$596/25 mg` = **`$23.84/mg`**; ChemFaces `CFN98035`: `$288/10 mg` = `$28.80/mg`; MCE `HY-N3845`: `$130/1 mg`, `$282/5 mg`; Cayman `30860 ≥98%`) — a single `500 mg` human bolus costs **`~$11,920`**.
- **Clinical NLRP3 landscape:** Active Phase 2 oral inhibitors vastly outperform EP on potency, PK, and selectivity: **dapansutrile (OLT1177)**, **DFV890** (`1.0–2.9 nM` free), **VTX2735** (`75–80 nM` whole blood), **VTX3232** (CNS-penetrant, `3 mg QD` covers CSF `IC50`), **NT-0796** (`6.8 nM` whole blood), and **usnoflast/ZYIL1** (`7–11 nM`).

---

## 7. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| Target Validation | No direct NLRP3 binding/IC50; `PMID:30560887` reflects `20 µM` autophagy-linked IL-1β drop in A549 cancer cells | **CRITICAL** | `PMID:30560887`, `CHEMBL434750` (0 NLRP3 rows) |
| Docking / SAR | Uncalibrated `-9.526 kcal/mol` lacks MCC950 pharmacophore (`Tanimoto 0.1111`, `TPSA 38.69 Å²`, `ALogP 6.47`, no MD) | **HIGH** | `CHEMBL3183703`, `PDB:7ALV`, `8RI2` |
| Off-Target Polypharmacology | `FXR/RXRα EC50 = 850 nM` (23× stronger), `iNOS` `2.5–9.4 µM`, `NTCP` `9.64 µM`, cancer cytotox `6–31 µM` | **HIGH** | `PMID:22014750`, `PMID:21115251`, `PMID:36111355` |
| Oral PK / Exposure Gap | 0 human trials/PK; modeled `Cmax,u` `170×–38,000×` below `20 µM` (`500 mg` bolus); `>95,000×` short at OTC dose | **CRITICAL** | `CT.gov = 0`, `PMID:39246459`, `PMID:43093752` |
| ADME Data Integrity | Human `PPB = 72%` anomalous for `XLogP 6.7`; Table 2 omits cpd `2` microsomal/PPB data; thermodynamic insolubility | **MEDIUM-HIGH** | `PMC11375702` Table 2 vs cpd `7` (`99.38%`) |
| Reactive Chemistry / Gut Tox | `5α,8α`-endoperoxide ROS/radical warhead; rat gut flora forms more cytotoxic `5α,6α`-epoxides (`M1–M3`) | **HIGH** | `PMID:31547423`, `PMID:18451525` |
| Organ Safety / DDI | Acute mouse MTD `500 mg/kg`, `hERG > 30 µM`, spares hiPSC-CMs; **but `CYP2C8 IC50 = 9.9 µM`** breached at `20 µM` free | **MEDIUM** | `PMID:39246459`, `PMID:40429733` |
| OTC / Cost Realism | Pure EP unavailable OTC (`$23.84–$56.40/mg` reagent); *Chaga* source risks oxalate nephropathy / ESRD | **HIGH** | `PMID:32419395`, `PMID:35451393`, vendor catalogs |

---

## 8. Decisive Go/No-Go Counter-Screens (If Pursued as Tool Scaffold)

1. **Direct NLRP3 Biophysical Assay:** SPR/ITC + purified NACHT ATPase assay (`Q96P20`) vs `MCC950` (`CHEMBL3183703`) control; kill unless direct `KD/IC50 < 1 µM`.
2. **Mechanistic Deconvolution in Primary Human BMDMs/PBMCs:** LPS+nigericin IL-1β/ASC speck/caspase-1 ± `NAC` (ROS quench) and ± `3-MA` (autophagy block) + viability multiplexing.
3. **Human FXR/RXRα & Endoperoxide SAR Control:** Counter-screen human FXR vs `850 nM` mouse hit alongside non-peroxide `ergosterol` (`CHEMBL1232562`) to test `-O-O-` dependence.
4. **Mass-Balance Human PPB & Mouse IV/PO PK:** RED equilibrium dialysis with full recovery check + IV/PO crossover measuring parent EP and `M1–M3` epoxides (`%F`, `Cmax,u`, `AUC`, `CL`).
5. **Ames/Micronucleus + 28-day Repeat-Dose Tox:** Required before any human pulse consideration given the endoperoxide and epoxide metabolites.