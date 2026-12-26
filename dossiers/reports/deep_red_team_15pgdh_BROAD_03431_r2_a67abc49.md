<!-- task_key=deep_red_team:15pgdh_BROAD_03431:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — Picotamide (`15pgdh_BROAD_03431`) vs 15-PGDH (`CHEMBL1293255`)

**Verdict: `DOWNGRADE_RISK`** *(Downgraded from `PROMISING_NOVEL` — FTO appears open, but translational efficacy, CYP3A4 DDI, antiplatelet bleeding, and incomplete safety/docking evidence block confirmation.)*

## 1. Executive Summary & Target-Fit Assessment

**Picotamide** (`CHEMBL1257015`; monohydrate `CHEMBL1317747`; `G-137`, `NSC-304384`; CAS `32828-81-2` / `80530-63-8`; DrugBank `DB13327`; ATC `B01AC03`) is a 4-methoxy-*N,N′*-bis(pyridin-3-ylmethyl)isophthalamide (`C21H20N4O3`, MW `376.42`, `ALogP = 2.35`, measured `LogD7.4 = 1.23` [`CHEMBL3301363`], `TPSA = 93.21 Å²`, `HBA = 5`, `HBD = 2`, `RTB = 7`, `QED = 0.66`, Ro5 = 0) marketed nationally **only in Italy (AIFA)** as *Plactidil* 300 mg tablets — **not FDA-approved and not centrally EMA-authorized**.

Despite an attractive consensus docking score (`-9.861 kcal/mol`), low Tanimoto similarity to known 15-PGDH inhibitors (`0.2361`), clean BSEP/DILI data, and a landmark 2-year mortality signal in diabetic PAD (**DAVID**, `PMID:15474700`), Tier 6 auditing uncovers **five concrete downgrade drivers**:
1. **Zero experimental 15-PGDH activity** (`0/26,086` records in `CHEMBL1293255`; untested in PubChem `AID 894` / `CHEMBL1614038`), while **two 55–69%-similar `N-(pyridin-3-ylmethyl)-alkoxybenzamide` fragments (`CHEMBL602418`, `CHEMBL1308029`) gave only weak/inconclusive `25.1–31.6 µM` readouts** — `19.5–24.5×` above human `Cmax,u` (`1.288 µM`).
2. **Active `CYP3A4` liability (`AC50 = 3.16 µM`)** in two confirmatory/panel assays (`CHEMBL1613886`, `CHEMBL1741324`), giving **`[I]u/AC50 = 0.41`** (`2.45×` margin) and gut **`[I]gut = 3.19–6.38 mM`** (`1,008–2,016×` `AC50`) at 300–600 mg oral doses — severe DDI risk in older polypharmacy cohorts.
3. **Unvalidated docking pose missing catalytic-triad proton acceptor**: Docking contacts (`GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET213_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`) omit **UniProt `P15428` catalytic active-site `TYR151` and `LYS155`**, with **no MD simulation** (`md_verdict: null`) to control for flexibility (7 rotatable bonds).
4. **Incomplete hERG/genotoxicity/QT dossier**: `KCNH2` (`CHEMBL5291828`, `PMID:37468498`) stopped at **`AC50 > 30 µM`** in a **radioligand binding** (non-patch-clamp) assay — giving only **`>23.3×` over `Cmax,u = 1.288 µM`**, below the `30×` functional margin gate; no public GLP Ames or thorough QT study is indexed.
5. **On-target antiplatelet bleeding & pseudo-irreversible binding**: Primary `TXA2` blockade (`TBXA2R KD = 325 nM` with **non-displaceable binding**, `PMID:8032666`) creates chronic bleeding risk in non-PAD aging/sarcopenia indications and indicates `~4×` receptor saturation at clinical exposure (`Cmax,u / KD = 3.96×`).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

| Patent / Reference | Filing / Assignee | Chemical / Indication Scope | Status & FTO Impact |
| :--- | :--- | :--- | :--- |
| **`US3973026`** | Issued 1976-08-03; G. Orzalesi & R. Selleri (*Soc. Italo-Britannica L. Manetti – H. Roberts & C.*) | Composition & antiplatelet use of *N,N′*-bis(3-picolyl)-4-methoxy-isophthalamide (picotamide) | **Expired** (public domain; no CoM block) |
| **`EP0219468A2`** | Published 1987-04-22 | 4-Methoxy-isophthalic acid derivative / crystalline form for thromboembolic disorders | **Expired / Inactive** |
| **`WO2009000907A2`** | Published 2008-12-31; *Dybly AG* | Combination of picotamide + nafronyl (vascular / claudication) | **Ceased / Abandoned** (US stage lapsed) |
| **`WO2015065716A1`** | *Case Western Reserve Univ. / UT Southwestern* | Thienopyridines & bicyclic heterocycles as 15-PGDH (`HPGD`) inhibitors | **Distinct scaffold** (headline non-overlapping) |
| **`WO2021151014`** | *Myoforte Therapeutics Inc.* | 15-PGDH inhibitors & methods of making/using (aging/muscle context) | **Distinct scaffold**; check method-of-use Markush |
| **`EP4376841A1`** | *Epirium Bio, Inc.* | Pyrrolo[2,3-*b*]pyridine 15-PGDH inhibitors (cf. MF-300 clinical class, `PMID:43176735`) | **Distinct bicyclic core**; verify broad pyridine claims |
| **Picotamide + 15-PGDH / Aging** | Google Patents / WIPO / USPTO / EPO & EuropePMC | Direct repurposing of picotamide for 15-PGDH, sarcopenia, or fibrosis | **No direct filings found** (`PMID:22500225` is endothelial aging review only) |

**FTO Conclusion:** **Not a `PATENT_BLOCK`.** Underlying picotamide composition-of-matter and older combination filings are expired/abandoned, and active 15-PGDH patent estates center on fused bicyclic heterocycles rather than 1,3-isophthalamides. However, **method-of-use exclusivity** would be fragile (generic drug, broad aging/PG reviews), and formal patent counsel should audit **Markush claims covering pyridine-carboxamides** in active `Myoforte`/`Epirium` families plus broad repurposing/antiviral laundry-list filings before IP investment.

---

## 3. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto) & 15-PGDH SAR

Of **26,086** bioactivities on human `15-PGDH` (`CHEMBL1293255`, UniProt `P15428`), benchmark potent inhibitors occupy rigid bicyclic/polycyclic heteroaromatic scaffolds — e.g. `CHEMBL4061483` (thieno[2,3-*b*]pyridine sulfoxide, `Ki = 0.1 nM`, `pChEMBL = 10.00`), `CHEMBL4070789` (`Ki = 0.06 nM`), and `CHEMBL6170291` (cellular `IC50 = 0.05 nM`, recombinant `IC50 = 0.22 nM`).

Querying ChEMBL for **`>= 0.70` Tanimoto** yielded **8 compounds** (parent + monohydrate + 6 analogs):

| ChEMBL ID | Tanimoto | Structure Class | Total Acts | `15-PGDH` (`CHEMBL1293255`) | Notable Off-Target / Activity Flags |
| :--- | :---: | :--- | :---: | :---: | :--- |
| `CHEMBL1257015` | 1.00 | Picotamide (Phase 4) | 110 | **0 (untested)** | `CYP3A4` `3.16 µM` Active; `BLM` `2.8 nM` (Inconcl.); `P. falciparum` `3.16 µM` (`PMID:19734910`); 68 SPD assays `>30 µM` (`PMID:37468498`) |
| `CHEMBL1317747` | 1.00 | Picotamide monohydrate | 15 | **0 (untested)** | `CYP3A4` `3.16 µM` Active; `CYP1A2` `10 µM` (Inconcl.); `SMAD3`/TGF-β `562 nM` (inactive) |
| `CHEMBL1446220` | 0.822 | 3,4-DiOMe mono-amide | 5 | 0 | `ALDH1A1` `25.1 µM` Active; `USP2a` `25.1 µM` (Inconcl.); `L3MBTL1` Not Active |
| `CHEMBL1723277` | 0.771 | 5-Br-2-OMe mono-amide | 5 | 0 | `NRF2` `183.6 nM` (Inconcl.); `p53`/`BAZ2B` inactive |
| `CHEMBL1710858` | 0.771 | 3-Br-4-OMe mono-amide | 4 | 0 | `BAZ2B`/`HepG2`/`GLP1R` inactive; `PLK1` `26.7 µM` (Inconcl.) |
| `CHEMBL1354086` | 0.761 | Tri-OMe mono-amide | 5 | 0 | `RECQ1` `562.3 nM` (Inconcl.); `PLK1` `23.8 µM` (Inconcl.) |
| `CHEMBL2158388` | 0.733 | Bis-benzyl analog | 1 | 0 | Rat PRP ADP `IC50 = 580 nM` (`PMID:23010272`, vs picotamide `760 nM`) |
| `CHEMBL1346980` | 0.704 | Extended anthranilamide | 12 | 0 | `EHMT2`/G9a `70.8 µM` Active; *Drosophila* lipid `65 nM` / `ATXN2` `100 nM` (Inconcl.) |

**Sub-threshold (`0.55–0.69` Tanimoto, `n = 68`) SAR Signal:** Two *N*-(pyridin-3-ylmethyl)-alkoxybenzamide fragments were actually screened in `CHEMBL1614038` (PubChem `AID 894`, human `HPGD` qHTS, `n = 24,211`):
- `CHEMBL602418` (`COc1ccc(-c2cc(C(=O)NCc3cccnc3)no2)cc1OC`): `Potency = 31.6 µM` (`pChEMBL = 4.50`), **Inconclusive**.
- `CHEMBL1308029` (`CC(C)Oc1ccc(C(=O)NCc2cccnc2)cc1`): `Potency = 25.1 µM` (`pChEMBL = 4.60`), **Inconclusive**.

These data indicate that pyridin-3-ylmethyl-alkoxybenzamide motifs exhibit at best **weak, inconclusive `25–32 µM` signal** on `15-PGDH`, lacking the sub-nM–low-nM potency characteristic of validated `15-PGDH` inhibitors.

---

## 4. Clinical PK, Unbound Exposure Math (`Cmax,u`), & Primary-Target Margins

**Clinical Regimens:** Maintenance `300–600 mg/day` (AIFA *Plactidil* SmPC); attack/trial dosing `300 mg TID` (`900 mg/day`, **ADEP**, `PMID:8491012`) to **`600 mg BID` (`1,200 mg/day`, DAVID, `PMID:15474700`)**. `Tmax ≈ 1 h`; antiplatelet PD peak `~8 h` (waning over `72 h`); predominantly renal elimination after `3 h`; HPLC LOD `0.005 µg/mL` plasma / `0.1 µg/mL` urine (`PMID:1400771`).

**PK Data Gap:** No open-access modern population PK dossier (`AUC`, `t1/2`, `CL`, absolute `F`, mass balance) is indexed. Directly verified **human `Cmax,u` (`fCmax`) = `1.288 µM`** (`CHEMBL3540575`, Dawson et al. 2012, `PMID:21965623`). Secondary database summaries cite total `Cmax ≈ 5.4 µM` (300 mg oral; *unverified primary citation*) and in silico `fu ≈ 0.52–0.54` (DrugCentral), implying `Cmax,u` could reach **`~1.3–2.9 µM` at 300 mg** (or higher at `600 mg BID` if linear). Using conservative verified **`Cmax,u = 1.288 µM`**:

| Parameter / Target | Assay / Source | Potency / Value | Ratio vs `Cmax,u` (`1.288 µM`) | Interpretation |
| :--- | :--- | :---: | :---: | :--- |
| **Human `Cmax,u` (`fCmax`)** | `CHEMBL3540575` (`PMID:21965623`) | `1.288 µM` | `1.0×` | Anchor unbound exposure |
| **Oral `[I]gut` (`Dose/250 mL`)** | FDA DDI formula (MW `376.42`) | `3,188–6,376 µM` (300–600 mg) | `2,475–4,950×` | High intestinal/first-pass load |
| **`TBXA2R` (`P21731`)** | `[3H]`-picotamide (`PMID:8032666`) | `KD = 0.325 µM` (non-displ.) | **`0.25×`** (`Cmax,u/KD = 3.96×`) | Strong on-target engagement* |
| **`TBXA2R` (`CHEMBL2069`)** | Novartis SPD SPA (`PMID:37468498`) | `AC50 > 30 µM` | `>23.3×` | Discrepancy vs 1994 kinetic binding |
| **`TXA2` synthase (`CYP5A1`)** | `CHEMBL1835` (`P24557`) | **No ChEMBL `IC50/Ki`** | Unquantified | Heme-CYP primary target gap |
| **Platelet agg. (rat/rabbit)** | Born test (`PMID:23010272`, `34500186`) | `IC50 = 0.34–0.76 µM` | `0.26–0.59×` | Confirm human antiplatelet PD |
| **`CYP3A4` (`CHEMBL340`)** | `CHEMBL1613886` / `1741324` (Active) | **`3.162 µM`** (`pChEMBL 5.50`) | **`2.45×`** (`[I]u/AC50 = 0.41`) | **RED FLAG** (`[I]gut/AC50 = 1,008–2,016×`) |
| **`KCNH2` / hERG (`CHEMBL240`)** | `CHEMBL5291828` radioligand (`PMID:37468498`) | `AC50 > 30 µM` | **`>23.3×`** | **Below 30× gate**; no patch-clamp |
| **`hBSEP` / `rBsep`** | `CHEMBL3540573` / `3540574` (`PMID:21965623`) | `441 / 636.5 µM` | `342× / 494×` | Clean cholestatic DILI margin |
| **`HPGD` analogs (`0.55–0.69`)** | `CHEMBL1614038` (`AID 894`) | `25.1–31.6 µM` (Inconcl.) | `19.5–24.5×` | Insufficient potency for exposure |
| **Porcine vascular smooth muscle** | Organ bath (`PMID:33929093`) | `100–300 µM` | `78–233×` | Low systemic risk; local unknown |
| **Target `15-PGDH IC50` needed** | `Cmax,u / 5` to `Cmax,u / 10` | **`≤129–258 nM`** (ideal `≤50 nM`) | `≥5–10×` coverage | Required for pulse/low-dose selectivity |

*\*Note: `PMID:8032666` reported progressive **non-displaceable binding** (`KMapp = 330 nM`, `Vmaxapp = 130 fmol/10^8 platelets/h`), which explains persistent post-washout antagonism (`PMID:9058495`) vs `>30 µM` short SPA binding in `PMID:37468498`.*

---

## 5. Structural Alerts, Reactive Metabolites, & Assay-Interference Audit

- **ChEMBL Structural Alerts:** `0` hits across `CHEMBL1257015` and 4 close analogs (`PAINS`-free by visual structure audit: no catechols, quinones, rhodanines, Michael acceptors, hydrazines, or nitro groups).
- **Medicinal Chemistry / Metabolic Liabilities (Manual SMILES Audit):**
  - **Dual 3-pyridylmethyl arms (Type II CYP heme binders):** Classic iron-coordinating heteroaromatic nitrogens consistent with **`CYP3A4` `3.16 µM` activity** and on-target `CYP5A1` inhibition; also prone to **pyridyl *N*-oxidation** and **benzylic `–CH2–` oxidation** / amide cleavage to 3-picolylamine.
  - **4-Methoxy aryl ether (`–OCH3`):** Expected Phase I *O*-demethylation to *4-hydroxyisophthalamide* (meta-dicarboxamide; low ortho/para-quinone risk) followed by Phase II glucuronidation/sulfation.
  - **Pseudo-irreversible binding signal (`PMID:8032666`):** Requires **GSH-trapping** and **CYP3A4 time-dependent inhibition (TDI / *k*_inact/*K*_I)** assays to exclude reactive metabolite formation.
- **Assay-Interference Flags:** qHTS entries on `BLM` helicase (`2.8 nM`, `CHEMBL1614067`/`1614522`, spectral-profiled assays) and HEK293/Lassa (`51.7 nM`, `CHEMBL1794308`) are **Inconclusive** (typical artifact/noise), yet necessitate detergent (`0.01%` Triton X-100) + orthogonal **LC-MS/MS `PGE2 → 15-keto-PGE2`** and **DSF/SPR** confirmation to exclude quenching or colloidal aggregation in `15-PGDH` testing.

---

## 6. Integrated FTO, Safety & Clinical Liability Matrix

| Liability Domain | Status / Grade | Key Quantitative Evidence | Required Counter-Screen / Mitigation |
| :--- | :---: | :--- | :--- |
| **Patent / FTO** | **LOW–MOD** | `US3973026`/`EP0219468A2` expired; `WO2009000907A2` abandoned; active 15-PGDH estates distinct | Counsel Markush check on `WO2021151014` / `EP4376841A1`; repurposing IP strategy |
| **15-PGDH Potency / Pose** | **HIGH** | `0` experimental data; `TYR151`/`LYS155` omitted; analogs `25–32 µM` Inconcl.; no MD | Recombinant human `15-PGDH` `IC50` (LC-MS/MS + DSF/SPR) + 100 ns MD |
| **CYP3A4 / DDI** | **HIGH** | Active `3.16 µM` (`[I]u/AC50 = 0.41`; `[I]gut = 1,008–2,016× AC50`) | Human microsome CYP panel + TDI (`k_inact/K_I`) + clinical DDI assessment |
| **hERG / QT** | **MODERATE** | Radioligand `>30 µM` (`>23.3× fCmax`); **no patch-clamp / TQT** | Automated/manual hERG patch-clamp up to `100 µM` (`IC50 ≥ 39 µM` for `30×`) |
| **DILI / BSEP** | **LOW** | O'Brien `DILI = 0` (`PMID:22194678`); `hBSEP = 441 µM` (`342×`); caveat `PMID:29272540` | Monitor ALT/AST/bilirubin if high-dose; GSH trapping |
| **AMES / Genotox** | **DATA GAP** | No open GLP Ames/micronucleus data (non-FDA drug) | ICH M7 bacterial Ames ± S9 + in vitro micronucleus |
| **Antiplatelet / Bleeding** | **MODERATE–HIGH** | `B01AC03`; AIFA contraindications (bleeding/ulcer); DAVID GI better than ASA (`~11% vs 18%`) | Avoid anticoagulants; consider **pulse dosing** only if `15-PGDH IC50 ≪ KD` |
| **Chronic `PGE2` Class Risk** | **MODERATE** | 15-PGDH blockade elevates `PGE2` (colon neoplasia caution, cf. `PMID:42147329`) | Intermittent/pulse regimen; CRC screening in elderly trials |
| **Regulatory / Clinical** | **MODERATE** | Italy-only (`Plactidil`); `0` CT.gov trials; ADEP ITT `p = 0.056` (`PMID:8491012`); DAVID mortality RRR `0.55` (`PMID:15474700`) | 505(b)(2)/IND PK bridging (`AUC`, `t1/2`, `fu`, food effect) |

---

## 7. Translational Recommendation & Go/No-Go Gates

1. **No-Go for direct clinical repurposing as-is** (`DOWNGRADE_RISK`). Only advance if **Step 1** passes:
   - **Biochemical Gate:** Direct human `15-PGDH` (UniProt `P15428`) inhibition with **`IC50 ≤ 200 nM`** (orthogonal LC-MS/MS `PGE2` turnover + `0.01%` Triton X-100 + DSF/SPR thermal shift), ideally **`≤ 50 nM`** to permit low-dose pulse dosing below `TXA2R`/`CYP3A4` liabilities.
   - **MD Gate:** `≥100 ns` triplicate MD confirming stable engagement of catalytic `SER138–TYR151–LYS155` and `NAD+` pocket (RMSD `<2.5 Å`).
2. **Pre-IND / Safety Counter-Screens (if Step 1 passes):** Human `CYP3A4/2C9/2D6/2C19/1A2` reversible + TDI (`k_inact/K_I`), `CYP5A1` (`TXA2` synthase) & kinetic `TBXA2R` selectivity, GSH trapping, manual **hERG patch-clamp to `100 µM`**, **GLP Ames ± S9**, and **single/multiple-dose human-relevant PK (`AUC`, `t1/2`, `fu`, `Cmax,u`)**.
3. **Strategic Note:** Even if picotamide proves weak (`>1 µM`), its non-overlapping expired isophthalamide core is a useful **hit-finding control**; however, replacing the heme-binding 3-pyridylmethyl arms should be prioritized in any medicinal-chemistry lead-optimization campaign.

*Key Verified Sources: `PMID:15474700`, `PMID:8491012`, `PMID:17583179`, `PMID:8032666`, `PMID:9058495`, `PMID:21965623`, `PMID:22194678`, `PMID:29272540`, `PMID:37468498`, `PMID:33929093`, `PMID:23010272`, `PMID:34500186`, `PMID:19734910`, `PMID:1400771`, `PMID:22500225`, `PMID:42147329`, `PMID:43176735`; `CHEMBL1257015`, `CHEMBL1293255`, `CHEMBL3540575`, `CHEMBL1613886`, `CHEMBL1741324`, `CHEMBL5291828`, `CHEMBL5291889`, `CHEMBL3540573`, `CHEMBL1614038`; UniProt `P15428`, `P21731`, `P24557`.*