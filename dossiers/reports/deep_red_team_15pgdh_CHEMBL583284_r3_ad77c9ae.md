<!-- task_key=deep_red_team:15pgdh_CHEMBL583284:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `15pgdh_CHEMBL583284` (`CHEMBL583284` / CID `24178187`)

**Verdict: `DOWNGRADE_RISK`** (downgraded from prior `PROMISING_NOVEL`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`, `HPGD`, `CHEMBL1293255`, `UniProt:P15428`)  
**Compound:** `5-fluoro-2-methoxy-N-(quinolin-3-yl)benzenesulfonamide` (`COc1ccc(F)cc1S(=O)(=O)Nc1cnc2ccccc2c1`, `InChIKey: OTPRETHMSRRHTI-UHFFFAOYSA-N`, `BDBM50299543`, `MLS-0202011.0001`)

---

## 1. Executive Summary

The prior `PROMISING_NOVEL` designation rested solely on `CHEMBL583284`'s attractive physicochemical profile (`QED 0.80`, `ALogP 3.18`, `0` Ro5 violations), `STABLE_BINDER` MD metrics (`-9.776 kcal/mol`, RMSD `1.072 Å`), and `3` inactive (`>10,000 nM`) direct ChEMBL records. Multi-source deep auditing overturns that optimism on **four convergent red-team axes**:

1. **Severe Scaffold-Class TNAP (`ALPL`, `CHEMBL5979`) Off-Target Liability:** `CHEMBL583284` is a member of the Sanford-Burnham `2-methoxy-5-X-N-(quinolin-3-yl)benzenesulfonamide` TNAP inhibitor series (`PMID:19821572`, `CHEMBL1154612`). **9 of 10** tested `≥70%` Tanimoto analogs in ChEMBL are nanomolar TNAP inhibitors (**`6–650 nM`**), and **critical precedent** (`CHEMBL1606455`, `5-CO2Me`) shows that a compound testing `>10,000 nM` in `AID=1056` still tested **`550 nM`** in the pNPP/Tris pH 7.5 kinetic assay of `US-10370333-B2` (`CHEMBL5727238`). `CHEMBL583284` has **never** been tested in the physiological `PPi` assay (`AID=1372334`), where analogs gain **12–308× potency**.
2. **Negative Direct Read-Across on 15-PGDH (`HPGD`) & `CYP2C19` Flag:** Its nearest `79.2%` Tanimoto neighbor (`CHEMBL567850`, `CID:2931238`, `5-OMe`) tested **Inactive** in the NCGC `15-PGDH` qHTS assay (`AID=894`) and **Active** against **`CYP2C19`** (`AID=778`).
3. **High Markush Patent / FTO Collision Risk:** Although `CHEMBL583284` itself has `0` PubChem `PatentID` links and `0` ChEMBL records in `US-10370333-B2`, **both** its exact `5-fluoro-2-methoxybenzenesulfonamide` warhead (`CHEMBL568090`, `CHEMBL4217036`, `CHEMBL5831230`, `IC50 <100 nM`) **and** its `quinolin-3-yl` headgroup (`CHEMBL1569928`, `CHEMBL6060835`, `CHEMBL4215759`, `CHEMBL5894186`, `CHEMBL1606455`) are exemplified in the **same granted US patent (`US-10370333-B2`, 2019)**, surrounded by `11–51` patent filings per close analog through `2026`.
4. **Structural/Pose, PK, Tox & Mechanism-Level Gaps:** The docked contact list omits induced-fit lid-closing hinges **`PHE185` and `TYR217`** (`PMID:36774348`) and catalytic **`TYR151`/`SER138`**. Zero experimental `15-PGDH`, `hERG`, `AMES`, `DILI`, `QT`, or PK/`fu,p` data exist for `CHEMBL583284`. Chronic systemic 15-PGDH inhibition carries validated colon tumor-suppressor oncology risk (`PMID:16880406`, `PMID:19470469`, `PMID:39971253`).

---

## 2. Structural Verification, Alerts & Data-Hygiene Hazard

| Property / Identifier | Verified Value | Source / Red-Team Note |
| :--- | :--- | :--- |
| Formula / MW | `C16H13FN2O3S` / `332.36` (`332.4`) | ChEMBL / PubChem `CID:24178187` |
| Lipophilicity / Polarity | `ALogP 3.18` / `XLogP 2.8`; `PSA 68.29` / `TPSA 76.7 Å²` | Drug-like; amphoteric arylsulfonamide |
| HBD / HBA / RotB / Rings | `1` / `4` (`6` PubChem) / `4` / `3` aromatic | **`Fsp3 = 1/16 = 0.0625`** (flat, sp²-rich) |
| Drug-Likeness / Alerts | `QED 0.80`; `0` Ro5; `NP-likeness -2.04` | ChEMBL alert **`1064`** (`MLSMR Hetero_hetero`, prio 3, sulfonamide S–N); RDKit unavailable locally |
| Assay-Interference Read-Across | `CID:2931238` (`5-OMe`): **Inactive** in `AID=411`, `1006`, `1027` (luciferase), `AID=430/431/463/620` (cytotox), `AID=504466` (HEK293T genotox), `AID=940/1422` (`EP2`) | Low overt luciferase/cytotox promiscuity, but **qHTS `SMN2` `158.5 nM`** & `LMNA` `6.3 µM` hits on `5-OMe` warrant counter-screening |
| **Catalog Hygiene Hazard** | Erroneous PubChem synonym on `CID:24178187`: `"5-Chloro-2-methoxy-N-(quinolin-3-yl)benzenesulfonamide"` | Mislabels `5-F` as `5-Cl` (`CHEMBL1569928`, `CID:4679684`, **`6 nM` PPi TNAP**); confirm identity by `LC-MS`/`19F-NMR` before purchase |

**Binding-Site Audit (`UniProt:P15428` / RCSB PDB):** Across `PDB:2GDZ` (`1.65 Å`, `NAD+`), `PDB:8CVN` (`2.4 Å`, `SW209415`/`SWL`), `PDB:8CWL` (`2.9 Å`, `SW222746`/`RLD`), and `PDB:9PFM` (`1.88 Å`, `SWL`), the docked residue set (`ALA140`, `ASN95`, `GLN148`, `GLY184`, `ILE190`, `ILE194`, `LEU139`, `MET143`, `MET213`, `NAD301`) overlaps **`8/9` (`8CVN`) to `9/9` (`8CWL`, `9PFM`)** with the genuine physiological substrate/inhibitor site (only `GLY184`/`ILE190` are within `4.5 Å` of `NAD+`). **Critical omission:** `CHEMBL583284`'s contact list lacks **`PHE185` and `TYR217`**—the induced-fit lid-closing hinges driving sub-nanomolar potency of `SW209415`/`SW222746` (`PMID:36774348`)—plus catalytic **`TYR151`/`SER138`** and **`THR246`/`SER248`**. Low-nM potency via rigid consensus docking (`-9.776 kcal/mol`) should therefore not be assumed.

---

## 3. ChEMBL Close-Analog Selectivity & SAR (`≥70%` Tanimoto + Key `5-F` Analogs)

| ChEMBL ID (CID) | Sim. | Modif. vs `5-F` | TNAP `AID=1056` / COS1 (`nM`) | TNAP `PPi` `AID=1372334` (`nM`) | `US-10370333-B2` (`nM`) | Other Verified Data / PatentIDs |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL583284`** (`24178187`) | `100%` | **`5-F`** (target) | `>10,000` (COS1 & `1056`) | **Untested** | Absent (`0`) | `GAPDH >10,000`; `0` PatentIDs |
| `CHEMBL571720` (`24178213`) | `79.2%` | `5-Me` | `649` / `650` | Untested | Absent (`0`) | RLM `48%`, PAMPA `7%`, sol `71.6 µg/mL`; `0` pat |
| `CHEMBL567850` (`2931238`) | `79.2%` | `5-OMe` | `125–237` / `190` (`Ki 340–590`) | **`15`** (WB `6,140`) | Absent (`0`) | **`AID=894` HPGD Inactive**; **`CYP2C19` Active**; RLM `78%`; rat `Cmax 4,356 nM`; **`51` pat** |
| `CHEMBL1569928` (`4679684`) | `77.6%` | `5-Cl` | `1,850` (`1056`) | **`6`** (WB `4,510`) | **`<100`** | `308×` PPi shift vs `1056`; **`16` pat** |
| `CHEMBL569639` (`16654644`) | `77.6%` | `5-Br` | `91–141` / `120` | **`6`** (WB `>20,000`) | Absent (`0`) | RLM `49%`, PAMPA `54%`, sol `37.9 µg/mL`; **`27` pat** |
| `CHEMBL4215759` (`89768386`) | `76.5%` | `5-CF3` | Untested | **`26`** (WB `>20,000`) | `550` | **`12` pat** |
| `CHEMBL5854631` (`56684289`) | `76.0%` | `5-Ph` | Untested | Untested | `>1,000` | **`13` pat** |
| `CHEMBL5894186` (`89768209`) | `73.6%` | `5-OCF3` | Untested | Untested | `550` | **`11` pat** |
| `CHEMBL4216295` (`89768682`) | `73.1%` | `5-CN` | Untested | **`38`** | Absent (`0`) | **`14` pat** |
| **`CHEMBL1606455`** (`24178185`) | `73.1%` | `5-CO2Me` | **`>10,000`** (`1056`) | Untested | **`550`** | **Flips from `>10 µM` to `550 nM`!** **`16` pat** |
| `CHEMBL1731166` (`976448`) | `70.8%` | `naphthalen-2-yl` | `>100,000` | Untested | Absent (`0`) | No quinoline N; `0` pat |
| `CHEMBL6060835` (`89768545`) | `70.4%` | `5-CONHMe` | Untested | Untested | **`<100`** | **`12` pat** |
| `CHEMBL568090` (`—`) | `62.7%` | `5-F`, `pyridin-3-yl` | — | — | **`<100`** | Proves `5-F` ring retains potent TNAP binding |
| `CHEMBL4217036` (`—`) | `<70%` | `5-F` `SBI-425` analog | — | — | **`<100`** | `5-F` + `5-CONH2-pyridin-3-yl` |

**Key Selectivity Takeaways:** `CHEMBL583284` cannot rely on `AID=1056 >10,000 nM` to exclude TNAP inhibition, given the `CHEMBL1606455` assay-flip (`>10 µM → 550 nM`) and the `12.7×` (`5-OMe`), `20.0×` (`5-Br`), and `308.3×` (`5-Cl`) physiological `PPi` potency shifts. `CHEMBL567850` is selective over PLAP/IAP/GCAP (`>100 µM`), NPP1 (`<9.5%`), and PHOSPHO1 (`7.4%`), confirming the scaffold targets TNAP specifically.

---

## 4. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

*Method note:* Direct PubChem `PatentID` xrefs, ChEMBL `PATENT` documents, and EuropePMC `SRC:PAT` were verified. Google Patents returned HTTP `503` and OpenAlex HTTP `429`, so **verbatim Claim-1 text was not retrieved**; assignees/titles are cited only where returned verbatim by APIs.

| Patent Cluster / Document | Scope & Link to `CHEMBL583284` | FTO Risk Level |
| :--- | :--- | :---: |
| **`US-10370333-B2` (2019, `CHEMBL5727238`, `BindingDB_8635_1`)** — *"Sulfonamide compounds and uses as TNAP inhibitors"* | `507` bioactivities. **Directly exemplifies BOTH** the `5-fluoro-2-methoxybenzenesulfonamide` ring (`CHEMBL568090`, `CHEMBL4217036`, `CHEMBL5831230`, `CHEMBL5786985`, `CHEMBL6018398`, `CHEMBL5965021`) **and** `quinolin-3-yl` analogs (`CHEMBL1569928`, `CHEMBL4215759`, `CHEMBL5894186`, `CHEMBL1606455`, `CHEMBL6060835`, `CHEMBL5854631`). `CHEMBL583284` itself: `0` ChEMBL rows. | **HIGH** (likely Markush genus coverage of `5-F` via `5-halo`; Claim-1 audit mandatory) |
| **`WO-2013126608-A1` / `US-9458147-B2` / `US-9884826-B2` / `EP-2817292-A1` / `CA-2865071-C` / `RU-2627701-C2` / `CN-104334527-A/B`** | Shared family linked across `5-Cl` (`16` pat), `5-Br` (`27`), `5-CF3` (`12`), `5-CN` (`14`), `5-OCF3` (`11`), `5-CO2Me` (`16`), `5-CONHMe` (`12`), `5-Ph` (`13`). Active US/EP/CA prosecution wave. | **HIGH** (parallel composition-of-matter / TNAP genus risk) |
| **`WO-2009017863-A2` / `US-8119693-B2` / `US-8686003-B2` / `WO-2009143150-A2` / `EP-2291372-A2` / `EP-2433496-A1`** | Earlier 2009 TNAP arylsulfonamide filings linked to `CHEMBL567850`/`CHEMBL569639` (`EP-2291372`: *"Intestinal alkaline phosphatase modulators and uses thereof"*). Approaching 2029 expiry. | **MODERATE** (prior-art disclosure; check family claims) |
| **Recent Filings (2020–2026) on `5-OMe` / `5-Cl`** | `US-11407729-B2`, `US-12310965-B2`, `EP-3941459-B1`, `EP-4069368-B1`, `WO-2020190912-A1`, `WO-2020205527-A1`, `WO-2021113512-A1`, `WO-2022271798-A1`, `WO-2024030976-A2`, `US-20240398767-A1`, `US-20260250318-A1` | **MODERATE–HIGH** (unverified claim scope; requires counsel search) |
| **15-PGDH Method-of-Use IP (`SW033291` / others)** | `US-9789116-B2`, `US-9790233-B2`, `US-10301320-B2`, `US-10869871-B2` (2017–2020, *"Compositions and methods of modulating 15-PGDH / short-chain dehydrogenase activity"*); `US-8637558-B2` (TZD); `US-7705041` / `WO-2004073594` (skin pigmentation). | **MODERATE** (target/indication use-patent risk; scaffold distinct from `SW033291`) |

**FTO Conclusion:** Not a confirmed verbatim `PATENT_BLOCK` (Claim 1 unverified), **but unacceptable FTO uncertainty** to advance without formal legal freedom-to-operate clearance on `US-10370333-B2` and its 2013–2026 continuations.

---

## 5. Clinical PK, Unbound `Cmax,u` Math & Safety / Liability Matrix

**Clinical Landscape:** `ClinicalTrials.gov` v2 returns **`0` interventional trials** of direct small-molecule 15-PGDH inhibitors (`SW033291`, `MF-766`, `BGC-001`: `0` hits; only indirect/observational entries e.g. `NCT01465113`, `NCT01403103`, `NCT00923949`, `NCT01661764`, `NCT07751263`). Recent aging literature (`PMID:33303683`, `PMID:40397680`, `PMID:41308124`, `PMID:42228536`, `PMID:43017731`, `PMID:43176735`) remains preclinical.

**Free-Concentration (`Cmax,u`) Scenario Table** *(experimental `fu,p` is unmeasured for `CHEMBL583284`/`CHEMBL567850`/`SW033291`; scenarios below are strictly illustrative sensitivity bounds)*:

| Compound (Dose / Species) | `Cmax,total` (`nM`) | `AUC` (`ng·h/mL`) / `t1/2` | Illustrative `fu,p` | `Cmax,u` (`nM`) | `Cmax,u / Target IC50` (or `Ki`) | Liability / Margin Implication |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`SW033291`** (`CHEMBL4061483`, `10 mg/kg i.p.`, CD1 mouse) | `1,500` | `1,383` / S9 `1.38 h` | `0.01` (`ALogP 6.18`) | `15.0` | `150×` (`Ki 0.1 nM`); `5.9–12.2×` (`IC50 1.23–2.53 nM`) | High benchmark bar; short clearance |
| **`SBI-425`** (`CHEMBL4208605`, `10 mg/kg p.o.`, mouse, `F=58%`) | `520,803` | `848,000` / `2.3 h` | `0.01` | `5,208` | `326×` (`TNAP PPi 16 nM`); `50×` (WB `105 nM`) | Massive exposure; **osteoid defect in CKD rats** (`PMID:34452102`) |
| **`CHEMBL567850`** (`5-OMe`, `4.13 mg/kg s.c.`, rat, `PMID:19821572`) | `4,356` | ND / RLM `78%` @30 min | `0.10` | `435.6` | **`29.0×`** (`TNAP 15 nM`) | Strong TNAP inhibition; needs `15-PGDH IC50 ≤44 nM` for `10×` |
| **`CHEMBL567850`** (same exposure) | `4,356` | — | `0.05` | `217.8` | **`14.5×`** (`TNAP 15 nM`) | `hERG` Redfern `30×` needs `IC50 ≥6.5 µM` |
| **`CHEMBL567850`** (same exposure) | `4,356` | — | `0.01` | `43.6` | **`2.9×`** (`TNAP 15 nM`) | Still above TNAP `IC50`; `409×` WB shift (`6,140 nM`) flags high PPB |
| **`CHEMBL567850`** (same exposure) | `4,356` | — | `0.005` | `21.8` | **`1.5×`** (`TNAP 15 nM`) | `15-PGDH` needs `≤2–7 nM` for `3–10×` cover |

**Translational Safety & Liability Matrix:**

| Domain | Status / Evidence | Risk | Required Mitigation / Gate |
| :--- | :--- | :---: | :--- |
| **TNAP (`ALPL`) Hypomineralization / PLP** | `9/10` analogs `6–650 nM`; `SBI-425` increases osteoid in CKD rats (`PMID:34452102`); HPP causes osteomalacia & PLP-linked seizures (`PMID:41055578`, `PMID:3350970`); cerebral microvascular TNAP loss disrupts BBB (`PMID:31778743`) | **HIGH** | Human recombinant TNAP w/ **`PPi` at pH 7.4** + whole-blood `pNPP`; gate: `IC50 >10 µM` (`≥30× Cmax,u`) |
| **On-Target Chronic 15-PGDH Oncology Risk** | `15-PGDH` is a validated colon tumor suppressor; KO abrogates celecoxib `85%` adenoma prevention (`PMID:16880406`, `PMID:19470469`, `PMID:39971253`) | **HIGH** | **Pulse/intermittent** or **local/intra-articular** dosing only (cf. OA `PMID:41308124`); avoid chronic high-AUC systemic exposure |
| **CYP / DDI (`CYP2C19`)** | `CHEMBL567850` **Active** in `CYP2C19` (`AID=778`), Inactive `CYP2C9` (`AID=777`); quinoline N can coordinate heme Fe | **MOD–HIGH** | Full 5-CYP panel (`1A2, 2C9, 2C19, 2D6, 3A4`) incl. TDI |
| **hERG / QT** | Unmeasured; `Fsp3 0.0625`, `3` aromatic rings, `ALogP 3.18` (flat basic quinoline-arylsulfonamide) | **MODERATE** | Automated patch-clamp `hERG` (`IC50 / Cmax,u ≥30×`), `Nav1.5`/`Cav1.2` |
| **AMES / Genotox / DILI / Reactive Metab.** | Unmeasured directly (`5-OMe` negative in HEK293T genotox `AID=504466` & cytotox `AID=430/431/463/620`); `2-OMe` aryl ring → `O`-demethylation / quinone-imine check; `3-aminoquinoline` hydrolysis → mutagenicity risk | **MODERATE** | Ames (`±S9`, `TA98/100/1535`), MNT, HepG2/PHH, GSH trapping (`±NADPH`), `BSEP`, human/rat hepatocyte `CLint` |
| **Primary Target Potency (`15-PGDH`)** | `0` direct data; `79.2%` analog `CHEMBL567850` **Inactive** in `AID=894`; missing `PHE185`/`TYR217` lid contacts | **HIGH** | Confirm identity (`LC-MS`/`19F-NMR`), then recombinant human `15-PGDH` `IC50`/`Ki` vs `SW033291` (`0.1–2.5 nM`) & `ML148` (`56–71 nM`, `PMID:25834895`) + cellular `PGE2` shift (A549) |

---

## 6. Recommended Action Plan (Stage-Gate)

**Do NOT advance `CHEMBL583284` for chronic systemic longevity dosing or in vivo studies without clearing Gate 1:**
1. **Identity & Enzymology (Gate 1):** Verify pure `5-F` stock (avoid `5-Cl` mislabeling!), run recombinant human `15-PGDH` dose-response (`Ki`/`IC50`, thermal shift) **in parallel** with `TNAP` **`PPi` pH 7.4** + whole-blood `pNPP`. Abort immediately if `15-PGDH IC50 >1 µM` **or** `TNAP PPi IC50 <10 µM` (`<30×` selectivity).
2. **FTO Legal Review:** Counsel audit of Claim 1 across `US-10370333-B2`, `US-9458147-B2`, `US-9884826-B2`, `EP-2817292-A1`, and `2020–2026` `5-OMe`/`5-Cl` filings before any med-chem optimization.
3. **Scaffold Exit Strategy:** If seeking an FTO-clean, TNAP-free `15-PGDH` inhibitor, replace the **`quinolin-3-yl` 2-methoxybenzenesulfonamide** core entirely (avoiding the `US-10370333-B2` TNAP pharmacophore) and explicitly design contacts against induced-fit hinges **`PHE185` and `TYR217`** (`PMID:36774348`) for **intermittent/local** regenerative dosing.