<!-- task_key=deep_red_team:15pgdh_CHEMBL114536:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CHEMBL114536` / 15-PGDH (`CHEMBL1293255`)

**Verdict:** `DOWNGRADE_RISK` (downgraded from Round 2 `PROMISING_NOVEL`)  
**Scope:** Patent/FTO, ChEMBL close-analog selectivity (`>= 0.70` Tanimoto & congeneric SAR), structural alerts/reactive metabolites/assay interference, and translational PK/unbound `Cmax,u` safety margins.

---

## 1. Executive Summary & Target Context

`CHEMBL114536` (`5-[4-(4-benzylpiperidin-1-yl)but-1-ynyl]-1H-benzotriazole`, PubChem **CID `10736249`**, `BDBM50091640`, InChIKey `JHFZNZCHZVYZRR-UHFFFAOYSA-N`, `C22H24N4`, MW `344.46`) is a **preclinical catalog compound with zero experimental 15-PGDH data** (`0` records on `CHEMBL1293255`) and a **validated primary pharmacology as a subtype-selective NR1A/2B NMDA receptor antagonist** (`IC50 = 220 nM`, `pChEMBL = 6.66`, `PMID:10978188`). Its round-2 promotion rested purely on docking consensus (`-11.491 kcal/mol`, QED `0.7349`, Tanimoto `0.1558` vs known 15-PGDH ligands) and MD (`STABLE_BINDER`, mean RMSD `2.922 Å`—borderline relative to tight `<2.0 Å` binders—interaction energy `-37.16 kcal/mol`).

Comparison with **UniProt `P15428`** (`HPGD`, 266 aa; PDB `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`) confirms that docked contacts (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`) include substrate-binding **`GLN148`** and cofactor **`NAD302`**, but **lack direct contact with the catalytic proton acceptor `TYR151` or `SER138`**. Meanwhile, the external 15-PGDH field has already reached **sub-nanomolar potency and Phase 2b readiness**:
- **SW033291** (CID `3337839`): `Ki = 0.1 nM` (`PMID:26068857`, `PMID:28398755`); 2nd-gen **(+)-SW209415** (10,000× higher solubility, `PMID:29472361`).
- **`CHEMBL5915247`** (CID `156810742`): `IC50 = 0.5 nM` (quinoxaline/indole amide class, `US11345702B1`; cf. `PMID:36322935`).
- **`CHEMBL6151495`** (CID `172542130`): `IC50 = 0.05 nM` (bicyclic pyrazolo[3,4-b]pyridine–thieno[2,3-b]pyridine, `PMID:40104792`).
- **MF-300** (Epirium Bio Inc.): **Phase 1 SAD/MAD completed** (`NCT07613684`, n=100, Oct 2025); **Phase 2b age-related sarcopenia** (`NCT07921420`, n=225, QD × 24 weeks, start Jan 2027; cf. `PMID:43176735`, `PMID:42706321`).

Consequently, a CNS-penetrant `220 nM` NR2B antagonist with `hERG/alpha-1/D2` class risk and an internal aryl-alkyne CYP-MBI alert cannot justify advancement as-is without first proving sub-10 nM biochemical 15-PGDH potency and redesigning out the NR2B/CAD/alkyne liabilities.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

Direct PubChem patent lookups for `CHEMBL114536` (CID `10736249`) and its C3 propargyl congener `CHEMBL115761` (CID `10640185`) returned **0 linked patents**. However, close congeners from the same **CoCensys / Parke-Davis / Warner-Lambert (Pfizer)** publication (`CHEMBL1133639`, `PMID:10978188`) map directly to a major **1996-priority patent family**:

| Patent / Family | Filing / Pub Year | Scope / Chemotype | Relation to `CHEMBL114536` | Est. Status (2026) |
| :--- | :--- | :--- | :--- | :--- |
| **`US6130234`** (`PCT/US96/20766`, `WO97/23214`), **`EP0869791B1`**, **`EP0869792`**, `CA2240038A1`, `AU719430B2`, `JP2000502352A` | Filed `1996-12-20`; pub 1998–2000 | 4-substituted piperidine analogs as subtype-selective NMDA antagonists (Bigge, Wright, Cai et al.) | Links to `CHEMBL117940` (70.0% sim, 20 patents), `CHEMBL324584` (69.5%, 21 patents), `CHEMBL310632` (63.2%, 20 patents) | **Expired** (~2016–2017 statutory 20-yr term) |
| **`US6448270B1`**, `US20030105133A1` | Filed `2000-06-13`; granted 2002 | Continuation/related 4-substituted piperidine NMDA family | Same inventors/series; may cover genus of arylalkynyl 4-benzylpiperidines | **Likely expired** (2020+; verify PTA/terminal disclaimers) |
| **`WO2011076946A2`**, `EP2338492A1`, `US2015119327A1` | Filed `2010-12-24`; pub 2011–2015 | AMPA/NMDA inhibitors for Alzheimer's / amyloid (Alberdi & Matute) | Cites `CHEMBL117260` (46b, C3 benzimidazolone); **non-15-PGDH indication** | **Potentially active** (~2030–2031); orthogonal indication |
| **`US8637558B2`**, **`US10787425B2`**, `US2011269954` | 2009–2020 | Thiazolidinedione 15-PGDH inhibitors (Cho, Wu, Choi) | Orthogonal TZD chemotype | Active (verify claims) |
| **`SW033291` family** (183 patents; `AU2013249434B2`, `US9789116B2`, `US9790233B2`, `US10301320B2`, `US10869871B2`) | ~2012–2020 | Thieno[2,3-b]pyridine sulfoxide 15-PGDH/SDR modulators | Orthogonal chemotype; **check broad method-of-use claims** | **Active** (~2033–2037) |
| **`US11345702B1`**, `WO2021151014A1`, `WO2022082009A1`, `US2022267325A1` | 2021–2022 | PGDH inhibitors (`CHEMBL5915247` indole/quinoxaline amides) | Orthogonal chemotype | **Active** (~2041–2042) |
| **`WO2024233550A1`**, `US20240409557A1`, `US20260125398A1`, `EP4709481A1` | 2024–2026 | 5,6/6,6-fused bicyclic 15-PGDH modulators (`CHEMBL6151495`) | Orthogonal chemotype | **Active** (~2044) |

**FTO Conclusion:** **Not a `PATENT_BLOCK`** on composition of matter. Primary 1996-filed CoCensys NR2B patents are expired, and active 15-PGDH composition patents cover unrelated chemotypes. In a scan of the first 1,991 unique compounds from `26,086` `CHEMBL1293255` records (largely PubChem qHTS), `4-benzylpiperidine` appeared once weakly (`CHEMBL1353629`, `39.8 µM`) with zero `5-alkynyl-1H-benzotriazole` hits. **Residual risk:** Full Markush/claim-text review by patent counsel is mandatory for **broad 15-PGDH aging/sarcopenia/regeneration method-of-use patents** (whose claim texts are inaccessible via open REST APIs), and **prior-art disclosure** (`PMID:10978188`) precludes composition-of-matter IP on `CHEMBL114536` itself—only **new-use patents** or **novel peripherally restricted analogs** are patentable.

---

## 3. ChEMBL Close-Analog Selectivity & Class Off-Target Audit

**Curation correction:** Pre-fetched assay `CHEMBL747072` states `"NR1A/2AB"`, which is a ChEMBL curation typo for **NR1A/2B**, verified directly against `CHEMBL117260` (compound `46b`, `IC50 = 5.3 nM` in `CHEMBL747072`, matching `PMID:10978188`'s abstract verbatim). `CHEMBL114536` shows **>450-fold subtype selectivity** for NR1A/2B (`220 nM`) over NR1A/2A and NR1A/2C (both `>100,000 nM`).

### 3.1 Congeneric Series (`CHEMBL1133639` / `CHEMBL1132273` / `CHEMBL1131994`)

| ChEMBL ID (CID) | Sim. vs Target | Structural Delta | NR1A/2B `IC50` (nM) | NR1A/2A `IC50` (nM) | α1-Adrenergic `IC50` (nM) | D2 `IC50` (nM) |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **`CHEMBL114536`** (`10736249`) | `100%` | C4 butynyl, 5-benzotriazole, **des-OH** | **220** | `>100,000` | NT (risk) | NT (risk) |
| `CHEMBL115761` (`10640185`) | `81.5%` | C3 propynyl, 5-benzotriazole, des-OH | **420** | `>100,000` | NT | NT |
| `CHEMBL117940` (`10784705`) | `70.0%` | C4 butynyl, benzimidazolone, des-OH | **89** | `39,000` | NT | NT |
| `CHEMBL115883` (`10738253`) | `70.0%` | C4 butynyl, 2-mercaptobenzimidazole | **180** | `75,000` | NT | NT |
| `CHEMBL324584` (`10688762`) | `69.5%` | C4 butynyl, indazole, des-OH | **250** | `95,000` | NT | NT |
| `CHEMBL114514` | `66.1%` | C4 butynyl, indole, des-OH | **630** | `>100,000` | NT | NT |
| `CHEMBL310632` (`10830499`) | `63.2%` | C4 butynyl, *o*-phenylenediamine, des-OH | **190** | `>100,000` | **1,000** | **1,100** |
| `CHEMBL117260` (`46b`, `9863010`) | <70% | C3 propynyl, benzimidazolone, **des-OH** | **5.3** | — | **500** | NT |
| `CHEMBL19636` / `CHEMBL19506` | <70% | C3 propynyl, benzimidazolone, *m/p*-F, des-OH | **6.1 / 8.2** | `— / 38,000` | **700 / 1,200** | **3,900 / 1,700** |
| `CHEMBL326742` / `CHEMBL19576` | <70% | **4-OH piperidine** (mitigation benchmark) | **19 / 24** | `>100,000` | **55,000 / 18,000** | **86,000 / 41,000** |

**Key SAR finding:** `CHEMBL114536` **lacks the 4-OH piperidine** that drives selectivity against α1-adrenergic (`[3H]prazosin`) and dopamine D2 (`[3H]raclopride`) receptors in `PMID:10978188` and `PMID:10395488`. Every profiled des-OH analog shows **0.5–5.8 µM α1** and **1.1–14 µM D2** binding (`CHEMBL419399`: `3.1/14 µM`; `CHEMBL325825`: `5.8/3.7 µM`), foreshadowing **orthostatic hypotension** and **extrapyramidal/prolactin** liabilities.

### 3.2 Clinical `4-Benzylpiperidine` / Ifenprodil-Class NR2B Benchmarks (ChEMBL)

| Drug (`ChEMBL ID`, Phase) | NR2B `Ki`/`IC50` (nM) | **hERG** `CHEMBL240` (nM) | α1 `IC50` (nM) | σ1 / σ2 `Ki` (nM) | CYP / Clinical Flag |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Traxoprodil** (`CHEMBL17350`, Ph2) | `4.6–11` / `7–74` | `10,000` | `5,700–19,520` | — | CYP2D6 `4,250 nM`; `NCT00073476` terminated; dissociation (`PMID:19011431`) |
| **Ifenprodil** (`CHEMBL305187`, Ph2) | `10–29` / `20–340` | **`100`** | **`100–110`** | **`1.02–4.9` / `98`** | Severe hERG, α1 hypotension & σ1 promiscuity |
| **Eliprodil** (`CHEMBL28564`, Ph2) | `13` / `1,400` | **`17.8`** (potency) | `800–3,300` | **`94` / `71`** | CYP3A4 `3,162–3,981 nM`; potent hERG/QT risk |
| **Besonprodil** (`CHEMBL219631`, Ph−1) | `30` / `4–8` | NT in ChEMBL | — | — | Discontinued class benchmark |
| **Radiprodil** (`CHEMBL182066`, Ph2) | `—` / `3.2–70` | NT in ChEMBL | — | — | Oral NR2B reference |

**Takeaway:** **hERG (`CHEMBL240`) inhibition down to `17.8–100 nM`** and **σ1/σ2 binding** are defining class liabilities of lipophilic basic `4-benzylpiperidine` NR2B ligands. Because `CHEMBL114536` has no hERG, CYP, AMES, or DILI data in ChEMBL/PubChem, these must be treated as **high-probability active flags**.

---

## 4. Structural Alerts, Reactive Metabolites & Assay-Interference Audit

- **Physicochemistry:** `MW = 344.46`, `ALogP = 3.65` (ChEMBL) / `XLogP3 = 4.4` (PubChem), `TPSA = 44.81 Å²`, `HBD = 1`, `HBA = 3`, `RotB = 4–5`, `AromRings = 3`, `Fsp3 = 8/22 = 0.364`, `Ro5 violations = 0`. Basic piperidine (`pKa ~8.2–9.0`) is **`86–97.5%` protonated at pH 7.4** (`~94%` at `pKa = 8.6`, est. `logD7.4 = 2.42` [ALogP] to `3.17` [XLogP3]); acidic benzotriazole NH (`pKa ~8.2–8.4`) exists in `1H`/`2H` tautomeric equilibrium.
- **PAINS:** **Clean** against classic Baell & Holloway substructures (`PMID:20131845`).
- **Internal Aryl Alkyne (`Ar–C≡C–CH2CH2–N`):** **HIGH ALERT** (cf. Brenk framework, `PMID:18064617`). Arylalkynes undergo **CYP-mediated oxidative activation** (oxirene/ketene intermediates) driving **mechanism-based inactivation (MBI / TDI)** of P450s, covalent protein adduct formation, and **idiosyncratic DILI** risk (`PMID:19720728`, `PMID:20078059`, `PMID:8353857`).
- **5-Substituted `1H`-Benzotriazole:** Potential **heme-iron coordination** (reversible CYP inhibition), N-oxidation, and environmental/hepatic metabolic stress alerts reported for benzotriazoles (`PMID:38723456`, `PMID:37269917`).
- **Cationic Amphiphilic Drug (CAD) / hERG / Phospholipidosis:** Protonated tertiary amine tethered to lipophilic aromatic termini (`XLogP3 = 4.4`, `3` aromatic rings, `TPSA = 44.8 Å²`) matches the classic **hERG channel pore blocker** and **lysosomal trapping / phospholipidosis** pharmacophore (plus risk of elevated `Vss` and prolonged tissue `t1/2`).
- **Assay Interference:** Conjugated benzotriazole–alkyne chromophore can cause **UV absorbance / fluorescence inner-filter artifacts** in NADH-coupled `340 nm` 15-PGDH kinetic assays; orthogonal **LC-MS/MS PGE2 → 15-keto-PGE2** readout and detergent/counter-screen aggregation checks (high lipophilicity) are mandatory.

---

## 5. PK, Unbound `Cmax,u` Free-Concentration Math & Chronic Safety

**Estimated CNS MPO (`PMID:22778837`, assuming `pKa_base = 8.6`):** **`5.00/6.0`** (ALogP `3.65`, `logD7.4 = 2.42`) or **`4.25/6.0`** (XLogP3 `4.4`, `logD7.4 = 3.17`). Both lie squarely in **optimal BBB-penetrant CNS space (`MPO ≥ 4.0`)**—*undesirable* for peripheral aging indications (sarcopenia, osteoarthritis, hematopoietic recovery), as brain exposure drives **NR1A/2B dissociation/psychotomimetic/cognitive adverse events** (e.g., `CP-101,606`, `PMID:19011431`, `NCT00163059`).

No measured PK (`fu`, `F%`, `t1/2`, `Kp,uu`) exists for `CHEMBL114536`. Below is a **free-concentration (`Cmax,u`) sensitivity matrix** anchored to measured NR1A/2B `IC50 = 220 nM` (`RO% = Cmax,u / (Cmax,u + 220)`) and the **Redfern 30× hERG/QTc criterion** (`PMID:12667944`):

| Hypothetical 15-PGDH `IC50` | Required `Cmax,u` (`EC80 = 4×IC50`) | NR1A/2B `RO%` at `EC80` | NR2B Margin (`220 / Cmax,u`) | Total `Cmax` if `fu = 0.05` | Min. hERG `IC50` (`≥30× Cmax,u`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `1 nM` | `4 nM` | `1.8%` | `55.0×` *(pass)* | `0.08 µM` | `≥ 0.12 µM` |
| `10 nM` | `40 nM` | `15.4%` | `5.5×` *(tight)* | `0.80 µM` | `≥ 1.20 µM` |
| `50 nM` | `200 nM` | `47.6%` | `1.1×` *(fail)* | `4.00 µM` | `≥ 6.00 µM` |
| `100 nM` | `400 nM` | `64.5%` | `0.55×` *(fail)* | `8.00 µM` | `≥ 12.0 µM` |
| `220 nM` | `880 nM` | `80.0%` | `0.25×` *(fail)* | `17.6 µM` | `≥ 26.4 µM` |

*At `EC50` (`Cmax,u = 1×IC50`), `100 nM` 15-PGDH still causes `31.2%` NR2B occupancy (`2.2×` margin) and needs `hERG ≥ 3.0 µM`.* **Mathematical verdict:** Unless `CHEMBL114536` exhibits **≤ 1.8 nM** biochemical 15-PGDH potency (delivering `≥30×` over NR2B at `EC80`) **and** achieves **hERG `IC50 ≥ 1–3 µM`**, it has **no viable systemic therapeutic window**.

**Target-level chronic vs. pulse dosing risk:** `15-PGDH` (`HPGD`) is a validated **in vivo colon tumor suppressor** (`PMID:16880406`: `Hpgd` KO yields **7.6× more colon tumors** in `Apc^Min` mice and abolishes C57BL/6J resistance to AOM-induced adenomas/carcinomas), and chronic PGE2 activates a **YAP1 carcinogenic positive-feedback loop** (`PMID:27864128`). Human homozygous `HPGD` loss-of-function causes **primary hypertrophic osteoarthropathy (`PHOAR1`, `PMID:18500342`)** (digital clubbing, periostosis, arthropathy). **Chronic systemic exposure is contraindicated for healthy-aging prophylaxis**; only **intermittent/pulsed dosing** or **local delivery** (e.g., intra-articular for OA, `PMID:41308124`) with GI polyp exclusion is translationally defensible. (Note: `PMID:33303683`, `PMID:37820010`, `PMID:40397680`, and `PMID:42228536` support regenerative benefit in muscle, NMJ, BBB/AD/TBI, and GLP-1 weight loss—making target biology strong, while raising the bar for scaffold safety vs MF-300.)

---

## 6. Master FTO & Liability Matrix

| Dimension | Finding / Quantitative Metric | Severity | Gate Action / Mitigation |
| :--- | :--- | :---: | :--- |
| **Target Validation** | `0` experimental `CHEMBL1293255` records; `TYR151`/`SER138` uncontacted in pose | **CRITICAL** | Orthogonal LC-MS/MS `IC50` (Go: `≤ 10 nM`) |
| **Primary Off-Target** | NR1A/2B `IC50 = 220 nM` (`PMID:10978188`); `CNS MPO = 4.25–5.00` | **CRITICAL** | Peripherally restrict (`TPSA > 90`, `pKa`/HBD) or swap scaffold |
| **Class hERG / QTc** | Eliprodil `17.8 nM`, Ifenprodil `100 nM`, Traxoprodil `10 µM` (`CHEMBL240`) | **HIGH** | Manual patch-clamp hERG (Go: `≥ 30× Cmax,u` & `>10 µM`) |
| **α1 / D2 / σ1–2** | Des-OH analogs: α1 `0.5–5.8 µM`, D2 `1.1–14 µM`; Ifenprodil σ1 `1–5 nM` | **HIGH** | Radioligand panel (α1, D2, σ1/σ2) + test 4-OH pip analog |
| **Reactive Met. / DILI** | Internal aryl alkyne (`CYP MBI/TDI` alert); benzotriazole CYP heme risk | **HIGH** | CYP3A4/2D6 `IC50` ± 30-min pre-incub., GSH trapping, hepatocyte tox |
| **AMES / Genotoxicity** | Unmeasured (`0` records) | **MEDIUM** | Mini-AMES (`±S9`) + micronucleus prior to in vivo PK |
| **Chronic 15-PGDH Tox** | `7.6×` `Apc^Min` tumors (`PMID:16880406`); PHOAR1 (`PMID:18500342`); YAP1 | **HIGH** | Pulsed/intermittent or local OA/muscle dosing; polyp exclusion |
| **Patent / FTO** | CoCensys 1996 NR2B family expired; orthogonal 15-PGDH patents active | **LOW–MOD** | Legal claim audit of broad aging method-of-use patents |
| **Assay Interference** | Clean PAINS (`PMID:20131845`); UV/alkyne inner-filter risk at `340 nm` | **LOW–MOD** | Non-optical LC-MS/MS PGE2 readout + detergent check |

**Bottom Line:** **Downgrade from `PROMISING_NOVEL` to `DOWNGRADE_RISK`.** Do **not** advance `CHEMBL114536` into in vivo aging studies without first clearing: (1) orthogonal LC-MS/MS human 15-PGDH `IC50 ≤ 10 nM`, (2) NR1A/2B counter-screen confirming `≥ 30×` selectivity, (3) patch-clamp hERG + α1/D2/σ1/σ2 panel, and (4) CYP-TDI/GSH-trapping/mini-AMES profiling. If enzymatic activity *is* confirmed, immediately initiate med-chem replacement of the internal alkyne and `4-benzylpiperidine` (e.g., polar/4-OH/peripherally restricted bioisosteres) to eliminate CNS, QTc, and DILI flags while generating patentable composition-of-matter IP.