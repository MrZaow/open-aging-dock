<!-- task_key=red_team_audit:nnmt_BROAD_01871 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: Fosfosal (`nnmt_BROAD_01871`) vs. Human NNMT (`CHEMBL2346486`)

**Verdict:** `DOWNGRADE_RISK`
**Candidate:** Fosfosal (`BROAD_01871`, `CHEMBL287275`, `CAS 6064-83-1`, UR-1521, Disdolen) — `O=C(O)c1ccccc1OP(=O)(O)O`
**Target:** Nicotinamide N-methyltransferase (NNMT; `CHEMBL2346486`, UniProt `P40261`, 264 aa)
**In Silico Profile:** Consensus score `-8.501 kcal/mol` | MD `STABLE_BINDER` (`RMSD 1.316 Å`, interaction `-17.38 kcal/mol`) | `max_tanimoto = 0.1667` | `QED = 0.6495`

---

## 1. Critical Challenge to `prior_verdict` (`UNCERTAIN_NEEDS_DATA`)

The prior disposition (`UNCERTAIN_NEEDS_DATA`) correctly flagged rapid oral hydrolysis (~0% intact oral `%F`, `PMID:2719746`), absence of PubMed/ChEMBL NNMT activity (`0` hits), commercial discontinuation, and two isolated Spanish hepatitis case reports (`PMID:8008964`, `PMID:8465053`). However, treating fosfosal as merely "uncertain" understates five decisive translational and biophysical disqualifiers uncovered in this Tier 4 audit:

1. **Structural/electrostatic disqualifier (docking & MD artifact risk):** All 10 pocket residues map to NNMT's compact, **di-aspartate (`ASP167_A`, `ASP197_A`) nicotinamide substrate pocket** (`PDB:5YJF`) with **zero `ARG`/`LYS` residues within `6.6 Å`**. Docking neutral `O=C(O)c1ccccc1OP(=O)(O)O` introduces artificial H-bond donors that cannot exist at physiological `pH 7.4`, where fosfosal is a polyanionic aryl phosphate (`-2` to `-3`).
2. **Untenable parenteral as well as oral PK:** Not only is oral `%F` of intact fosfosal `~0%`, **IV half-life is only `2.7 min` (rat) and `6.7 min` (dog)** (`PMID:2719746`). Delivery workarounds cannot sustain systemic intact exposure for a chronic aging target without creating a non-hydrolyzable NCE.
3. **Unexamined secondary pharmacology & hepatic transporter risk:** Novartis NIBR profiling (`CHEMBL5291721`, `PMID:37468498`) clears hERG (`AC50 > 30 µM`) and COX-1/2 (`> 30 µM`) but identifies **PDE3A inhibition (`AC50 = 9.80 µM`)**. Separate screening shows **OATP1B1 (`68.7%`) and OATP1B3 (`92.8%`) inhibition at `10 µM`** (`CHEMBL3039007`, `PMID:23571415`), plus validated **STAT5b SH2 inhibition (`Ki = 29.3 ± 1.8 µM`, `PMID:32227557`)**.
4. **Overlooked metabolite pharmacology & NAD⁺-axis confounder:** The actual circulating species, **salicylic acid (`CHEMBL424`)**, has `0` NNMT evidence yet inhibits **NAPRT** (NAD⁺ salvage enzyme!) with apparent **`Ki = 160 µM`** (`WO2017162840A1`; mis-annotated as `160 pM` in `CHEMBL4417637`). High-dose anti-inflammatory exposure (`2,400 mg t.i.d.`) exceeds this `Ki` unbound, potentially **blunting NAD⁺ salvage** while also engaging AMPK (`A0.5 = 1.0 ± 0.2 mM`, `PMID:22517326`).
5. **Understated hepatic/systemic class risk:** Beyond the two abstract-less Spanish case reports, salicylates carry **NIH LiverTox category `A[HD]`** (predictable high-dose transaminase elevations at `1.8–3.2 g/day` or `> 250 µg/mL`), plus nonlinear saturable clearance, tinnitus/salicylism, and pediatric Reye syndrome risk.

Collectively, these findings convert "missing data" into a clear **`DOWNGRADE_RISK`**: no translatable repurposing path exists for fosfosal as an NNMT inhibitor.

---

## 2. Structural, Protonation & SAR Audit (`PDB:5YJF` vs. Validated Binding Sites)

Coordinate inspection of human NNMT co-crystallized with `SAH` and `8WO` (6-methoxy-1-methyl-2H-pyridine-3-carboxamide, methylated `JBSNF-000088`; `PDB:5YJF`, `2.49 Å`) confirms every task residue lines the **nicotinamide (Nam) substrate site**, not the `SAH`/SAM pocket (`7.53–11.50 Å` from `SAH` for `ASP167`, `ASP197`, `ALA198`, `SER201`, `TYR203`, `SER213`, `ALA247`):

| Residue | Min Dist to `8WO` (Nam Site) | Min Dist to `SAH` | Electrostatic / Structural Role (`P40261` / `5YJF`) |
| :--- | :---: | :---: | :--- |
| `SER201_A` | `2.44 Å` | `11.45 Å` | Polar H-bond wall (Nam amide pocket) |
| `SER213_A` | `2.66 Å` | `9.36 Å` | UniProt-annotated Nam binding site |
| `LEU164_A` | `3.21 Å` | `3.44 Å` | Hydrophobic rim bridging Nam/SAH |
| `ALA198_A` | `3.29 Å` | `9.41 Å` | Apolar floor of Nam cavity |
| `TYR204_A` | `3.40 Å` | `4.02 Å` | Aromatic π-stacking wall |
| `ASP167_A` | `3.81 Å` | `7.53 Å` | **Acidic carboxylate (−1 at pH 7.4)** |
| `ALA247_A` | `4.06 Å` | `11.50 Å` | Hydrophobic Nam pocket rim |
| `TYR203_A` | `4.08 Å` | `10.96 Å` | Aromatic pocket wall |
| `ASP197_A` | `4.52 Å` | `7.83 Å` | **Acidic carboxylate (−1 at pH 7.4); UniProt Nam site** |
| `ALA168_A` | `4.87 Å` | `4.22 Å` | Backbone/rim residue |

- **Nearest charged residues to `8WO` (`PDB:5YJF`, Chain A):** `ASP167_A` (`3.81 Å`), `ASP197_A` (`4.52 Å`), then `LYS200_A` (`6.67 Å`), `GLU34_A` (`6.68 Å`), `LYS23_A` (`7.23 Å`), `GLU250_A` (`7.63 Å`). There is **no basic anion-trap** inside the Nam pocket.
- **Physicochemical & ionization mismatch:** `CHEMBL287275` (`MW 218.10`, `ALogP 0.86`, `TPSA 104.06 Å²`, `HBD 3`, `HBA 3`) vs. salicylic acid `CHEMBL424` (`MW 138.12`, `ALogP 1.09`, `TPSA 57.53 Å²`). As *o*-carboxyphenyl phosphate, literature potentiometry gives `pKa1 ≈ 1.84–1.85` and `pKa2 ≈ 3.5–3.57` (with the second phosphate ionization near `pH ~6.7`), leaving **dianionic/trianionic species predominant at pH 7.4** (`LogD7.4 ≪ 0`). Note that high-speed hydrolysis peaks near `pH 5.3` via intramolecular catalysis (Chanley/Bender mechanism).
- **Biological proof of charge preference:** Fosfosal's authentic protein target is the **cationic phospho-tyrosine SH2 domain of STAT5b** (selectivity driven by linker `Arg566`, `Ki = 29.3 ± 1.8 µM` vs. STAT5a `148 ± 9 µM`; `PMID:32227557`, `PMC7496286`, `PMID:21797253`) and organic-anion hepatic transporters (`OATP1B1/1B3`), the exact **electrostatic inverse** of NNMT's `ASP167`/`ASP197` pocket.
- **Scaffold novelty caveat:** `max_tanimoto = 0.1667` reflects dissimilarity to bona fide NNMT inhibitors (`CHEMBL2346486`: `593` total records, `406` IC50/Ki/Kd; top hits `CHEMBL4867273` `IC50 = 0.15 nM`, `CHEMBL4553052` `Ki = 0.19 nM`; bisubstrate `LL320` [`PDB:6PVS`] `Ki ≈ 1.6 nM`; Nam-competitive `JBSNF-000088` [`PDB:5YJF` analog] `hNNMT IC50 ≈ 1.8–2.4 µM`; human NNMT `Km(Nam) ≈ 200–430 µM`, `Km(SAM) ≈ 1.8–20 µM`). A ChEMBL `≥60%` similarity query yields only one neighbor (`CHEMBL5094588`, catechol bisphosphate, `65.4%`).

---

## 3. Pharmacokinetics & Free-Concentration Exposure Math

Fosfosal is rapidly cleaved both non-enzymatically and enzymatically by **alkaline phosphatases** (`CIAP`, `HLAP`, intestinal/milk ALP; `PMID:30246144`, `PMID:13847657`, `PMID:7049787`, `PMID:8573572`) directly to salicylic acid (`MW 138.12`) + inorganic phosphate.

| Species / Analyte | Route & Regimen | `Cmax` (total) | `Tmax` / `t1/2` | Oral `%F` / Binding (`fu`) | Source |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Rat — intact fosfosal | `100 mg/kg` IV | Transient | `t1/2 = 2.7 min` | IV only | `PMID:2719746` |
| Rat — intact fosfosal | `100 mg/kg` PO | **BLQ (~0)** | N/A | **`~0%` intact** | `PMID:2719746` |
| Dog — intact fosfosal | `80 mg/kg` IV | Transient | `t1/2 = 6.7 min` | IV only | `PMID:2719746` |
| Dog — intact fosfosal | `80 mg/kg` PO | **BLQ (~0)** | N/A | **`~0%` intact** | `PMID:2719746` |
| Rat / Dog — SA metabolite | `100` / `80 mg/kg` PO | High | `t1/2 = 13.8 h` / `7.1 h` | `~100%` absorbed (as SA) | `PMID:2719746` |
| Human — intact fosfosal | `1.2–2.4 g` PO | **BLQ (~0)** | N/A | **`~0%` intact** | `PMID:3264273`, `PMID:2777424` |
| Human — SA metabolite | `1,200 mg` PO single | NR in abstract | `Tmax = 1.55 ± 0.35 h` | High albumin binding | `PMID:2777424` |
| Human — SA metabolite | `2,400 mg` PO single | `111.8 ± 14.4 µg/mL` (`809 µM`)* | `Tmax ≈ 2.16 h`* | Saturable `fu ≈ 0.10–0.20` | *AEMPS sheet; `PMID:3264273` |
| Human — SA metabolite | `2,400 mg t.i.d.` PO ss | `276 µg/mL` (`2.00 mM`); `Cmin 184 µg/mL` (`1.33 mM`) | Prolonged `t1/2` (nonlinear) | Saturable `fu ≈ 0.10–0.30` | `PMID:3264273` |

*\*Single-dose `Cmax`/`Tmax` reported in secondary Spanish product-sheet summaries referencing `PMID:3264273`; steady-state `Cmin-ss = 184 µg/mL` and `Cmax-ss = 276 µg/mL` verified directly in `PMID:3264273` abstract.*

### Explicit Free-Concentration (`Cmax,u`) vs. Potency Calculations
- **Intact fosfosal (oral):** `Cmax,u ≈ 0 nM` (below HPLC detection). Against even a weak benchmark (`JBSNF-000088`, `IC50 = 1.8–2.4 µM`), **`Cmax,u / IC50 ≈ 0`**. Moreover, cytosolic NNMT requires **intracellular** free drug (`Cu,cell`); a polyanionic aryl phosphate (`-2` to `-3`, `TPSA = 104 Å²`) cannot passively diffuse across plasma or BBB membranes.
- **Salicylic acid metabolite (human `2,400 mg t.i.d.` steady state; `SA MW = 138.12 g/mol`):**
  - `Cmax,total = 276 µg/mL = 1,998 µM (2.00 mM)`; `Cmin,total = 184 µg/mL = 1,332 µM (1.33 mM)`.
  - Salicylate albumin binding is saturable inside `150–300 µg/mL` (`fu` rises from `~0.10` at lower levels to `0.20–0.30` near `276–300 µg/mL`), yielding:
    - **`Cmax,u` (SA) = `200 µM` (`fu=0.10`), `400 µM` (`fu=0.20`), `599 µM` (`fu=0.30`).**
    - **`Cmin,u` (SA) = `133 µM` (`fu=0.10`), `266 µM` (`fu=0.20`), `400 µM` (`fu=0.30`).**
  - **Target-engagement contrast:**
    - vs. **NNMT (`CHEMBL2346486`):** No measured `IC50`/`Ki` exists (`0` evidence).
    - vs. **NAPRT (`CHEMBL4523354`, `Ki = 160 µM`, `WO2017162840A1`):** `Cmax,u / Ki = 1.25×` to `3.75×` (meaning **~56–79% fractional NAPRT engagement** at `2,400 mg t.i.d.`!).
    - vs. **AMPK (`A0.5 = 1,000 µM`, `PMID:22517326`):** `Cmax,u / A0.5 = 0.20×` to `0.60×` (partial activation — major **in vivo metabolic confounder** unrelated to NNMT).
    - vs. **Hypothetical intact fosfosal `Cmax,u` for STAT5b (`29.3 µM`), PDE3A (`9.8 µM`), OATP1B1/3 (`10 µM`):** Zero orally; **only transient portal/local exposure** could ever touch these targets, and `t1/2 = 2.7–6.7 min` eliminates sustained systemic margins.

---

## 4. Secondary Pharmacology, Off-Targets & ChEMBL Data-Quality Audit

| Source / Target (`ChEMBL ID`) | Measured Activity (Intact Fosfosal unless noted) | Translational Implication |
| :--- | :--- | :--- |
| **NIBR 70-assay panel** (`CHEMBL5291721`, `PMID:37468498`) | **69/70 negative (`AC50 > 30 µM`)**, incl. **hERG (`CHEMBL240`)**, `5-HT2B`, `PTGS2`/`COX-2`, rat `Ptgs1`/`COX-1`, `ADRB1`, `DRD1–3`, `M1–3`, `OPRM1`, `GABRA1`, `NR3C1`, `PPARG`, `PXR` | Clean hERG/QT and GPCR/nuclear receptor profile for intact drug; confirms no direct COX inhibition (`PMID:3163974`) |
| **PDE3A** (`CHEMBL241`, `CHEMBL5291721`) | **`AC50 = 9.80 µM`** (`pChEMBL = 5.01`) | Cardiovascular liability (inotropy/vasodilation/arrhythmia) *if* intact drug were stabilized to µM exposure |
| **OATP1B1 / OATP1B3** (`CHEMBL1697668` / `1743121`, `PMID:23571415`) | **`68.7%` / `92.8%` inhibition at `10 µM`** (CHO cells) | Hepatic uptake DDI/hyperbilirubinemia liability; confirms organic-anion recognition |
| **STAT5b / STAT5a** (`PMID:32227557`, `PMC7496286`) | `Ki = 29.3 ± 1.8 µM` / `148 ± 9 µM` (FP assay) | Canonical phosphate-binding SH2 off-target (via `Arg566`); `Src SH2 IC50 = 2.0 mM` (`CHEMBL1135868`, `PMID:11965374`) |
| **PubChem qHTS** (`CHEMBL1201862`) | `USP2a` `3.98 µM`; `KDM4E` `14.1–28.2 µM`; `HPGD` `22.4 µM`; firefly luciferase `32.2 µM`; `ALDH1A1` `37.7 µM`; `HSD17B4` `39.8 µM` | Broad weak enzyme/reporter promiscuity (luciferase flag warrants assay-artifact caution) |
| **Salicylic acid → NAPRT** (`CHEMBL424` / `4523354`) | **`Ki = 160 µM` (`WO2017162840A1`)** *(ChEMBL `CHEMBL4417637` wrongly lists `160 pM`!)* | **10⁶× ChEMBL unit error caught**; real `160 µM` potency antagonizes NAD⁺ salvage at high salicylate doses |
| **Salicylic acid → CA2 / CA1 / HMGB1** (`CHEMBL424`) | `CA2 Ki = 7.1 µM`, `CA1 Ki = 9.9 µM`, `HMGB1 Kd = 1.0 µM`; `COX-1/2 IC50 > 40 µM` | Additional non-NNMT pharmacology of systemic metabolite |
| **Data-quality flag** (`CHEMBL3045261`, `DOI:10.1007/s00044-009-9162-3`) | Listed `pLD50 = 7.01` (rat PO) | **Obvious unit/parsing error** (not `~100 nM` LD50); `PMID:6968216` notes chronic mortality only at `500 mg/kg` |

---

## 5. Chronic Safety, DILI, BBB & Regulatory Status

- **Hepatotoxicity (DILI):** Isolated Spanish reports describe acute hepatitis (`PMID:8465053`, *Rev Clin Esp* 1993; `PMID:8008964`, *Rev Clin Esp* 1994; no abstracts). Crucially, the systemic metabolite class (salicylates/aspirin) carries **NIH LiverTox Likelihood Score `A[HD]`**: predictable, usually reversible transaminase elevations at `1.8–3.2 g/day` (`> 250 µg/mL` serum salicylate). Note `PMID:3264273`'s anti-inflammatory fosfosal regimen (`2,400 mg t.i.d.`) reaches `276 µg/mL` — squarely inside the hepatotoxic/salicylism threshold for chronic use!
- **Cardiac / Renal / GI / CNS:** No hERG signal for fosfosal (`AC50 > 30 µM`, `CHEMBL5291721`) or classical QT prolongation for salicylate. However, chronic high-dose salicylates cause **nonlinear zero-order elimination** (`t1/2` extends from `2–4.5 h` to `18–36 h` in toxicity), **salicylism/tinnitus**, GI/renal impairment, acid-base disruption (respiratory alkalosis / metabolic acidosis), and pediatric **Reye syndrome**. Fosfosal itself is **BBB-impermeant** (polyanion); liberated salicylic acid **freely crosses BBB/CSF** via passive acid partitioning and drives CNS toxicity.
- **Toxicology (`PMID:6968216`):** Acute toxicity heightened at `pH 1.0` (i.p.); long-term rat/animal exposure caused growth retardation and significant mortality at `500 mg/kg` despite limited routine blood-chemistry changes.
- **Regulatory & Clinical Status:** Historical Spanish analgesic (Disdolen; `PMID:7012470`, `1 g t.i.d. × 8 d`, `n=60`), **discontinued in Spain ~2007** (`AEMPS` historical records; context `PMID:16287555`). `CHEMBL287275` lists `max_phase = 2.0` (`withdrawn = False`), indicating no safety recall—likely commercial obsolescence—and **`0` trials on ClinicalTrials.gov v2** (`fosfosal`, `UR-1521`, `Disdolen`).

---

## 6. Formulation / Delivery Workarounds & Medicinal Chemistry Assessment

- **Can formulation rescue intact fosfosal?** **No for chronic systemic NNMT inhibition.** Enteric coating reduces acidic hydrolysis (`pH < 5.3`), yet **intestinal, hepatic, and plasma alkaline phosphatases** still cleave fosfosal rapidly (`IV t1/2 = 2.7–6.7 min`, `PMID:2719746`). Liposomes, rectal, nasal, or IV infusion cannot counteract rapid systemic dephosphorylation plus poor membrane uptake (`charge -2/-3`). Local sustained release (e.g., PMMA/bioactive-glass bone cement, `PMID:14741603`, `PMID:16260032`) applies only to orthopedic analgesia, not systemic aging biology.
- **Pro-prodrug / bioisostere redesign?** Masking as a bis-POM/ProTide phosphonate (`Ar-O-PO3²⁻ → Ar-CH2-PO3²⁻`) to prevent ALP cleavage creates a **de novo NCE**, eliminating drug-repurposing advantages — and **still makes no SAR sense** given electrostatic repulsion against NNMT `ASP167`/`ASP197`.

---

## 7. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation / Novelty** | `0` experimental NNMT hits for fosfosal or salicylic acid; `max_tanimoto = 0.1667` | **CRITICAL** | `CHEMBL2346486` (`593` records); PubMed/EuropePMC (`0` hits) |
| **Docking / MD Physics** | Dianion/trianion (`-2/-3` at pH 7.4) vs. di-aspartate (`ASP167`/`ASP197`) Nam site; `0` Arg/Lys `< 6.6 Å`; likely neutral-SMILES artifact | **CRITICAL** | `PDB:5YJF` coordinates; `pKa1 ≈ 1.85`, `pKa2 ≈ 3.5` |
| **Oral & IV Pharmacokinetics** | `~0%` intact oral `%F`; IV `t1/2 = 2.7 min` (rat), `6.7 min` (dog); `Cmax,u ≈ 0 nM`; `TPSA 104 Å²` blocks cell/BBB uptake | **CRITICAL** | `PMID:2719746`, `PMID:3264273`, `PMID:2777424`, `PMID:30246144` |
| **Metabolite NAD⁺ Confounder** | SA (`Cmax,u ≈ 200–600 µM` at `2.4 g t.i.d.`) inhibits **NAPRT** (`Ki = 160 µM`) & activates AMPK (`A0.5 = 1 mM`) | **HIGH** | `WO2017162840A1` (`CHEMBL4417637` typo!); `PMID:22517326` |
| **Hepatotoxicity / DILI** | 2 isolated fosfosal hepatitis cases; systemic salicylates carry **LiverTox `A[HD]`** (`>250 µg/mL`, overlapping `276 µg/mL` `Cmax,ss`) | **HIGH** | `PMID:8008964`, `PMID:8465053`; NIH LiverTox; `PMID:3264273` |
| **Chronic Systemic Safety** | Saturable zero-order SA kinetics (`t1/2` → `18–36 h`), salicylism, GI/renal/Reye risk; rat mortality at `500 mg/kg` | **HIGH** | `PMID:3264273`, `PMID:6968216`; salicylate toxicokinetics |
| **Off-Target / Transporter DDI** | `PDE3A AC50 = 9.8 µM`; `OATP1B1` `68.7%` & `OATP1B3` `92.8%` inhib (`10 µM`); `STAT5b Ki = 29.3 µM` | **MEDIUM** | `CHEMBL5291721` (`PMID:37468498`), `PMID:23571415`, `PMID:32227557` |
| **hERG / GPCR Safety Panel** | Clean `hERG` (`CHEMBL240`), `COX-1/2`, `5-HT2B` & 66 other NIBR assays (`AC50 > 30 µM`) | **LOW** | `CHEMBL5291721` (`PMID:37468498`) |
| **Supply / Clinical Maturity** | Discontinued in Spain (~2007); `0` CT.gov trials; `max_phase = 2.0` in ChEMBL (no safety recall) | **MEDIUM** | AEMPS history; `PMID:16287555`; CT.gov v2 |

---

## 8. Final Recommendation

**Deprioritize (`DOWNGRADE_RISK`).** Fosfosal fails on four orthogonal axes: (1) zero intact systemic exposure (`~0%` PO `%F`, `2.7–6.7 min` IV `t1/2`), (2) polyanionic electrostatic clash with NNMT's `ASP167`/`ASP197` Nam site (flagging the `-8.501 kcal/mol` / `1.316 Å` hit as a probable protonation artifact), (3) high-dose salicylate metabolite liabilities (`LiverTox A[HD]`, `NAPRT Ki = 160 µM` antagonizing NAD⁺ salvage), and (4) discontinued supply with `0` NNMT evidence. *Optional pipeline-hygiene step only:* re-dock the **dianion/trianion** at `pH 7.4` before auditing other phosphate-bearing hits in the library; do **not** advance fosfosal to experimental campaigns—redirect budget toward cell-permeable, neutral nicotinamide-site or bisubstrate scaffolds (`PDB:5YJF`/`6PVS`).