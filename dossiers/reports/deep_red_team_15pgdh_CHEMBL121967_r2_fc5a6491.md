<!-- task_key=deep_red_team:15pgdh_CHEMBL121967:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL121967`

**Verdict:** `DOWNGRADE_RISK` (downgraded from Round 1 `PROMISING_NOVEL`)  
**Target:** Human 15-hydroxyprostaglandin dehydrogenase [NAD+] (`15-PGDH` / `HPGD`, UniProt `P15428`, 266 aa, `CHEMBL1293255`)  
**Candidate:** `CHEMBL121967` — `7-[(4-benzylpiperazin-1-yl)methyl]-2H-chromen-2-one`  
**Identifiers:** `C21H22N2O2` | SMILES `O=c1ccc2ccc(CN3CCN(Cc4ccccc4)CC3)cc2o1` | InChIKey `QOHYXHDSILDRGN-UHFFFAOYSA-N` | PubChem `CID 10568740` | BindingDB `50080807` | SureChEMBL `8435196` (`SCHEMBL8435196`)  
**Physicochemical profile:** MW `334.42`, cLogP/ALogP `3.11`, TPSA `36.69 Å²`, HBD `0`, HBA `4`, RotB `4`, AromRings `3`, HeavyAtoms `25`, Fsp3 `0.286` (6/21 carbons), QED `0.6871` (`0.69` in ChEMBL), Ro5 violations `0`  
**Computational status:** Consensus docking `-10.765 kcal/mol` (formal `Kd ≈ 12.8 nM` at 298 K, `LE = 0.431 kcal/mol/HA`), Max Tanimoto `0.194`, **`md_verdict = MARGINAL_BINDER`**, **`md_rmsd_mean_A = 4.413 Å`**, `md_interaction_kcal = null`

---

## Executive Red-Team Summary

Round 1 rated `CHEMBL121967` `PROMISING_NOVEL` based on its single recorded ChEMBL bioactivity (D4 `Ki = 2,700 nM`), low cLogP (`3.11`), and scaffold novelty outside the thieno[2,3-b]pyridine (`SW033291`) and thiazolidinedione (TZD) series. Tier 6 deep red-teaming **invalidates that clean-bill assumption** on five independent axes:

1. **Structural/MD failure (no catalytic anchor):** MD simulation drifted **`4.413 Å`** (`MARGINAL_BINDER`, `md_interaction_kcal = null`). Mapped against UniProt `P15428`, the docked pose misses the catalytic proton acceptor **`Tyr151`**, substrate-stabilizing **`Ser138`**, and NAD+-polarizing **`Lys155`**, relying on hydrophobic contacts plus `Gln148` with `HBD = 0`.
2. **Patent / FTO exposure (not a clean block, but material risk):** Exact structure `QOHYXHDSILDRGN-UHFFFAOYSA-N` is indexed in **SureChEMBL (`8435196`)** (underlying patent document text could not be pulled via API due to HTTP 404 — formal claim-charting required). Independently, Stanford/Blau method-of-use filings (`WO2020252146`, `WO2021252936`) encumber 15-PGDH inhibition for aging/sarcopenia rejuvenation.
3. **ChEMBL close-analog selectivity collapse (`≥ 0.70` Tanimoto):** `CHEMBL121967` originates from Parke-Davis/Warner-Lambert's dopamine D4 antagonist program (`CHEMBL1132384`, `PMID:10479303`). Two `≥ 0.70` Tanimoto analogs jump **100- to 142-fold** in D4 affinity (`CHEMBL122140`: `Ki = 27.0 nM`; `CHEMBL333983`: `Ki = 19.0 nM` **and** D2L `Ki = 91.0 nM`, `4.8×` selectivity).
4. **High BBB penetration + severe off-target/toxicology/assay-interference alerts:** `TPSA = 36.69 Å²`, `HBD = 0`, `cLogP = 3.11` strongly favors CNS entry. The coumarin-benzylpiperazine hybrid carries (a) **NADH fluorescence interference risk** at `340/445–460 nm`, (b) **coumarin 3,4-epoxide DILI bioactivation** & **benzylic N-dealkylation** soft spots, (c) **cationic-amphiphilic hERG pharmacophore** risk, and (d) zero AMES/hERG/DILI/PK data.
5. **Translational oncology liability of chronic systemic 15-PGDH blockade:** `15-PGDH` is a validated colorectal tumor suppressor; inhibition promotes EMT and liver metastasis (`PMID:36288851`), severely restricting chronic high-dose aging regimens unless pulsed/localized dosing and low-nM potency are achieved.

---

## 1. Patent, Freedom-to-Operate (FTO) & Target Landscape

### Prior-art status of `CHEMBL121967`
- **Public bioactivity:** Exactly **1** ChEMBL record (`CHEMBL219` D4.2, `[3H]spiperone` displacement, `Ki = 2,700 nM`, `pChEMBL = 5.57`), from Kesten et al., *J Med Chem* 1999, 42:3718 (`CHEMBL1132384`, `PMID:10479303`, `doi:10.1021/jm990266k`).
- **Literature novelty:** `0` EuropePMC/PubMed hits for `CHEMBL121967` or `QOHYXHDSILDRGN-UHFFFAOYSA-N`. Across **all 911** ChEMBL `CHEMBL1293255` (`15-PGDH`) entries with `pChEMBL ≥ 6.0` (26,086 total records; 504 with `pChEMBL ≥ 7.0`), **0** coumarin-benzylpiperazines appear. Only **1** coumarin-class hit (`CHEMBL1514329`, glycosylated hydroxycoumarin, PubChem qHTS `CHEMBL1201862`, `Potency = 631 nM`) and **3** non-benzylic piperazine qHTS hits (`CHEMBL1460497` `141.3 nM`, `CHEMBL1390573` `794.3 nM`, `CHEMBL1387760` `1,000 nM`) are recorded (note `CHEMBL1408894` is a benzofuran, not a coumarin).
- **SureChEMBL hit:** UniChem maps `QOHYXHDSILDRGN-UHFFFAOYSA-N` to **SureChEMBL `8435196`** (and close analogs `CHEMBL122140` → `8431223`; `CHEMBL333983` → `8431212`). Because SureChEMBL's API returned HTTP 404, exact patent publication numbers, assignees, and legal status could **not** be verified; thus, this is flagged as **unverified composition-of-matter exposure**, NOT a confirmed `PATENT_BLOCK`.

### Competitive & Method-of-Use Patent Matrix
| Patent / Filing | Assignee / Origin | Chemical Scope / Indication | FTO Impact on `CHEMBL121967` |
| :--- | :--- | :--- | :--- |
| **SureChEMBL `8435196`** | Unverified (API 404; possibly legacy Warner-Lambert/Parke-Davis or library listing) | Exact structure `QOHYXHDSILDRGN-UHFFFAOYSA-N` extracted from patent text | **Amber — Audit Required:** Pull full patent text, family status & claims before synthesis |
| **`WO2015065716`** | CWRU / UT Southwestern (Markowitz, Ready) | Thienopyridines / bicyclic heterocycles (`SW033291` class, `PMID:26068857`, `PMID:28398755`) for 15-PGDH inhibition / tissue repair | **Low (CoM):** Distinct scaffold; check broad Markush claims for bicyclic heterocycles |
| **`WO2021236779`** | Rodeo Therapeutics (acq. by Amgen, Mar 2021) / UT / CWRU | Thieno[2,3-b]pyridine short-chain dehydrogenase / 15-PGDH inhibitors | **Low (CoM):** Scaffold-distinct, but confirms intense big-pharma IP density |
| **`US8637558B2`** (`CHEMBL3639291`) | Chosun Univ. (priority `2008-12-30`) | Thiazolidinedione (TZD) 15-PGDH inhibitors (`PMID:20122835`, `PMID:21650226`) | **None (CoM):** Distinct chemotype; approaching expiry |
| **`WO2020252146`** & **`WO2021252936`** | Stanford Univ. (Blau, Palla, Ho) | **Method of use:** rejuvenating aged muscle & non-muscle tissues/organs by inhibiting 15-PGDH (`PMID:33303683`) | **HIGH (MoU Block Risk):** Directly covers aging/sarcopenia indication regardless of novel chemotype; requires license or narrow non-overlapping indication |

**Clinical benchmark (ClinicalTrials.gov v2):** Epirium Bio's oral `MF-300` (reported `IC50 = 1.6 nM`, `Tmax = 1.17–2.58 h`, `T1/2 = 12.2–15.9 h`) completed Phase 1 SAD/MAD/food-effect (`NCT07613684`, completed `2025-10-09`, `n = 100`, single doses 75–800 mg, MAD up to 200 mg × 5 d, no SAEs reported) and registered Phase 2b `NCT07921420` (start `2027-01-01`, `n = 225`, `75 mg` & `200 mg` QD × 24 wk in age ≥65 sarcopenia, primary endpoint `5xCST`). Preclinical tool benchmark `SW033291` (`CHEMBL4061483`) exhibits `Ki = 0.1 nM` (`cLogP = 6.18`, `MW = 412.61`, `QED = 0.38`, `Ro5 = 1`, `PMID:26068857`, `PMID:28398755`); follow-on `CHEMBL4070789` reaches `Ki = 0.06 nM` (`pChEMBL = 10.22`).

---

## 2. Structural Binding Audit & MD Failure

UniProt `P15428` defines human 15-PGDH active/binding positions as: **catalytic proton acceptor `Tyr151`**, substrate sites **`Ser138`, `Gln148`**, and NAD+ sites **`12–20`, `36–37`, `63–65`, `91`, `151–155` (`Lys155`), `186–188`**. Modern experimental structures confirm tight induced-fit closure around small-molecule inhibitors: `2GDZ` (1.65 Å, 2006), cryo-EM `8CVN` (2.4 Å, SW209415) & `8CWL` (2.9 Å, SW222746, `PMID:36774348`), and crystals `9PFL` (1.65 Å) & `9PFM` (1.88 Å, `PMID:40864846`).

`CHEMBL121967` contacts only `LEU139, ALA140, MET143, GLN148, PRO183, GLY184, PHE185, ILE190, LEU191, NAD302`:
- **Missing essential anchors:** No contact with `Tyr151`, `Ser138`, or `Lys155`. With **`HBD = 0`**, the ligand cannot donate a hydrogen bond to the catalytic oxyanion/Tyr151 network.
- **Consensus score vs MD reality:** `-10.765 kcal/mol` (implying `Kd ≈ 12.8 nM`) is severely inconsistent with **`md_rmsd_mean_A = 4.413 Å`** (`MARGINAL_BINDER`, `md_interaction_kcal = null`) and Round 1's inter-conformation dispersion (`1.304 kcal/mol`). Hydrophobic/π-stacking bias against `Phe185`/`NAD302` likely inflated docking energy without stable residence.

---

## 3. ChEMBL Close-Analog Selectivity Analysis (`≥ 0.70` and `0.61–0.70` Tanimoto)

All nearest neighbors derive from the same `CHEMBL1132384` chromen-2-one D4 antagonist series (`PMID:10479303`) except `CHEMBL567544`:

| ChEMBL ID | Tanimoto | Modification vs `CHEMBL121967` | D4.2 `Ki` (nM) | D2L `Ki` (nM) | D2/D4 Ratio | Other / Notes |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL121967`** | **1.000** | **7-(4-benzylpiperazin-1-ylmethyl)** | **2,700** | NT | — | `pChEMBL 5.57`; `SCHEMBL8435196` |
| **`CHEMBL122140`** | **0.805** | 4-phenylpiperazine (drop 1 `CH2`) | **27.0** | 5,300 | 196 | **100× D4 cliff**; `SCHEMBL8431223` |
| **`CHEMBL333983`** | **0.727** | 4-phenylpiperidine | **19.0** | **91.0** | **4.8** | **142× D4 + potent D2L**; `SCHEMBL8431212` |
| `CHEMBL333658` | 0.696 | 2-methylphenylpiperazine | **16.0** | 1,940 | 121 | `pChEMBL 7.80` |
| `CHEMBL125763` | 0.689 | 4-chlorophenylpiperazine | **93.0** | NT | — | `pChEMBL 7.03` |
| `CHEMBL121993` | 0.667 | 6-substituted phenylpiperazine | **30.0** | 2,170 | 72 | `pChEMBL 7.52` |
| `CHEMBL332001` | 0.660 | 4-phenyl-1,2,3,6-tetrahydropyridine | **4.4** | **121.0** | 27.5 | **614× D4 cliff**; MPTP-like allyl-amine risk |
| `CHEMBL124835` | 0.652 | 4-methylphenylpiperazine | **17.0** | 5,700 | 336 | `pChEMBL 7.77` |
| `CHEMBL121884` | 0.652 | 4-fluorophenylpiperazine | **59.0** | NT | — | `pChEMBL 7.23` |
| `CHEMBL567544` | 0.641 | Phenethyl (no piperazine) | NT | NT | — | CA5A `Ki = 1,600 nM`, CA9 `5,800 nM`, CA12 `7,500 nM` (`CHEMBL1156762`) |
| `CHEMBL123031` | 0.633 | 2-Me-5-Cl-phenylpiperazine | **6.9** | 5,882 | 852 | Functional D4 `IC50 = 5.4 nM`; rat brain DA synthesis active @ `10 mg/kg` IP |
| `CHEMBL123030` | 0.625 | 2,5-dimethylphenylpiperazine | **14.0** | 433.0 | 31 | `pChEMBL 7.85` |

**Key takeaway:** Any SAR expansion on this coumarin-piperazine core walks directly into **single-digit nM D4 and double-digit nM D2L antagonism** (plus `5-HT1A/5-HT2A/D3/alpha-2A` broader scaffold hits in `CHEMBL1132384` and `PMID:23675993`, and **hMAO-B / AChE** inhibition in 7-substituted coumarin-benzylpiperazine hybrids, `PMID:27744252`). Even `CHEMBL121967` itself is **not** clean against `hMAO-B`, `D2/D3`, `5-HT`, `α1A`, or **carbonic anhydrases** (coumarin prodrug/CA motif, `CHEMBL567544` CA5A `1.6 µM`) — all remain **untested**!

---

## 4. Structural Alerts, Reactive Metabolites & Assay Interference

- **Automated PAINS note:** RDKit was unavailable locally; manual inspection shows no canonical Baell & Holloway (`PMID:20131845`) rhodanine/catechol/quinone PAINS core. However, three serious medicinal-chemistry alerts apply:
  1. **Coumarin `3,4-double bond` bioactivation (DILI risk):** The α,β-unsaturated δ-lactone undergoes CYP-mediated epoxidation to reactive **coumarin 3,4-epoxide**, linked to hepatotoxicity when detoxification/GSH or CYP2A6 7-hydroxylation is impaired (`PMID:35140615`, `PMID:42588434`). EFSA maintains a `0.1 mg/kg bw/day` TDI for parent coumarin (non-genotoxic, AMES-negative rodent liver tumors secondary to cytotoxicity). *Caution:* `7-substitution` blocks the major benign human CYP2A6 **7-hydroxylation** pathway, potentially shunting metabolism toward **3,4-epoxidation**!
  2. **Benzylic `C–N` metabolic soft spot & BZP-like metabolite:** Oxidative *N*-debenzylation/cleavage at the two benzylic carbons yields reactive benzaldehyde + **coumarin-7-ylmethylpiperazine** or **1-benzylpiperazine (BZP)-class fragments** (BZP induces GSH depletion, ATP loss, oxidative stress in HepaRG & primary hepatocytes, `PMID:25863214`, plus CYP2D6 substrate/inhibitor DDI risk).
  3. **Fluorescence / optical assay interference (CRITICAL for 15-PGDH):** Standard 15-PGDH HTS assays read **NADH formation at `Ex 340 nm / Em 445–460 nm`**. Substituted coumarins strongly absorb/emit in this exact UV-blue window (`PMID:18363325`), creating severe risk of **false-positive quenching or false-negative autofluorescence** (DSF dyes also suffer coumarin interference, `PMID:23738712`). Orthogonal non-optical readout (LC-MS/MS `PGE2 → 15-keto-PGE2`, SPR/ITC) is mandatory before trusting any biochemical `IC50`.

---

## 5. Free-Concentration Math (`Cmax,u`), Safety Margins & FTO/Liability Table

Assuming reversible competitive inhibition (`Hill = 1`, `Occ = Cmax,u / (Cmax,u + IC50)`), **80–90% target engagement** requires `Cmax,u = 4×` to `9× IC50_15-PGDH`. No experimental human/rodent PK, `fu`, AMES, hERG, or DILI data exist for `CHEMBL121967`.

| Hypothetical `15-PGDH IC50` | Required `Cmax,u` (80%–90% occ.) | Observed `D4 Ki` Margin (`2,700 nM / Cmax,u`) | Min. Required `hERG IC50` (`30×` margin) | Chronic Aging Feasibility |
| :---: | :---: | :---: | :---: | :--- |
| **`1.6 nM`** (`MF-300` parity) | `6.4–14.4 nM` | `188×–422×` | `≥ 0.19–0.43 µM` | Feasible *only* if potency jumps ~1000× & no epoxide/CNS tox |
| **`10 nM`** (optimistic lead) | `40–90 nM` | `30×–67.5×` *(borderline)* | `≥ 1.2–2.7 µM` | Tight; requires >30× D4/D2/hERG clearance + pulse option |
| **`100 nM`** (plausible hit) | `400–900 nM` | **`3.0×–6.8×`** *(FAIL)* | `≥ 12–27 µM` | **Unfeasible** — D4 occupancy 13–25%, likely CNS/QT liability |
| **`1,000 nM`** (typical VS hit) | `4,000–9,000 nM` | **`0.30×–0.68×`** *(ACTIVE D4)* | `≥ 120–270 µM` | **Dead on arrival** — dominated by D4 & off-targets |

*Benchmark note:* Redfern et al. (*Cardiovasc Res* 2003) establish a `30×` provisional `hERG IC50 / Cmax,u` threshold; **chronic non-oncology aging indications generally warrant `≥ 50–100×`**. Because `CHEMBL121967` pairs a basic protonated tertiary piperazine amine (at pH 7.4) with two hydrophobic aromatics (`cLogP 3.11`, `TPSA 36.69 Å²`), it matches the classic **hERG + BBB-penetrant CNS pharmacophore** (`PMID:23675993`).

### Consolidated FTO & Liability Table
| Risk Domain | Severity | Evidence / Verified Anchor | Key Gap / Action Required |
| :--- | :---: | :--- | :--- |
| **MD / Target Binding** | **HIGH** | `RMSD = 4.413 Å` (`MARGINAL_BINDER`), `md_interaction_kcal = null`; misses `Tyr151`, `Ser138`, `Lys155` (`P15428`) | Orthogonal LC-MS/MS `15-PGDH` `IC50` + SPR/ITC & X-ray (`9PFL`/`2GDZ` protocol) |
| **Assay Interference** | **HIGH** | Coumarin UV/blue fluorescence overlaps NADH `340/445–460 nm` (`PMID:18363325`) | Never advance from NADH fluorescence alone; run detergent/LC-MS counter-screen |
| **Patent / FTO** | **MED-HIGH** | `SCHEMBL8435196` hit (unverified claims); Stanford `WO2020252146`/`WO2021252936` cover aging MoU | Full legal claim-charting on `SCHEMBL8435196` & licensing analysis vs Blau filings |
| **Close-Analog Selectivity** | **HIGH** | `CHEMBL122140` (0.805) D4 `27 nM`; `CHEMBL333983` (0.727) D4 `19 nM` / D2L `91 nM` (`PMID:10479303`) | Screen `D2/D3/D4`, `5-HT1A/2A/2B`, `α1A/2A`, `hMAO-A/B`, `AChE`, `CA5A/9/12` |
| **hERG / QT** | **HIGH** | Zero data; classic basic piperazine-diaryl hERG motif (`PMID:23675993`), 30× `Cmax,u` rule | Manual patch-clamp hERG/Nav1.5/Cav1.2 (CiPA) early; target `IC50 > 10 µM` |
| **DILI / Reactive Met.** | **HIGH** | Blocked C7 CYP2A6 hydroxylation → `3,4-epoxide` risk (`PMID:35140615`, `PMID:42588434`); BZP HepaRG tox (`PMID:25863214`) | Human/rat microsome/hepatocyte MetID + GSH/KCN trapping; `CYP2D6/2A6/3A4` TDI |
| **AMES / Genotoxicity** | **MEDIUM** | Parent coumarin AMES-neg (EFSA), **zero** data on `CHEMBL121967` or epoxide metabolites | Bacterial Ames (`±S9`) + in vitro micronucleus before in vivo dosing |
| **On-Target Aging Oncology** | **HIGH** | `15-PGDH` tumor suppressor; blockade drives colon cancer EMT/metastasis (`PMID:36288851`) | **Favor pulsed/intermittent or localized dosing** over chronic systemic exposure; stratify polyp/CRC risk |
| **CNS Penetration** | **MEDIUM** | `TPSA = 36.69 Å²`, `HBD = 0`; analog `CHEMBL123031` active in rat brain @ `10 mg/kg` IP | Measure `Kpuu,brain`; add polarity (`HBD`/`TPSA > 75 Å²`) if peripheral sarcopenia target |

---

## 6. Decision Gate & Remediation Plan

**Recommendation:** **HOLD / DOWNGRADE (`DOWNGRADE_RISK`) — Do not nominate for in vivo aging efficacy studies.**  
Minimum go/no-go package before any medicinal-chemistry investment:
1. **Optical-artifact-free biochemical proof:** Orthogonal LC-MS/MS `PGE2 → 15-keto-PGE2` inhibition assay on recombinant human `15-PGDH` (`± 0.01%` Triton X-100) showing `IC50 ≤ 100 nM` **and** SPR/ITC direct binding (`1:1`, stoichiometric). Kill immediately if `IC50 > 1 µM`.
2. **Primary counter-screens:** Human `D4`, `D2L`, `hMAO-B`, `AChE`, `5-HT2B`, `CA5A`, and `hERG` patch-clamp (`≥ 30×` selectivity window over `15-PGDH IC50`; prefer `≥ 100×` for chronic aging).
3. **Metabolic/safety triage:** HLM/RLM clearance + GSH trapping (rule out coumarin 3,4-epoxide and benzylic cleavage) and AMES (`±S9`), alongside formal legal retrieval of **SureChEMBL `8435196`** and `WO2020252146` / `WO2021252936` claims.
4. **If hit is confirmed:** Deprioritize chronic systemic dosing; evaluate **pulsed/localized regeneration regimens** (e.g., acute injury or topical/targeted delivery) and redesign away from both the unsubstituted `3,4-coumarin` double bond and the `7-methyl-benzylpiperazine` basic amine to improve `Tyr151/Ser138/Lys155` engagement, reduce BBB exposure, and escape the `D4/D2` pharmacophore.