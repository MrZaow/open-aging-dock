# Tier 1 Primary Audit: Elinogrel (`BROAD_01589`) × NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY` (Discontinued Phase 2 antiplatelet; unfit for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging repurposing)  
**Target:** NLRP3 (`CHEMBL1741208`) | **Compound:** Elinogrel (`PRT060128`, `CHEMBL2103828`, `DB06350`, `KEGG D09607`, UNII `915Y8E749J`)  
**SMILES:** `CNc1cc2[nH]c(=O)n(-c3ccc(NC(=O)NS(=O)(=O)c4ccc(Cl)s4)cc3)c(=O)c2cc1F`

## 1. Executive Summary
Elinogrel is a **structurally striking, genuinely novel computational hit** against NLRP3 (`-9.404 kcal/mol` consensus; conf1 `-9.582`, conf2 `-9.226 kcal/mol`; MD `STABLE_BINDER`, RMSD `0.963 Å`, `E_int = -45 kcal/mol`; **0 prior NLRP3 papers**). Despite low global similarity (`max_tanimoto = 0.2353`), it shares the **acidic sulfonylurea warhead** (`pKa = 4.26`, 100% anionic at pH 7.4) of MCC950/CRID3, NP3-146, and glyburide, and **10/10 (100%) of its docking contact residues map inside the PDB `7ALV` (`RM5`) pocket (`≤ 5.0 Å`)**.

However, elinogrel is decisively **`REJECTED_CLINICAL_SAFETY`** for human repurposing:
1. **Program Terminated (Jan 2012):** Licensed by Novartis from Portola (Feb 2009), discontinued outright after Phase 2 (`NCT00751231`, `NCT00546260`, `NCT00984113`); never FDA/EMA approved.
2. **Potent P2Y12 Hemorrhage Liability:** Reversible P2Y12 antagonist/inverse agonist (`Ki = 23.0 nM`, `IC50 < 10.0 nM`). INNOVATE-PCI (`PMID:22647518`) showed **TIMI combined bleeding `HR = 1.98` (95% CI `1.10–3.57`)** and bleeding requiring medical attention **`11.5%` vs `6.3%`** clopidogrel.
3. **Hepatotoxicity Signal:** **ALT/AST `>3× ULN` in `18/408 (4.4%)` vs `2/208 (1.0%)`** clopidogrel (`PMID:22647518`; 4.4-fold excess), compounded by a **5-chlorothiophene** structural alert.
4. **Dyspnea:** **`50/408 (12.3%)` vs `8/208 (3.8%)`** clopidogrel (`PMID:22647518`; >3.2-fold excess).
5. **Poor CNS / Unfavorable Physicochemistry:** `99.58%` human PPB (`fu = 0.0042`), `logD7.4 = -1.80`, `TPSA = 142.16–173 Å²`, `MW = 523.96 Da`, `QED = 0.3165`.

## 2. Novelty & Structural Biology / SAR

### 2.1 PubMed / Bioactivity Novelty
- **Direct NLRP3:** **0 hits** in PubMed/EuropePMC (`TITLE_ABS` queries linking `elinogrel`/`PRT060128` to `NLRP3`, `inflammasome`, `IL-1beta`, `caspase-1`, `pyroptosis`, or `MCC950`). **0 records** among 1,334 `CHEMBL1741208` `IC50` entries or 103 PubChem BioAssays (CID `16066663`).
- **Indirect P2Y12 axis:** `PMID:42984851` (2026) tested elinogrel in EAE neuroinflammation strictly as a **platelet P2Y12 blocker** (no effect beyond platelet depletion); `PMID:41221498` (2025) linked other P2Y12 blockers to reduced pyroptosis/inflammasome markers in LPS acute lung injury. Neither establishes direct NLRP3 inhibition.

### 2.2 PDB `7ALV` Sulfonylurea Pocket Overlap
Distance mapping of elinogrel's docked contacts against the co-crystallized MCC950 analog **NP3-146** (`RM5`, PDB **`7ALV`**, `2.835 Å`, `PMID:34687713`; cf. CRID3 cryo-EM PDB **`7PZC`**, `3.9 Å`, `PMID:35114687`) confirms **10/10 overlap ≤ `5.0 Å`**:

| Residue | Dist. to `RM5` (`7ALV`) | Pocket Function | Residue | Dist. to `RM5` (`7ALV`) | Pocket Function |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ARG578_A` | `2.9 Å` | HD2 anionic anchor | `ILE411_A` | `3.5 Å` | NBD/WH hydrophobic clamp |
| `ALA228_A` | `3.0 Å` | Walker A polar contact | `LEU628_A` | `3.6 Å` | HD2 lipophilic wall |
| `THR439_A` | `3.1 Å` | Polar pocket wall | `MET661_A` | `3.6 Å` | Distal pocket packing |
| `ALA227_A` | `3.4 Å` | Walker A H-bond niche | `SER626_A` | `4.0 Å` | Polar flank |
| `PHE575_A` | `3.4 Å` | HD2 π/hydrophobic wall | `ASP662_A` | `4.8 Å` | Pocket exit rim |

### 2.3 Comparative SAR vs Known Sulfonylurea NLRP3 Inhibitors

| Compound (`ChEMBL` / `CID`) | MW | TPSA (Å²) | XLogP / ClogP | Core / Tail Motif | NLRP3 `IC50` | P2Y12 `Ki`/`IC50` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Elinogrel** (`CHEMBL2103828` / `16066663`) | `524.0` | `142.16` (RDKit) / `173` (PubChem) | `3.09` / `3.9` / `1.89` (XLOGP2) | 5-Cl-thiophen-2-yl + 6-F-7-NHMe-quinazoline-2,4-dione-Ph | Untested (dock `-9.404`) | **`Ki 23 nM`**; `IC50 <10–50 nM` |
| **MCC950** (`CHEMBL3183703` / `9910393`) | `404.5` | `117` | `3.4` | 4-(2-OH-iPr)-furan-2-yl + hexahydro-*s*-indacene | **`5.0–8.1 nM`** (`PMID:25686105`) | N/A |
| **NP3-146 (`RM5`)** (PDB `7ALV`) | `443.0` | — | — | 4-(2-OH-iPr)-furan-2-yl + 4-Cl-2,6-di-*i*Pr-phenyl | Co-crystal (`PMID:34687713`) | N/A |
| **Glyburide** (`CHEMBL472`) | — | — | — | Benzamide-aryl + cyclohexyl | **`10–12 µM`** (`PMID:19805629`) | N/A |

DFT calculations (`PMID:27007371`, `PMC4813244`) show an **L-shaped geometry** (`5-chlorothiophene` perpendicular to planar phenylurea, `N–H···O=S` `2.001 Å`, `μ = 11.01 D`), mimicking the sulfonylurea orientation of MCC950/NP3-146. However, its bulky polar **quinazoline-2,4-dione** (`MW > 500`, `TPSA +25–56 Å²`, `ΔE_CPCM = -96.9 kJ/mol`) penalizes hydrophobic packing relative to MCC950's hexahydro-*s*-indacene, making true NLRP3 affinity highly uncertain (`nM` to multi-`µM`).

## 3. ChEMBL Pharmacology & Off-Target Profile

| Target (`ChEMBL ID`) | Assay | Result | Source |
| :--- | :--- | :--- | :--- |
| P2Y12 (`CHEMBL2001`) | `[33P]2-MeS-ADP`, CHO | **`Ki = 23.0 nM`** (`pChEMBL 7.64`) | `CHEMBL2175134` / `PMID:22984835` |
| P2Y12 (`CHEMBL2001`) | `[3H]2-MeS-ADP`, platelets | **`IC50 < 10.0 nM`** | `CHEMBL3802953` / `PMID:27133596` |
| P2Y12 (`CHEMBL2001`) | `[3H]2-MeS-ADP`, 5-min preinc. | **`IC50 = 50.0 nM`** (`pChEMBL 7.30`) | `CHEMBL5126995` / `CHEMBL5126507` |
| P2Y12 (`CHEMBL2001`) | BRET2 Gαi/o-Gβγ | **Inverse agonist** (basal cAMP↑) | `PMID:36306820` |
| Human PRP (`CHEMBL4296519`) | ADP aggregation | **`IC50 = 2,810–10,000 nM`** | `CHEMBL2175135`, `5126994` |
| Human PD (`CHEMBL372`) | 100 mg PO ADP inhib. | **`60.0%` inhibition** | `CHEMBL5126997` / `CHEMBL5126507` |
| HDAC6 (`CHEMBL1865`) | Commercial / custom peptide | `32.69%` / `1.34%` inhib. | `CHEMBL4808149`, `4808150` |
| SARS-CoV-2 / 3CL-Pro | Caco-2, Vero-E6 / `20 µM` | `-2.41%`, `-0.03%` / `12.48%` inhib. | `CHEMBL4303101`, `4495565`, `4495564` |
| 13 GPCRs (PRESTO-Tango) | β-arrestin panel | Unvalidated flags (conc. `0.00`) | `CHEMBL5209801` |
| **NLRP3 (`CHEMBL1741208`)** | Direct assay | **None (0 records)** | ChEMBL / PubChem |

The **~122-fold shift** from P2Y12 `Ki` (`23 nM`) to PRP `IC50` (`2,810 nM`) quantitatively mirrors **99.58% human PPB** (`fu = 0.0042`).

## 4. Human PK, Oral Delivery & Free-Concentration Math

| Parameter | Value | Source / Verification |
| :--- | :--- | :--- |
| Form / Routes | Potassium salt (`CAS 936501-01-8`, CID `23718927`, `MW 562.0`) | IV `10–120 mg`; PO `50–150 mg BID` (`NCT00751231`, `00546260`) |
| `pKa` (sulfonylurea) | **`4.26`** (`100%` anion at pH 7.4); basic `11.37` | `PMID:27007371` (`PMC4813244`, Table 4) |
| `logD7.4` / `ClogS` | **`-1.80`** / **`-6.55` (`0.15 mg/L` free acid)** | `PMID:27007371` (Table 5; mandates K-salt) |
| Oral `%F` / calc. `%ABS` | **Exact `%F` undisclosed**; calc. **`59.9%`** | No FDA/EMA label; `PMID:27007371` (ticagrelor `61.2%`) |
| Human PPB (`fu`) | **`99.58%` (`fu = 0.0042`)**; dog `99.31%` (`fu = 0.0069`) | `CHEMBL3301365`, `3301367` (eq. dialysis) |
| Plasma `t1/2` | **`12.0 h`** (60 mg PO PD reversed by `24 h`) | `CHEMBL5126996` / `PMID:19817997` |
| Metabolism / Excretion | Mainly unchanged, `~15%` *N*-demethylation; urine/feces; CYP2C19-indep. | Review summary citing `PMID:20050853`; `PMID:19817997` |
| Human `Cmax` (total) | **Exact LC-MS/MS value undisclosed** | Open abstracts (`PMID:22619259`) omit numeric `Cmax` |
| Est. `Cmax,u` (100–150 mg) | **`~12–75 nM` unbound** (est. `C_tot ≈ 2.8–17.9 µM`) | PD/PPB back-calculation (below) |
| CNS / BBB Penetration | **Negligible** (expected `Kp,uu << 0.05`) | `TPSA 142–173 Å²`, anion, `logD7.4 -1.80`, `HBD 4`, `AID 1346986` |

**Explicit Free-Concentration Math (`Cmax,u` vs `IC50`/`Ki`):** No regulatory label or open PK table reports numeric human `Cmax` or `%F`. Two verified ChEMBL anchors bound clinical unbound exposure at `100 mg PO` (`60%` platelet inhibition, `CHEMBL5126997`):
- **P2Y12 occupancy anchor** ($E = C_u/(C_u+K_i) = 0.60$, `Ki = 23 nM`): $C_{u,\text{eff}} \approx 1.5 \times 23\text{ nM} = \mathbf{34.5\text{ nM}}$ (`15–75 nM` for `IC50 10–50 nM`).
- **Human PRP anchor** (`IC50 = 2,810–10,000 nM`, `fu = 0.0042`): $C_u = 0.0042 \times (2{,}810\text{–}10{,}000) \approx \mathbf{11.8\text{–}42.0\text{ nM}}$.

Convergent **`Cmax,u,est ≈ 12–75 nM`** ratios:
- vs **P2Y12** (`Ki = 23 nM`): **`0.5–3.3×`** → near-complete platelet blockade (bleeding).
- vs **Glyburide-like NLRP3** (`10–12 µM`): **`0.001–0.0075×`** (130–1,000× below threshold).
- vs **MCC950-like NLRP3** (`5–8 nM`): `~1.5–15×` *only if* potency matched MCC950, still locked to P2Y12 bleeding. Delivery tweaks (liposomal/phytosome/sublingual) **cannot decouple** systemic bleeding, ALT/AST elevation, or dyspnea.

## 5. Clinical Safety, Trials & Regulatory Status

| Domain | Verified Evidence | Citation |
| :--- | :--- | :--- |
| Trials | `NCT00751231` (Ph2 INNOVATE-PCI, Completed, n=652); `NCT00546260` (Ph2 ERASE-MI, Terminated, n=70); `NCT00984113` (Ph1 renal PK, Terminated, n=44, admin.) | ClinicalTrials.gov v2; `PMID:22647518`, `19958867` |
| Bleeding | TIMI combined **`HR = 1.98` (1.10–3.57)**; medical-attention bleeding **`47/408 (11.5%)` vs `13/208 (6.3%)`** clopidogrel | `PMID:22647518` |
| DILI / Liver | **ALT/AST `>3× ULN`: `18/408 (4.4%)` vs `2/208 (1.0%)`** (no liver failure in 120 d); 5-Cl-thiophene alert + sulfonylurea class concern (cf. `PMID:30026524`) | `PMID:22647518` |
| Dyspnea | **`50/408 (12.3%)` vs `8/208 (3.8%)`** (>3.2× excess); reversible P2Y12 class liability | `PMID:22647518`, `23070029`, `24192670`, `32183711` |
| Cardiac / hERG | No heart block/bradycardia/hypotension in INNOVATE-PCI; ERASE-MI bradycardia `2/34` vs `1/36` placebo; **no public hERG `IC50`** | `PMID:22647518`, `NCT00546260` |
| Ischemic / AE | Periprocedural MI `OR = 1.59` (0.79–3.48, NS); ERASE-MI serious AEs `2/34` vs `8/36` placebo | `PMID:22647518`, `NCT00546260` |
| Cytotoxicity | `AID 1296008` qHTS Inconclusive; `CHEMBL4689842` HEK293T/U2OS/fibroblast mixed Growth Rate `0.0/1.0` (no `CC50`) | PubChem / ChEMBL |
| Carc./Repro/DDI | Halted pre-NDA (no public carcinogenicity/reprotox or CYP `IC50`); CYP2C19-independent | `PMID:19817997`, ChEMBL |
| Status | **Discontinued outright Jan 2012 (Novartis)**; unapproved, no black-box label | `PMID:40289379` |

## 6. Lab Access & Translational Recommendation
- **CAS:** `936500-94-6` (free acid, CID `16066663`, InChIKey `LGSDFTPAICUONK-UHFFFAOYSA-N`); `936501-01-8` (K-salt, CID `23718927`, UNII `Z3N9GGR982`).
- **Supply:** **Research-only** (95 PubChem SIDs free acid, 24 K-salt; Tocris, MedChemExpress `HY-11021R`, TargetMol, Biorbyt, BOC Sciences, Molport). **Not FDA/EMA approved, not OTC, not a cheap generic.**
- **Disposition:** **`REJECTED_CLINICAL_SAFETY`** for repurposing (chronic bleeding, `4.4%` transaminitis, `12.3%` dyspnea, negligible BBB, discontinued). If used purely as a **scaffold-hopping inspiration**, remove the P2Y12-binding quinazoline-2,4-dione, replace the **5-chlorothiophene** alert, target `MW < 420` / `TPSA < 110 Å²`, and counter-screen against P2Y12 (`Ki > 10 µM`) and hepatocytes.