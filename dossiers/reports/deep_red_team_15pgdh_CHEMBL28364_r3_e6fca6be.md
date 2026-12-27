<!-- task_key=deep_red_team:15pgdh_CHEMBL28364:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `15pgdh_CHEMBL28364`

**Verdict:** `DOWNGRADE_RISK` (reversing Round 2 `PROMISING_NOVEL`) | **Target:** 15-PGDH (`HPGD`, `CHEMBL1293255`, `UniProt:P15428`)  
**Compound:** `CHEMBL28364` | `CID:13079670` | CAS `61439-49-4` | `DTXSID30517530` | `SCHEMBL11257944` | `AKOS002633715`  
**Name/InChIKey:** 4-{[([1,1'-Biphenyl]-4-yl)methyl]amino}benzoic acid (`C20H17NO2`, `ZOCLJCAVNUJTFZ-UHFFFAOYSA-N`)  
**SMILES:** `O=C(O)c1ccc(NCc2ccc(-c3ccccc3)cc2)cc1` (free acid of ethyl ester `CHEMBL31984`, `CID:13079671`)  
**Props:** MW `303.36` (PubChem `303.4`), `ALogP=4.66` (`XLogP=4.6`), `TPSA=49.33 Å²`, `HBD=2`, `HBA=2` (ChEMBL)/`3` (PubChem), `RTB=5`, `ArRings=3`, `QED=0.72`, `Ro5=0`. Est. `pKa≈4.5–4.8` → **`logD7.4≈1.70–2.06`** (`99.75–99.87%` ionized carboxylate at pH `7.4`).

## 1. Executive Summary & Reversal Rationale

Prior round rated `CHEMBL28364` `PROMISING_NOVEL` (*-10.168 kcal/mol, RMSD 1.581 Å, QED 0.72, PAINS 0, "without toxicity"*). Multi-source verification shows **0 experimental 15-PGDH records** and invalidates novelty, selectivity, and safety assumptions:

1. **Known 1983 hypolipidemic scaffold:** Tested *in vivo* in rats as a cetaben (`CHEMBL31907`, Phase 2 max, unapproved) analog (`CHEMBL1122501`, `PMID:6604816`, `DOI:10.1021/jm00364a009`, *J. Med. Chem.* 1983, 26:1378–1393). At `0.10%` diet, `CHEMBL28364` gave `42%` of control TG (~58% TG lowering), `90–98%` of control sterol (minimal), and `7.0%` ACAT (`CHEMBL285`, `O70536`) inhibition—uncharacterized *in vivo* lipid pharmacology.
2. **CoM patentability destroyed; no proven 15-PGDH FTO block:** PubChem links `CID:13079670` to expired American Cyanamid antilipidemic patents (`US-4185115-A`, `US-4350822-A`) and IRM LLC's GPR20 filing (`WO-2008121570-A1`, 20-yr term to `~2028-03-20`). This precludes `PATENT_BLOCK` on 15-PGDH use, yet eliminates CoM value amid crowded IP (`US-11345702-B1`, `PMID:40104792`) and clinical **`MF-300`**.
3. **Close-analog off-target hits (`≥0.70` Tanimoto):** Task `max_tanimoto=0.2542` covers *15-PGDH actives only*. Across ChEMBL, 5 distinct analogs `≥0.70` exist; `CHEMBL32051` (`0.81`) and `CHEMBL3264962` (`0.71`) inhibit **hCA I/II at `Ki=56.7–200.5 nM`** (`PMID:24746465`), alongside `5αR2` and `GPR40`.
4. **Free-concentration & tox gaps:** `SW033291` (`CHEMBL4061483`) shows `PPB=99.98%` (`fu=0.0002`), reducing `Cmax,tot=1,500 nM` to **`Cmax,u=0.30 nM`** (`PMID:28398755`). Zero `PPB`, `AMES`, `hERG`, `DILI`, or `QT` data exist for `CHEMBL28364`.

## 2. Patent, Prior-Art & Clinical FTO Audit

No `SRC:PAT` hit links `61439-49-4` or biphenylmethyl-PABA to 15-PGDH, but **5 PubChem PatentIDs** (`US-4185115-A`/`US4185115`, `US-4350822-A`/`US4350822`, `WO-2008121570-A1`) index `CID:13079670`. *(Note: Google Patents returned HTTP `503` and PubChem patent web pages hit reCAPTCHA; metadata below comes from PubChem PUGView Patent JSON and EuropePMC REST APIs. National-phase grant status and exact claims require counsel review.)*

| Patent / Pub | Assignee / Sponsor | Key Dates | Scope | FTO / IP Status |
| :--- | :--- | :--- | :--- | :--- |
| **`US-4185115-A`** (`DE2609962`, `FR2303534`, `GB1535967`, `JP51113838`, etc.) | American Cyanamid Co. (Albright, Miner, Shepherd) | Prio `1975-03-12`; Grant `1980-01-22` | Antilipidemic *p*-[aryl(alkyl/alkenyl)amino]benzoic acids/esters/salts | **Expired** (~1997). No FTO block; **kills CoM novelty**. |
| **`US-4350822-A`** | American Cyanamid Co. (same inventors) | Prio `1975-03-12`; Filed `1979-03-15`; Grant `1982-09-21` | Related antilipidemic *p*-aminobenzoic acids | **Expired** (~1999). No FTO block; **kills CoM novelty**. |
| **`WO-2008121570-A1`** (`WO2008US57622`) | IRM LLC (Epple, Azimioara, Cow, Russo, Nikulin, Lelais) | Prio `2007-03-29`; Filed `2008-03-20`; Pub `2008-10-09` | **GPR20** modulators (`A61P3/00,04,06`: metabolic/obesity/lipids) | No 15-PGDH claim; term to **`~2028-03-20`**. National phase **unverified**; clear residual CoM claims & screen **GPR20**. |
| **`US-11345702-B1`** (`CHEMBL5729136`) | MyoForte Therapeutics Inc. (Rai, Booth, Green) | Prio `2020-01-23`; Grant `2022-05-31` | 15-PGDH inhibitors (`CHEMBL5915247`, `IC50=0.5 nM`) | Active competitor IP; orthogonal indole-amide scaffold. |
| **`PMID:40104792`** (`CHEMBL6115043`) | Patent Highlight (*ACS Med Chem Lett* 2025, 16:366–367) | Pub `2025-03-13` | 5,6-/6,6-fused bicyclic 15-PGDH modulators (`CHEMBL6151495`, `IC50=0.05 nM`) | Crowded IP & picomolar potency bar; orthogonal scaffold. |

**Clinical Competition (`ClinicalTrials.gov`):** `0` trials for `CHEMBL28364`. **Epirium Bio Inc.** (MyoForte/`MF-300`, `PMC11693172`) completed Phase 1 **`NCT07613684`** (`n=100`, SAD `75–800 mg`, MAD `75–200 mg`, food effect `500 mg`, primary completion `2025-10-09`) and lists Phase 2b **`NCT07921420`** (`NOT_YET_RECRUITING`, `n=225`, sarcopenia ≥65 yrs, `75/200 mg` QD × `24 wk`, `5xCST`, start `2027-01-01`). Aging/sarcopenia/CNS relevance is accelerating (`PMID:43176735`, `PMID:43017731`, `PMID:42228536`, `PMID:41308124`, `PMID:40397680`).

## 3. Structural Check & ChEMBL Close Analogs (`≥0.70` Tanimoto)

**Active-site check (`UniProt:P15428`; PDB `2GDZ`, `9PFM`, `9PFL`, `12YV`, `8FD8`):** Canonical catalytic/NAD sites are `TYR151` (proton acceptor), `SER138`/`GLN148` (substrate), `LYS155` (NAD⁺), and `12–20/36–37/63–65/91/151–155/186–188` (NAD⁺). Docked contacts (`GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A, SER138_A, THR246_A`) sit near the substrate pocket **but omit `TYR151` and `LYS155`**. Co-crystal ligands (`9PFM` `SWL`, `12YV` `A1DEI`, `9PFL` `A1CH2`) are neutral heteroaromatics, not carboxylates.

| ChEMBL ID | Sim | MW / ALogP | Delta vs Parent | Verified Activity & Citation | Flag |
| :--- | :---: | :---: | :--- | :--- | :---: |
| **`CHEMBL28364`** | `1.000` | `303.4`/`4.66` | Parent acid | Rat TG `42%` ctrl (`0.10%` diet), sterol `90–98%`; ACAT `7.0%` (`PMID:6604816`) | Unclear MoA |
| **`CHEMBL32051`** | **`0.806`** | `227.3`/`3.00` | −Ph (*N*-benzyl-PABA) | **hCA I `Ki=56.7 nM`**, **hCA II `Ki=123.2 nM`** (`CHEMBL3259683`, `PMID:24746465`); TG `65%` | **HIGH** |
| **`CHEMBL381789`** | `0.735` | `331.4`/`4.23` | +benzoyl spacer | **h5αR2 (`CHEMBL1856`) `60%` inhib @ `10 µM`** (`CHEMBL1147727`, `PMID:16420060`) | **MOD** |
| **`CHEMBL1783630`** | `0.722` | `361.4`/`4.64` | Phenylurea swap | HIF-1α (`CHEMBL4261`) `IC50>100 µM` (`PMID:19435661`) | LOW |
| **`CHEMBL233223`** | `0.714` | `317.4`/`4.59` | `+CH2` phenylacetic | **hGPR40 (`CHEMBL4422`) `EC50=12.3 µM`**, `69%` max (`CHEMBL1146379`, `PMID:17240142`) | **MOD** |
| **`CHEMBL3264962`** | `0.706` | `243.3`/`2.70` | `4-OH` benzyl | **hCA I `Ki=116.4 nM`**, **hCA II `Ki=200.5 nM`** (`PMID:24746465`) | **HIGH** |

*(`CHEMBL31984`, ethyl ester, `MW 331.4`, `ALogP 5.14`, `Ro5=1`, ACAT `19%`, rat TG `52%` at `0.10%` diet; Cetaben `CHEMBL31907` stalled in Phase 2.)*

## 4. PK Benchmarks, Free-Concentration Math & On-Target Safety

| Compound | 15-PGDH Potency | `PPB` / `fu` | `Cmax,tot` (Dose) | `Cmax,u` | Ratio & Key ADME |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`SW033291`** (`CHEMBL4061483`) | `Ki=0.1 nM`; `IC50=2.2 nM` | `99.98%` / `0.0002` | `1,500 nM` (`10 mg/kg IP` mouse) | **`0.30 nM`** | **`3.0× Ki`** (`0.14× IC50`); 3 h `Cp,u=0.052 nM`; sol `0.3 µg/mL`, S9 `t1/2=1.38 h` (`PMID:28398755`) |
| **`CHEMBL5220884`** (quinoxaline) | `IC50=3.0 nM` (`PMID:36322935`) | NR | `2,384 nM` (`10 mg/kg PO`); `16,061 nM` (`IP`) | NR | Sol `56 µg/mL`, S9 `t1/2=4.0 h`, **`F=63%`**, IV `CL=30 mL/min/kg` (`CHEMBL5214995`) |
| **`CHEMBL28364`** | **Untested** | Est. `99–99.8%` (`fu=0.002–0.01`, HSA acid) | **Unknown** | Target `1–3× IC50` | Requires high total plasma load (below) |

**Required `Cmax,tot` (`MW=303.36`) for `Cmax,u/IC50 = 1×` (`50%` occ) / `3×` (`~75%` occ):**
- Hypothetical `IC50=10 nM`: `fu=0.005` → `2.0 µM` (`607 ng/mL`) / `6.0 µM`; `fu=0.0002` → `50 µM` (`15.2 µg/mL`) / `150 µM`.
- Hypothetical `IC50=100 nM`: `fu=0.01` → `10 µM` (`3,034 ng/mL`) / `30 µM`; `fu=0.005` → **`20 µM` (`6,067 ng/mL`) / `60 µM`**. At `Cmax,u=100–300 nM`, free drug equals **`0.8×–5.3×` of `CHEMBL32051` hCA I/II `Ki` (`56.7–123.2 nM`)**.
- Hypothetical `IC50=1,000 nM`: `fu=0.005–0.01` → **`100–200 µM` (`30–61 µg/mL`)** for `1× IC50` (**undruggable**).

**On-Target `HPGD` Liability & Dosing:** Biallelic `HPGD` LOF causes **primary hypertrophic osteoarthropathy (`PHOAR1`) / cranioosteoarthropathy** (`PMID:19568269`, `PMID:20406614`, `PMID:33852188`). `15-PGDH` is also a **colorectal tumor suppressor**; loss promotes colon tumors and **celecoxib resistance** (`PMID:15542609`, `PMID:25503930`, `PMID:30931980`). Indefinite daily exposure in older adults (high adenoma prevalence) is risky; **pulsed/time-limited** (cf. `MF-300` `24 wk` `NCT07921420`) or local dosing is preferred.

## 5. Structured FTO & Liability Table

| Domain | Risk | Evidence / Mechanism | Required Gate / Assay |
| :--- | :---: | :--- | :--- |
| **On-target potency** | **CRITICAL** | `0` nM data; misses `TYR151`/`LYS155`; bar `0.05–3.0 nM` | Human `15-PGDH` **LC-MS `PGE2→15-keto-PGE2`** `IC50` (**kill if `>1 µM`**) |
| **FTO / IP value** | **HIGH** | Expired `US-4185115-A`/`US-4350822-A` kill CoM; `WO-2008121570-A1` (`~2028-03-20`) unverified; `US-11345702-B1` | Counsel claim/national-phase audit; scaffold hop for CoM IP |
| **Selectivity** | **HIGH** | `CHEMBL32051` hCA I/II `56.7/123.2 nM`; `5αR2`; `GPR40`; `GPR20`; rat TG lowering | Counter-screen **hCA I/II/IV/IX, GPR20, GPR40, 5αR1/2, 11β/17β-HSD, SOAT1** |
| **Metabolites / DILI** | **MOD–HIGH** | Benzoic acyl glucuronide (`PMID:32681884`, `PMID:32002533`, `PMID:41588972`; less reactive than phenylacetic AG, `PMID:37515456`) + acyl-CoA; *N*-debenzylation → PABA + **4-biphenylcarboxaldehyde** *(cannot release 4-aminobiphenyl due to `-CH2-`)* | Hepatocyte MetID, AG `t1/2` (pH 7.4), GSH trap, `BSEP`/`OATP1B1/1B3` |
| **AMES / Phototox** | **FLAG (NR)** | Secondary aromatic amine class alert (missed by `PAINS=0`) + UV-absorbing biphenyl-PABA chromophore | **Ames ±S9** (`5-strain`), micronucleus, **3T3 NRU phototoxicity** |
| **hERG / QT** | **FLAG (NR)** | Acidic `pKa` lowers basic-amine hERG risk, but `Cmax,tot=10–60 µM` threatens ion channels | Patch-clamp **hERG/Nav1.5/Cav1.2** (`IC50 > 30× Cmax,u`) |
| **PK / PPB / CNS** | **HIGH** | Lipophilic biphenyl acid → HSA binding (`PPB>99%`), `OATP/OAT` clearance, low BBB (`Kp,uu`) | RED **PPB** (m/h), kinetic sol., `Caco-2`, `MLM/HLM`, rat `PO/IV` PK |
| **Assay artifacts** | **MOD–HIGH** | Planar `3-ring` acid aggregation `>5–10 µM`; biphenyl-PABA absorbs near **`340 nm` (NADH readout)** | `±0.01%` Triton X-100, DLS, orthogonal **LC-MS/MS** assay |
| **On-target safety** | **HIGH** | `PHOAR1` (`PMID:19568269`); colon tumor suppressor (`PMID:15542609`, `PMID:25503930`) | Pulse/local regimen; GI polyp exclusion; urinary `PGEM` PD cap |

## 6. Recommendation

**Assign `DOWNGRADE_RISK` (no *in vivo* aging spend).** Run a gated kill-switch: (1) detergent-controlled LC-MS human `15-PGDH` `IC50` (**no-go if `>1 µM`**); (2) `hCA I/II`, `GPR20`, `GPR40`, `5αR2`, and SDR counter-screens + `PPB`/MetID; (3) `Ames ±S9`, `hERG`, `3T3` phototoxicity, and `WO-2008121570-A1` counsel clearance. Unless sub-`50 nM` potency with `>100×` hCA I/II selectivity is proven, pivot to a novel, patentable, non-acidic, non-aniline chemotype.