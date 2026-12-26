# Primary Scientific Audit — HT-2157 (SNAP-37889) vs. NLRP3

**Audit ID:** `nlrp3_BROAD_02128` · **Target:** Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`, 1,036 aa)  
**Verdict:** **`REJECTED_CLINICAL_SAFETY`** · **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*

## 1. Executive Summary

HT-2157 (`SNAP-37889`, PubChem `CID 1471834`) is a discontinued Phase 1/2 CNS investigational antagonist of galanin receptor 3 (`GALR3`, `hGALR3 Ki = 17 nM`) proposed computationally as an NLRP3 NACHT-pocket binder (`-9.391 kcal/mol`, MD `RMSD 1.343 Å`). **Four convergent lines of evidence disqualify it for NLRP3 anti-aging repurposing:**

1. **Direct experimental NLRP3 failure:** In PubChem `AID 2061109` (`P3-HTS-2025`, Oct 2025), HT-2157 (`SID 517860042`) was tested at **5 µM** in LPS/nigericin-stimulated mouse BMDMs and scored **`Inactive` (`14.76%` inhibition; active cutoff `>70%`)**.
2. **Receptor-independent cytotoxicity:** SNAP-37889 (`≥10 µM`) induces apoptosis across epithelial (`HMCB`), microglial (`BV-2`), immune (`PBMCs`, `HL-60`), and **galanin-receptor-null neuronal (`SH-SY5Y`)** cells (`PMID: 26725588`).
3. **Chemical/metabolic instability & toxic degradants:** Its electrophilic isatin-3-imine (Schiff base) links two GHS `Danger` fragments—`3-(trifluoromethyl)aniline` (`CID 7375`, occupational hepatotoxin, `H330/H373`) and `1-phenylisatin` (`CID 12884`, `H301/H311/H331`)—while undergoing `E/Z` isomerism.
4. **Severe developability, clinical, and on-target deficits:** Aqueous solubility is `<1.0 µg/mL` (`<2.73 µM`, pH 7.4); `NCT01413932` (completed 2012) remains unpublished (`hasResults: false`) with HT-2157 listed among **clinically discontinued CNS drugs** (`PMID: 40969870`); and systemic `GALR3` loss **aggravates colitis (`PMID: 33436730`) and autoimmune arthritis (`PMID: 26941032`)**.

---

## 2. Compound Identity, Stereochemistry & Commercial Access

| Field | Verified Record |
| :--- | :--- |
| **Primary Names** | HT-2157; SNAP-37889; 1-phenyl-3-[[3-(trifluoromethyl)phenyl]imino]indolin-2-one |
| **CAS Numbers** | `303149-14-6` (unspecified); `1000273-85-7` (`E`); `1000273-87-9` (`Z`) |
| **PubChem / UNII / EPA** | `CID 1471834` (131 SIDs); UNII `J4DRJ9BFS1`, `WW4KZW83BX`, `EH5R4IAX6Q`; `DTXSID701032019` |
| **ChEMBL Fragmentation** | `CHEMBL210288` (`-NCELDCMTSA-N`, 14 bioactivities); `CHEMBL4522743` (`-PLRJNAJWSA-N`, task SMILES, 3 viral screens); `CHEMBL4297765` (no structure, Phase 1 `NCT01413932` MDD record) |
| **Formula / MW** | `C21H13F3N2O` / `366.34 Da` (`27` heavy atoms; `3` aromatic rings) |
| **Physicochemicals** | `XLogP 5.2` (PubChem), `ALogP 5.50` (ChEMBL), `TPSA 32.67 Å²`, `HBD 0`, `HBA 2` (ChEMBL; `5` incl. F in PubChem), `RotB 2`, `QED 0.59`, `1 Ro5` violation, `NP-likeness -1.34` |
| **Aqueous Solubility** | **`<1.0 µg/mL` (`<2.73 µM`) at pH 7.4** (`AID 269268`; `PMID: 16730981`) |
| **Regulatory / OTC Status** | **NOT approved** (openFDA Drugs@FDA/labels/FAERS: `404`; RxNorm: empty). Not OTC, not a generic |
| **Research Vendors** | Alomone Labs (`PMID: 42792112`), MedChemExpress (`PMID: 42635078`), TargetMol library (`AID 2061109`) |
| **Patent Footprint** | `144` patent records linked to `CID 1471834` in PubChem (e.g., `EP-1363638-A2`, `EP-1928484-B1`, `EP-1957067-B1`, `EP-3268383-B1`, `US-20030078271-A1`, `US-10501514-B2`) |

*Isomerism note:* Task SMILES `O=C1/C(=N\c2cccc(C(F)(F)F)c2)c2ccccc2N1c1ccccc1` maps to `CHEMBL4522743`, whereas primary `GALR3` pharmacology resides under its opposite `C=N` stereoisomer `CHEMBL210288`. Isatin-3-imines interconvert between `E/Z` isomers (`PMID: 41788367`), creating a CMC and bioassay reproducibility liability.

---

## 3. Target Novelty, Literature Audit & Structural Critique

### 3.1 PubMed / EuropePMC / PubChem Novelty vs. NLRP3
- **Direct NLRP3 inhibition:** **Zero published peer-reviewed studies** identify HT-2157/SNAP-37889 as a direct NLRP3 binder or ATPase/ASC inhibitor.
- **Direct experimental counter-evidence (`PubChem AID 2061109`, `P3-HTS-2025`, 2025-10-01):** Screen of 1,140 TargetMol compounds at **5 µM** in C57BL/6 mouse BMDMs primed with LPS (100 ng/mL, 4 h) + nigericin (20 µM) + PI (1 µg/mL), IncuCyte SX5 real-time pyroptosis imaging (1 h; active cutoff `>70%`). HT-2157 (`SID 517860042`, row 561) returned **`Inactive` (`14.76%` inhibition)**. *Caveats:* murine vs. human NLRP3; pyroptosis readout rather than recombinant SPR/ATPase; poor aqueous solubility (`<2.73 µM`) may cap free exposure in media; and baseline cytotoxicity could counteract apparent protection (note assay floors negative values at `0%`).
- **Indirect pathway modulation (context-dependent and divergent):**
  - *Retinal protection (anti-inflammatory):* In *Rho* P23H/+ mice (where NLRP3/NF-κB are upregulated), SNAP-37889 and *Galr3* KO suppressed pro-inflammatory signaling and enhanced antioxidant defenses (`PMID: 41654626`, *Sci. Rep.* 2026; `PMID: 36693600`, *Pharmacol. Res.* 2023). In *rd10* mice (`10 mg/kg` i.p., 6 doses, `50%` DMSO/PBS), SNAP-37889 reduced retinal *Il-18*, *Tnf*, and GFAP while raising *Il-10*/arginase (`PMID: 42792112`, *Antioxidants* 2026).
  - *Acute pancreatitis:* SNAP-37889 reduced caerulein-induced acute pancreatitis indices by `40–80%` (`PMID: 21303427`).
  - *Systemic/barrier inflammation (PRO-inflammatory on-target risk):* **`Galr3`-KO mice exhibit worsened 2% DSS colitis** with higher local/systemic cytokines and neutrophil infiltration (`PMID: 33436730`, *Sci. Rep.* 2021; corroborated in `PMID: 42635078`). **`Galr3`-KO mice develop aggravated K/BxN autoimmune arthritis** with vascular hyperpermeability/edema (`PMID: 26941032`). SNAP-37889 also dose-dependently **abolished galanin's cutaneous anti-edema effect** (`PMID: 18679831`). Moreover, `Galr3`-KO mice show a paradoxical **anxiety-like phenotype** (`PMID: 24782539`), diverging from acute SNAP-37889 rodent efficacy (`PMID: 16287967`).

### 3.2 Docking/MD Plausibility vs. Canonical NLRP3 Pharmacology
The docked residues (`ALA227_A, ALA228_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET661_A, PHE410_A, PHE575_A`) map to the canonical **MCC950/`RM5` allosteric pocket** spanning the NACHT Walker A motif (`226–234`) and subdomain interface (`PDB: 7ALV`, 2.8 Å, `PMID: 34687713`, co-crystallized with sulfonylurea `RM5` + `ADP`).

- **Predicted affinity (298 K):** Consensus `-9.391 kcal/mol` → `Kd ≈ 131 nM` (`conf1: -9.649 → 85 nM`; `conf2: -9.133 → 202 nM`). `LE = 0.348 kcal/mol/HA`; `LLE_dock ≈ 1.38` (vs. `ALogP 5.50`, severely lipophilicity-driven).
- **Why docking/MD likely generated a false positive:** Benchmark **MCC950 (`CHEMBL3183703`, `CID 9910393`)** has `XLogP 3.4`, `TPSA 117 Å²`, and an acidic sulfonylurea that forms a dense polar clamp onto `Arg578`/Walker A, delivering `IC50 = 5.0–8.1 nM` (human MDM/THP-1, `CHEMBL4184214`/`PMID: 29338910`, `CHEMBL4602705`, `CHEMBL4765468`), `29 nM` (human PBMCs, `CHEMBL5214989`), `1,300 nM` (human whole blood, `CHEMBL5356996`), and `SPR Kd = 38 nM` (full-length human NLRP3, `CHEMBL5365532`; `PMID: 25686105`). In contrast, HT-2157 is neutral, lacks HBDs (`HBD = 0`, `TPSA 32.7 Å²`), makes only **`2` polar contacts** (`max_tanimoto = 0.1932`), and over-scores via hydrophobic packing—classic rigid-pocket enrichment bias that fails at `5 µM` in `AID 2061109`.

---

## 4. ChEMBL / PubChem Pharmacology & Close-Analog SAR

| Compound / Target | Assay / Organism | Potency / Result | Source |
| :--- | :--- | :--- | :--- |
| **HT-2157** / `hGALR3` (`CHEMBL2731`) | `[125I]galanin` binding / functional | `Ki = 17 nM`; `Kb = 29 nM` | `PMID: 16789730`; `AID 267249/269267` |
| **HT-2157** / `h5-HT4` (`CHEMBL1875`) | Binding / functional (±10 µM) | **`Ki = 72 nM` (4.24× selectivity)**; func. inactive | `PMID: 16789730`; `AID 267258–267260` |
| **HT-2157** / `hGALR2` (`NP_003848`) | PubChem summary record | Flagged *Active* (no value; note literature claims selectivity) | `AID 1345962` (`PMID: 16287967`) |
| **HT-2157** / **mNLRP3 inflammasome** | BMDMs, LPS+nigericin, 5 µM | **`Inactive` (`14.76%` inh.)** | **`AID 2061109` (`P3-HTS-2025`)** |
| **HT-2157** / SARS-CoV-2 3CL-Pro / Vero-6 | 20 µM FRET / 10 µM CPE | `15.06%` / `0.06%` inh. | `CHEMBL4522743` (`AID 1640020/1645758`) |
| **SNAP-398299** (`CHEMBL209497`, `CID 11698643`) | `hGALR3` / `α1A` / `D5` / pH 7.4 sol. | `Ki = 5 nM` / **`78 nM`** / `939 nM`; sol. `48 µg/mL` (`ALogP 5.98`, `QED 0.44`) | `PMID: 16730981` (`CHEMBL1146013`) |
| **MCC950** (`CHEMBL3183703`, reference) | hMDM / hPBMC / hWB / SPR NLRP3 | `IC50 = 5–8.1` / `29` / `1,300 nM`; `Kd = 38 nM` | `CHEMBL5356996`/`5365532` |

*SAR takeaway:* Adding a basic pyrrolidinylethoxy solubilizer (`SNAP-398299`, compound 9e) lifts pH 7.4 solubility 48-fold (`48 µg/mL`) and `GALR3` potency (`5 nM`) while introducing **`α1A`-adrenergic liability (`Ki = 78 nM`)** and raising `ALogP` to `5.98` (`QED 0.44`). It retains the labile isatin-3-imine core and still lacks NLRP3 activity data.

---

## 5. Human & Preclinical PK, Bioavailability & Free-Concentration Math

### 5.1 Human Clinical Status (`NCT01413932`)
- **Trial:** `HT-2157-107` (Dart NeuroScience, LLC; Phase 1/2, `n = 26`, Jul 2011–Dec 2012, last updated Nov 2015). Fed **QD oral** dosing: Part 1 (7 days, healthy adults) and Part 2 (21-day MAD in MDD, plasma + **CSF** PK & exploratory PD). Notably tracks HT-2157 ***"and its metabolite."***
- **Disclosed human PK:** **NONE** (`hasResults: false`; zero peer-reviewed human `%F`, `Cmax`, `AUC`, `t1/2`, `CL/F`, `fu`, `CYP/UGT/SULT`, or `CSF` publications). Standard oral delivery fails in preclinical labs, requiring **`30% w/v` Kolliphor HS 15 microemulsions** (`PMID: 26150955`) or **`50%` DMSO/PBS i.p.** (`PMID: 42792112`).

### 5.2 Verified Rat PK (`PMID: 16789730`; `AID 267250–267257`) & `Cmax,u` Analysis

| Route / Dose / Time | Total Plasma (`µg/mL` / `nM`) | Total Brain (`µg/g` / `nM`) | B/P Ratio | Est. Unbound `Cmax,u` (`fu = 0.01–0.05`)* | Margin vs. Dock `Kd` (`131 nM`) | Margin vs. `AID 2061109` (`5 µM`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Rat `10 mg/kg` `"pp"`†, 2 h | `0.09` / `246 nM` | Not determined | — | **`2.5–12.3 nM`** | **`0.02–0.09×`** *(fail)* | **`0.0005–0.0025×`** |
| Rat `10 mg/kg` s.c., 2 h | `0.99` / `2,702 nM` | `0.35` / `955 nM` | `0.35` | `27.0–135 nM` | `0.21–1.03×` | `0.005–0.027×` |
| Rat `30 mg/kg` i.p., 2 h | `0.78` / `2,129 nM` | `1.06` / `2,893 nM` | `1.36` | `21.3–106 nM` | `0.16–0.81×` | `0.004–0.021×` |
| Rat `30 mg/kg` i.p., 4 h | `1.68` / `4,586 nM` | `1.21` / `3,303 nM` | `0.72` | `45.9–229 nM` | `0.35–1.75×` | `0.009–0.046×` |

*\*Rat/human `fu` is unpublished; `0.01–0.05` brackets neutral lipophilic (`XLogP 5.2`) small molecules. †ChEMBL/PubChem deposit records `"pp"`, likely a transcription typo for `p.o.` Single-timepoint `10 mg/kg` `"pp"`/s.c. ratio at 2 h = **`9.1%`** (indicative of poor dissolution-limited oral absorption and/or first-pass clearance, **not** formal `%F`).*

**Critical therapeutic-index collision:** Even at high-dose **parenteral `30 mg/kg` i.p.** (`4 h`), total plasma reaches `4.59 µM` (already **`0.46×` of the `≥10 µM` cytotoxic threshold** in `PMID: 26725588`), while unbound exposure remains **22- to 109-fold below** the `5 µM` concentration that was **inactive** against NLRP3 in BMDMs. Reformulation (phytosome/lipid nanoemulsion) cannot rescue a molecule whose toxicity floor sits directly above its putative efficacy ceiling.

---

## 6. Clinical Safety, Structural Alerts & Toxicology Matrix

| Safety Domain | Status / Evidence | Risk Level |
| :--- | :--- | :--- |
| **Broad Cytotoxicity** | Apoptosis at `≥10 µM` in `HMCB`, `BV-2`, **human PBMCs**, `HL-60`, and **receptor-null `SH-SY5Y`** (`PMID: 26725588`) | **HIGH (Showstopper)** |
| **Reactive / Hydrolysis Alert** | Isatin-3-imine cleavage yields **`3-TFMA` (`CAS 98-16-8`)**: `H330` (rat `LC50 440 mg/m³/4h`), `H373`, occupational hepatotoxin, *Drosophila* dominant lethal mutations; + **`1-phenylisatin` (`CAS 723-89-7`)**: `H301/H311/H331`. *Human hydrolysis rate unquantified.* | **HIGH** |
| **Clinical Attrition** | Listed in 2025 `SAFETYscan47` **clinically discontinued CNS drugs** analysis (`PMID: 40969870`, `PMC12441832`); `NCT01413932` unpublished since 2012 | **HIGH** |
| **On-Target Immune/Barrier** | `Galr3`-KO aggravates DSS colitis (`PMID: 33436730`), K/BxN arthritis (`PMID: 26941032`), skin edema (`PMID: 18679831`), anxiety (`PMID: 24782539`) | **MODERATE–HIGH** |
| **Off-Target GPCRs** | `h5-HT4 Ki = 72 nM` (`4.24×` selectivity; functional silent); analog `SNAP-398299` hits `α1A` (`78 nM`) | **MODERATE** |
| **hERG / QT / CYP / DILI** | **No published human or GLP IC50/DDI data**; `XLogP 5.2` + `3-TFMA` hepatotoxicity flag raise DILI/CYP liability | **UNKNOWN / UNFAVORABLE** |
| **Black-Box / Repro / Onc.** | No FDA label (unapproved). Repro/carcinogenicity unstudied for parent; *Drosophila* germ-cell flag on `3-TFMA` fragment | **UNKNOWN / ALERT** |

---

## 7. Final Recommendation & Regimen Fit

**`REJECTED_CLINICAL_SAFETY`** — Do **not** advance HT-2157 (`SNAP-37889`) into wet-lab NLRP3 screening, *in vivo* aging studies, or medicinal chemistry hit-to-lead optimization on this isatin-3-imine scaffold. It fails both **efficacy** (already `Inactive`, `14.76%` at `5 µM`, in `AID 2061109`) and **safety/translation** (non-selective apoptosis `≥10 µM`, toxic aniline/isatin hydrolysis alerts, `<1 µg/mL` solubility, unpublished discontinued Phase 1/2 trial, pro-inflammatory systemic `GALR3`-loss phenotypes). Deprioritize entirely in favor of non-imine, clinically validated NLRP3 chemotypes (e.g., sulfonylurea benchmarks such as `MCC950` derivatives).