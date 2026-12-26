<!-- task_key=deep_red_team:nlrp3_CHEMBL1163524:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `nlrp3_CHEMBL1163524` (Round 2 — Tier 6)

**Verdict: `DOWNGRADE_RISK`** | **Target:** Human NLRP3 (`CHEMBL1741208`, `UniProt:Q96P20`, 1036 aa) | **Compound:** `CHEMBL1163524` (`3-[4-(4-fluorobenzoyl)piperidine-1-carbonyl]benzenesulfonamide`, `FZOJAYJACBTLNA-UHFFFAOYSA-N`, `C19H19FN2O4S`, MW `390.44 Da`) | **Phase:** Catalog (pre-discovery; 0 clinical trials)

---

## 1. Executive Summary & Round-1 Gap Analysis

Round 1 rated `CHEMBL1163524` `PROMISING_NOVEL` based on its NLRP3 NACHT docking/MD stability (`-9.251 kcal/mol`, mean RMSD `1.598 Å`, MD interaction `-28.84 kcal/mol`), favorable Ro5 descriptors (ALogP `2.21`, TPSA `97.54 Å²`, HBA `4`, HBD `1`, RotB `4`, `2` aromatic rings, `27` heavy atoms, QED `0.81`, `0` Ro5 violations, PAINS `0`), and `11β-HSD1` inactivity (`>30,000 nM`).

This Tier 6 deep red-team audit **downgrades `CHEMBL1163524` to `DOWNGRADE_RISK`** (not `PATENT_BLOCK`). Five material defects were missed or under-weighted in Round 1:

1. **Missed ChEMBL ADME record & public prior art:** Pre-fetch reported only `1` `nM` record; ChEMBL actually holds **`2` records** under **`CHEMBL1165992`** (`PMID:20510621`, `DOI:10.1016/j.bmc.2010.04.077`, Dossetter AG, AstraZeneca PLC, *Bioorg Med Chem* 2010), including **experimental human liver microsome (HLM) `CLint = 13.0 mL·min⁻¹·g⁻¹` (`µL/min/mg protein`, `CHEMBL1169305`)**. Public disclosure in 2010 eliminates *de novo* composition-of-matter (CoM) patent novelty.
2. **Primary arylsulfonamide (`-SO2NH2`) carbonic anhydrase off-target & RBC-sink PK liability:** Unhindered `-SO2NH2` is the canonical Zn²⁺-binding group (ZBG) for cytosolic `hCA I`/`hCA II` (abundant in erythrocytes). Both *meta*-sulfamoylbenzamides matching its exact regiochemistry (`Ki/IC50 = 36–450 nM`) and close *para*-isomer analogs (`0.55–0.59` Tanimoto, `Ki = 0.41–32.4 nM`) potently inhibit `hCA II`. Free-concentration math shows **73–100% `hCA II` occupancy** if NLRP3 `IC50 ≥ 100 nM`.
3. **Zero experimental NLRP3 activity & ionization mismatch:** Canonical NACHT inhibitors (`MCC950`, `CHEMBL3183703`, `IC50 = 5.0–8.1 nM`; `PDB:7ALV`, `PMID:34687713`; `PDB:7PZC`, `PMID:35114687`) engage `Ala227`/`Ala228`/`Arg578` with an **anionic sulfonylurea (`pKa ≈ 4–5`)**. A neutral primary benzenesulfonamide (`pKa ≈ 10–11`) lacks this electrostatic clamp at pH 7.4, creating high false-positive docking risk.
4. **Privileged `4-(4-fluorobenzoyl)piperidine` scaffold & unscreened safety panel:** This motif (`PMID:38731421`) maps to `5-HT2A`/`D2`/`hERG` ligands (e.g., ketanserin `CHEMBL51`, `hERG AC50 = 1,770 nM`, `D2 Ki = 240 nM`) and close `11β-HSD1`/`MAGL` actives. Although N1-acylation neutralizes the basic piperidine amine, non-basic `hERG`, `AMES`, `DILI`, and ketone-reduction liabilities remain wholly untested.
5. **NLRP3 class-specific clinical DILI precedent:** Sulfonylurea/sulfonamide NLRP3 chemotypes carry severe human-specific hepatotoxicity risk—notably **GDC-2394** (`PMID:37350225`, `PMCID:PMC10499406`, `DOI:10.1111/cts.13576`), terminated in Phase 1 after **2 Grade 4 DILI events** in healthy volunteers.

**Actionable path forward:** Do **not** advance `CHEMBL1163524` into *in vivo* or chronic aging workflows without (a) biochemical/cellular NLRP3 proof of potency alongside its **direct de-risking `-SO2CH3` analog `CHEMBL1163720`** (Tanimoto `0.796`, HLM `CLint = 11.4 mL·min⁻¹·g⁻¹`, no ZBG) and (b) `hCA I/II` + `hERG` + `R_BP` counter-screening.

---

## 2. FTO, Patent & Prior-Art Landscape

| Assessment Axis | Evidence / Identifier | Status / Legal Impact |
| :--- | :--- | :--- |
| **Exact Compound CoM Patents** | Google Patents, WIPO, ChEMBL docs, EuropePMC searched for `CHEMBL1163524`, `FZOJAYJACBTLNA-UHFFFAOYSA-N`, IUPAC names | **No exact patent hit found** (`PAT=None` on `CHEMBL1165992`). *Caveat:* PubChem returned HTTP 429; SureChEMBL REST returned HTTP 404. |
| **Exact Public Prior Art** | `CHEMBL1165992` (`PMID:20510621`, `DOI:10.1016/j.bmc.2010.04.077`), AstraZeneca PLC (2010) | **CoM novelty destroyed** (exact molecule publicly disclosed; blocks broad CoM claims, permits only new-use/formulation or analog CoM patents). |
| **Closest Parent Patent Family** | **`WO2004033427`** (`PCT/GB2003/004318`, AstraZeneca AB; filed 2003-10-07, pub. 2004-04-22): *1,4-Disubstituted Piperidine Derivatives as 11β-HSD1 Inhibitors* | **Expired (~Oct 2023)** standard 20-year term (jurisdictional PTE/SPC unverified); target is `11β-HSD1` (where `CHEMBL1163524` is inactive, `>30 µM`). |
| **NLRP3 Sulfonamide/Urea Patents** | Active 2019–2024 WO filings by Novartis, Roche/Inflazome (emlenoflast/selnoflast), NodThera, Zydus, Ventyx; review `PMID:35635948` | **Low direct overlap expected, Markush unverified.** Requires paid CAS SciFinder/PatBase substructure FTO before IND-enabling spend. |
| **Carbonic Anhydrase Prior Art** | `CHEMBL5335859` (`PMID:38628786`, 2024): *1-(4-sulfamoylbenzoyl)piperidine-4-carboxamides*; `CHEMBL4602738` (`PMID:32435417`, 2020) | **Crowded chemical neighborhood** (`302` `3-sulfamoylbenzoylpiperidine` substructures in ChEMBL); complicates broad genus claims. |
| **Clinical / Regulatory Status** | ClinicalTrials.gov count: `0`; `max_phase: null` | Zero human PK, toxicology, or repurposing label precedent (not an approved drug). |

**FTO Conclusion:** **No confirmed `PATENT_BLOCK`**, but **zero CoM exclusivity** for the parent structure and unresolved paid-database Markush exposure (especially around `NLRP3` method-of-use and `hCA` scaffolds). Analog redesign (e.g., `-SO2CH3` / bioisostere series) is strongly preferred to restore both CoM IP and selectivity.

---

## 3. ChEMBL Close-Analog Selectivity & Off-Target SAR

Direct ChEMBL similarity queries (`>=0.50` Tanimoto, `n=108` hits) plus substructure sweeps (`3-sulfamoylbenzoylpiperidine`, `n=302`; `4-fluorobenzoylpiperidine`, `n=445`) expose a stark multi-target landscape:

| ChEMBL ID | Tanimoto | Key Structural Delta vs `CHEMBL1163524` | Verified Target Activity / DMPK | Source / Risk Interpretation |
| :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL1163524`** | **1.000** | *m*-`SO2NH2`, *p*-F-benzoylpiperidine | **`11β-HSD1` `IC50 > 30,000 nM`**; **HLM `CLint = 13.0 mL·min⁻¹·g⁻¹`** | `CHEMBL1165992` (`PMID:20510621`). Only 2 experimental records. |
| `CHEMBL1163720` | **0.796** | *m*-`SO2CH3` (removes `-NH2` ZBG) | `11β-HSD1` `>30,000 nM`; HLM `CLint = 11.4 mL·min⁻¹·g⁻¹` | **Key de-risking analog:** retains low HLM CLint & HSD1 inactivity without CA-binding ZBG. |
| `CHEMBL1164371` | **0.766** | *p*-`SO2NH2` (regioisomer) | `11β-HSD1` `>30,000 nM`; HLM `CLint = 12.3 mL·min⁻¹·g⁻¹` | Matches regioisomer class of nanomolar `hCA` series below. |
| `CHEMBL1163155` | **0.723** | *m*-`F` (neutral lipophilic) | **`11β-HSD1` `IC50 = 21,900 nM`**; HLM `CLint = 31.9 mL·min⁻¹·g⁻¹` | Shows 2.5× higher turnover & re-emergence of `11β-HSD1` binding. |
| `CHEMBL1163536` / `CHEMBL1163768` | 0.686 / 0.680 | *m*-`CF3` / *m*-`Br` | `11β-HSD1` `IC50 = 4,000` / `2,790 nM`; HLM `13.7` / `19.3` | Polar `SO2NH2`/`SO2Me`/`NHSO2Me` (`CHEMBL1164555`, `>30 µM`) is essential to stay off `11β-HSD1`. |
| `CHEMBL1163764` | 0.660 | Unsubstituted benzoyl (`H`) | `11β-HSD1` `3,610 nM`; AZ pH 7.4 sol `199.5 µM`; **AmpC `223.9 nM` (Inconclusive, w/ detergent)** | PubChem qHTS flags (Nrf2 `29.1 µM`, TDP-43 `10 µM`, Marburg `1.1 µM`, all inconclusive). |
| `CHEMBL1163721` / `CHEMBL1165632` | 0.654 / 0.558 | *m*-`OMe` / *p*-`CN` | AZ pH 7.4 sol `58.9 µM` / `123 µM`; HSD1 `4,200` / `>30,000 nM` | Reference solubility anchors (other analogs `CHEMBL1163486`/`CHEMBL1163680` drop to `0.8–6 µM`). |
| **`CHEMBL4649709`** | **0.588** | *p*-`SO2NH2` + piperazine + *m*-F-benzoyl | **`hCA II Ki = 0.41 nM`**, `hCA I = 0.84 nM`, `hCA IX = 3.8 nM`, `hCA XII = 29.1 nM` | `CHEMBL4602738` (`PMID:32435417`). Severe CA-I/II potency flag. |
| **`CHEMBL4640698`** | **0.562** | *p*-`SO2NH2` + piperazine + *p*-F-benzoyl | **`hCA I Ki = 7.7 nM`**, `hCA II = 32.4 nM`, `hCA XII = 26.4 nM`, `hCA IX = 332.4 nM` | `CHEMBL4602738` (`PMID:32435417`). Direct *p*-F match. |
| **`CHEMBL5399026`** | **0.552** | *p*-`SO2NH2` piperidine-4-carboxamide | **`hCA II Ki = 5.6 nM`**, `hCA I = 8.9 nM`, `hCA IX = 8.8 nM`, `hCA XII = 7.1 nM` | `CHEMBL5335859` (`PMID:38628786`, 2024). Piperidine core tolerated in hCA active site. |
| `CHEMBL4858780` / `CHEMBL4475604` | 0.618 / 0.549 | Hydroxybenzoyl (`-OH`) + `4-benzoylpiperidine` | **`MAGL` (`CHEMBL4191`) `IC50 = 50.6 nM` / `2,200 nM`** | `PMID:34218085` / `PMID:30715876`. Driven by *m*-OH; lower direct risk for `-SO2NH2`, still check `MAGL`. |
| **`CHEMBL26` (sulpiride)** | Substruct. | Approved ***meta*-`SO2NH2` benzamide** (Phase 4) | **`hCA II Ki/IC50 = 40 nM`**, `hCA I = 1,200 nM` | Proves *meta*-regiochemistry still engages `hCA II` at low-nM levels. |
| `CHEMBL300020` / `CHEMBL51575` | Substruct. | `4-Cl-3-sulfamoylbenzamides` (*meta*-`SO2NH2`) | **`hCA II Ki = 36` / `330 nM`**, `hCA I = 30` / `130 nM` | `CHEMBL1134130` (`PMID:11425561`). Anchors realistic *meta*-isomer `hCA II` range (`36–450 nM`). |
| `CHEMBL51` (ketanserin) | Substruct. | Shares `4-(4-fluorobenzoyl)piperidine` (basic N1) | **`hERG` `AC50 = 1,770 nM`**, `D2 Ki = 240 nM`; `5-HT2A` siblings `5.3–17 nM` | Basic N1 drives peak GPCR/hERG potency; amide N1 attenuates but doesn't eliminate risk (`PMID:8637196`). |

*(Note: `0` hits found in the first 100 `NLRP3` `CHEMBL1741208` sulfonamide records (`2,478` total) matching this chemotype. Exact `3-sulfamoylbenzoylpiperidine` subset had `0` measured `hCA` or `hERG` entries in the first 100 molecules — a profiling blind spot, NOT proof of selectivity.)*

### Structural & Assay-Interference Audit
- **PAINS / classic reactive groups:** `0` visual alerts (no furan, quinone, rhodanine, Michael acceptor, nitro, aniline, hydrazone, or catechol; *note: RDKit unavailable in sandbox, relying on manual inspection + Round 1 PAINS `0`*). Absence of the MCC950 furan ring is favorable.
- **Metalloenzyme promiscuity:** Primary `-SO2NH2` chelates Zn²⁺ (`hCA` isoforms), risking nonspecific blood/renal binding and pH-dependent pharmacology.
- **Metabolic soft spots:** (a) Para-fluorobenzoyl **ketone reduction** to a chiral secondary alcohol by carbonyl reductases (AKR/CBR) — classic haloperidol-like biotransformation altering PK and `hERG`; (b) piperidine ring α-hydroxylation / amide hydrolysis (releasing `4-(4-fluorobenzoyl)piperidine`, a known basic-amine `5-HT2A`/`D2`/`hERG` precursor!).
- **Aggregation / interference:** Related `CHEMBL1163764` returned an inconclusive **detergent-supplemented** AmpC β-lactamase signal (`223.9 nM`). NLRP3 screens must include orthogonal biophysical confirmation (`SPR`/`MST`/`CETSA` + ATPase) and kinetic solubility.

---

## 4. Translational PK, Unbound `Cmax,u` & Safety Margin Analysis

### A. Human Hepatic Clearance Scaling (Experimental HLM `CLint`)
Using `CLint,in vitro = 13.0 µL/min/mg protein` (`CHEMBL1169305`; `MPPGL = 40 mg/g`, liver weight `21.4 g/kg`, `Q_h = 20.7 mL/min/kg`, uncorrected `fu,inc = 1.0`, `CLint,scaled = 11.13 mL/min/kg`; sensitivity at `45/25.7`: `15.03 mL/min/kg`):

| `fu,p` Assumed | `CLh` (mL/min/kg) | `E_H` | `F_h` (`fa·fg=1`) | Est. `t½` (`Vss=0.8 L/kg`) | `CLb` if RBC Sink `R_BP=5` (`fu,p=0.10`) | Est. `t½` (`R_BP=5 / 10`, `Vb=1 L/kg`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.05 | 0.54 | 0.03 | 0.97 | 17.1 h | — | — |
| **0.10** | **1.06** | **0.05** | **0.95** | **8.7 h** | **0.22 mL/min/kg** (`E_B=0.01`) | **52.5 h / 104.4 h** |
| 0.20 | 2.01 | 0.10 | 0.90 | 4.6 h | — | — |
| 0.50 | 4.39 | 0.21 | 0.79 | 2.1 h | — | — |

**PK caveat:** Intrinsic oxidative clearance is encouragingly low-to-moderate, but **erythrocyte CA-I/II sequestration** (classical sulfonamide sink, e.g., chlorthalidone `PMID:804371`; sulfonamide tox review `PMID:33936318`) can inflate `R_BP` to `5–10+`, prolonging terminal `t½` to multi-day accumulation while distorting plasma PK/PD and masking true unbound target exposure.

### B. Unbound `Cmax,u` vs Off-Target Occupancy & `hERG` Redfern Margin
No NLRP3 `IC50` or `Cmax` exists. Scenario modeling (`MW = 390.44 Da`, `fu,p = 0.15`, Hill = `1`, `Cmax,u` targeted to `IC90 = 9 × IC50`; benchmark `MCC950 IC50 = 5–8.1 nM`, `dapansutrile` `1,000 nM`, `selnoflast` `≤1,000 nM`):

| Hypothetical NLRP3 `IC50` | Required `Cmax,u` (`IC90`) | Est. `Cmax,tot` (ng/mL) | Predicted `hCA II` Occ. (`Ki = 36 / 330 nM`) | Min. `hERG IC50` for `≥30×` Margin |
| :---: | :---: | :---: | :---: | :---: |
| **10 nM** (best-in-class) | 90 nM | 234 ng/mL | **71.4% / 21.4%** | ≥ 2.7 µM |
| **100 nM** (strong hit) | 900 nM | 2,343 ng/mL | **96.2% / 73.2%** | **≥ 27.0 µM** |
| **1,000 nM** (moderate) | 9,000 nM | 23,426 ng/mL | **99.6% / 96.5%** | ≥ 270 µM (unachievable) |
| **10,000 nM** (weak) | 90,000 nM | 234,264 ng/mL | **100% / 99.6%** | ≥ 2.7 mM (impossible) |

*Takeaway:* Unless `CHEMBL1163524` achieves **low single-digit nM NLRP3 potency** (unlikely without an acidic anion clamping `Arg578`/`Ala228`), systemic `IC90` dosing **completely saturates cytosolic `hCA II`** (driving metabolic acidosis, paresthesia, electrolyte disturbances, and kidney-stone risk) and pushes required `hERG IC50` above `27–270 µM` (`30×` safety margin context, `PMID:33147278`).

### C. Required Pre-Nomination Liability & Counter-Screen Matrix
| Liability Domain | Current Evidence | Mandatory Gate Before Progression |
| :--- | :--- | :--- |
| **Primary Target (NLRP3)** | Docking/MD only (`-9.251 kcal/mol`); `0` assay records | THP-1/hPBMC IL-1β `IC50` (Nigericin/ATP), ASC speck, ATPase + SPR/CETSA (`MCC950` control). Check *in situ* ionization vs `PDB:7ALV`/`7PZC`. |
| **CA Off-Target / RBC Sink** | High predicted risk (`-SO2NH2`, analogs `0.41–450 nM`) | `hCA I/II/IX/XII` stopped-flow `Ki`, whole-blood-to-plasma ratio (`R_BP`). Require `hCA II Ki / NLRP3 IC50 ≥ 100×`. |
| **`hERG` / QT / CNS** | Untested; `4-FBP` privileged motif (`CHEMBL51` `1.77 µM`) | Patch-clamp `hERG IC50` (`≥30×` `Cmax,u`), Cav1.2/Nav1.5, plus `5-HT2A`/`D2`/`σ1` & `11β-HSD1`/`MAGL` panel. |
| **DILI / Hepatotoxicity** | Untested; **GDC-2394** Phase 1 Grade 4 DILI (`PMID:37350225`) | Human hepatocyte MetID (track **ketone reduction** & **amide cleavage** to free `4-FBP`!), GSH trapping, CYP TDI, BSEP `IC50`, 14-day HepG2/PHH cytotoxicity. |
| **Genotoxicity (`AMES`)** | Untested; no primary aniline/nitro alerts | Mini-AMES (±S9), micronucleus (assess reactive metabolites/amide hydrolysis products). |
| **Chronic vs Pulse Regimen** | Chronic aging use requires wide safety margin | **Not chronic-ready.** High RBC `t½` + CA inhibition + unverified DILI/NLRP3 window preclude continuous geroprotective dosing. |

## 5. Final Recommendation
Classify **`nlrp3_CHEMBL1163524` as `DOWNGRADE_RISK`**. Test experimentally only as a **matched molecular pair** against **`CHEMBL1163720` (`-SO2CH3`, Tanimoto `0.796`)** and **`CHEMBL1164555` (`-NHSO2CH3`, `0.655`)**: if NLRP3 activity survives ZBG removal, immediately pivot off `-SO2NH2` to resolve carbonic anhydrase/RBC-sink liabilities and restore CoM patentability.