<!-- task_key=red_team_audit:15pgdh_GRAS_20838599 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Translational Audit — Terpinyl Cinnamate (`GRAS_20838599`) × 15-PGDH (`HPGD`)

## 1. Executive Summary & Challenge to `prior_verdict`

**Verdict: `DOWNGRADE_RISK`** (downgraded from `UNCERTAIN_NEEDS_DATA`).

While `prior_reason` accurately identifies chemical novelty, FEMA GRAS flavoring status (`FEMA 3051`, `CAS 10024-56-3`), lack of experimental `IC50`/MD data, and poor intact oral bioavailability, deeper medicinal-chemistry and translational pharmacology auditing uncovers **five compounding attrition risks** that shift this candidate from "uncertain" to **high translational failure risk**:

1. **Wrong hydrolysis mechanism assumed in `prior_reason`:** Terpinyl cinnamate is a **tertiary alcohol ester** (*p*-menth-1-en-8-yl *trans*-cinnamate). It is sterically hindered against classical carboxylesterase (CES1/CES2) acyl-oxygen hydrolysis, yet analogous tertiary terpene esters (e.g., linalyl acetate) undergo rapid **acid-catalyzed gastric $A_{AL}1$ alkyl-oxygen cleavage** ($t_{1/2} < 5\text{ min}$ in simulated gastric fluid) via a tertiary carbocation, liberating *trans*-cinnamic acid and α-terpineol plus rearranged/dehydrated terpenes.
2. **Severe hydrophobic docking-bias & aggregation artifact risk:** With `0 HBD`, `2` weak ester `HBA`, `TPSA 26.30 Å²`, and estimated `LogP ~5.5–5.8`, a consensus docking score of `-10.096 kcal/mol` is a classic non-polar tunnel scoring-function artifact rather than credible tight binding against the 15-PGDH catalytic tetrad (`Asn107`–`Ser138`–`Tyr151`–`Lys155`) and induced-fit lid hinge (`Phe185`/`Tyr217`; `PMID:36774348`).
3. **Insurmountable free-concentration (`Cmax,u`) deficit:** Even at an unvalidated `500 mg` oral bolus (`>125,000×` the US dietary MSDI), predicted intact `Cmax,u` (`~0.59 nM`) falls **1,700×–85,000× short** of plausible unoptimized hit potency (`1–50 µM`).
4. **On-target chronic safety liability:** `15-PGDH` is an established *in vivo* **colon tumor suppressor** (`PMID:16880406`) whose pharmacologic inhibition promotes colorectal metastasis via EMT upregulation (`PMID:36288851`). **Chronic daily oral dosing is unacceptable** for an unoptimized OTC/nutra scaffold.
5. **Stereochemical, electrophilic, and access gaps:** Commercial `CAS 10024-56-3` is a **racemic/isomeric mixture** of niche B2B flavor-grade material (not an OTC supplement), whereas `CID 20838599` is the single `(1S)` enantiomer; the conjugated α,β-unsaturated ester also carries a weak **Michael acceptor (Brenk/RIFM)** structural alert.

---

## 2. Compound Identity, Physicochemistry & Benchmark SAR

| Parameter | Terpinyl Cinnamate (`GRAS_20838599`) | `SW033291` (`CHEMBL4061483`) | `CHEMBL4070789` (benchmark analog) |
| :--- | :--- | :--- | :--- |
| **PubChem / ChEMBL** | `CID 20838599`; **absent from ChEMBL** (exact & connectivity `CKYQZYGVFMSSKH`) | `CHEMBL4061483` (tool inhibitor) | `CHEMBL4070789` (chiral analog) |
| **CAS / Regulatory** | `CAS 10024-56-3`; `FEMA 3051`; `JECFA 669`; `FLAVIS 09.757`; `CoE 330`; `21 CFR 172.515` | Preclinical tool only | Preclinical tool only |
| **Formula / MW** | `C19H24O2` / `284.40 g/mol` (PubChem: `284.39`; exact mass `284.1776`) | `412.61 g/mol` | Thieno[2,3-b]pyridine sulfoxide |
| **HBD / HBA / TPSA** | `0` / `2` / `26.30 Å²` | Polar amino/sulfoxide/heteroaryl core | Polar amino/sulfoxide/heteroaryl core |
| **Rot. bonds / Rings / Fsp³** | `5` (incl. ester C–O) / `2` (`1` arom.) / `0.421` (`21` HA) | Multi-aryl heteroaromatic | Multi-aryl heteroaromatic |
| **Lipophilicity (`LogP`)** | Est. `5.5–5.8` (very low aq. solubility, `<1 mg/L` / `<3.5 µM` est.) | `ALogP 6.18` (poor aq. solubility; cyclodextrin vehicle needed) | Improved polarity vs `SW033291` |
| **Stereo / Purity** | SMILES encodes **`(1S),(E)`** isomer (`InChIKey: CKYQZYGVFMSSKH-GWKQRERASA-N`); commercial CAS is typically **racemic/isomeric mixture** (`≥95%`) | Racemic sulfoxide tool | Enantiopure `(S)`-sulfoxide |
| **15-PGDH Potency** | **Unmeasured** (docking `-10.096 kcal/mol`; Tanimoto `0.2667`) | **`Ki = 0.1 nM`** (`PMID:26068857`; cell `EC50 ~40 nM`) | **`Ki = 0.06 nM`** (ChEMBL `CHEMBL4049436`) |
| **Structural Alerts** | **α,β-unsaturated ester** (weak Michael acceptor; Brenk/RIFM alert); **high aggregation risk** (`LogP >5.5`) | Tight-binding non-competitive; poor solubility | Tight-binding (`PDB:8CVN` / `8CWL` class) |

**Structural Mechanism Discrepancy:** Seven human 15-PGDH (`UniProt:P15428`, `CHEMBL1293255`) experimental structures exist in RCSB PDB: `2GDZ` (1.65 Å, NAD+), `8CVN` (2.4 Å, cryo-EM with `SW209415`), `8CWL` (2.9 Å, `SW222746`), `8FD8` (3.3 Å, NADH), `9PFL` (1.65 Å), `9PFM` (1.88 Å), and `12YV` (1.9 Å). High-affinity inhibitors (`CHEMBL6170291`, `CHEMBL6151495`, `CHEMBL6152103`, `CHEMBL6173663`; doc `CHEMBL6115043`) reach **A549 cellular `IC50 = 0.05–0.06 nM`** (biochemical `IC50 = 0.22–0.28 nM`) by engaging conserved polar anchors and locking the **induced-fit dynamic lid** via hinge residues **`Phe185` and `Tyr217`** (`PMID:36774348`). Terpinyl cinnamate lacks any H-bond donor or heteroaromatic polar pharmacophore, leaving Vina-style `-10.096 kcal/mol` scoring dominated by non-specific desolvation/hydrophobic packing and π-contacts in the PGE2 tunnel.

---

## 3. PubMed, EuropePMC, ChEMBL & ClinicalTrials.gov Novelty Check

- **PubMed (`0` relevant hits):** Direct queries for `"terpinyl cinnamate"` / `"10024-56-3"` return zero primary pharmacology papers on PubMed. Pre-fetched `PMID:32007632` (*Hemidesmus indicus*, Nandy et al. 2020) is non-specific phytochemical noise.
- **EuropePMC (`4` hits for `"terpinyl cinnamate"`):** Only EFSA `FGE.15Rev1` (`PMID:37213860`, 2008) / `FGE.15Rev2` (2011), a wine-metabolome review detecting trace dietary/urinary appearance (Lekka et al. 2023), and an unrelated phorbol prodrug paper (`PMID:32435369`). Zero evidence of 15-PGDH/HPGD inhibition or aging pharmacology.
- **ChEMBL (`CHEMBL1293255`, `26,086` bioactivities):** Terpinyl cinnamate is **absent from ChEMBL** (0 exact or connectivity matches). Both hydrolysis products — **cinnamic acid (`CHEMBL27246`)** and **α-terpineol (`CHEMBL447597`)** — as well as four tested ester congeners (`CHEMBL361197` benzyl, `CHEMBL493921` phenethyl, `CHEMBL318196` ethyl, `CHEMBL1911017` octyl cinnamate) have **0 activity records on 15-PGDH**. Note: Natural-product virtual screening for 15-PGDH sarcopenia hits exists (`PMID:38904907`, Ahmad et al. 2024), but terpinyl cinnamate is not validated therein.
- **ClinicalTrials.gov (`v2 API`):** `0` trials for terpinyl cinnamate. Active translational benchmark is **Epirium Bio `MF-300`** (`NCT07613684`, Phase 1 SAD/MAD completed; `NCT07921420`, Phase 2b age-related sarcopenia, 24 weeks, not yet recruiting), plus observational biomarker study `NCT07751263` (OA/AS) and vitamin D 15-PGDH upregulation trial `NCT01465113` (completed).

---

## 4. Quantitative Oral PK, Ester Cleavage & Free-Concentration (`Cmax,u`) Math

### 4.1 Stability & Absorption Mechanism (Correcting `prior_reason`)
- **Enzymatic hydrolysis (CES1/CES2):** Bulky **tertiary** alcohol esters resist enzymatic acyl-oxygen cleavage because steric crowding prevents formation of the tetrahedral acyl-enzyme intermediate. (By contrast, primary/secondary phenolic esters hydrolyze rapidly in plasma, e.g., `PMID:37804730`, Wang et al. 2024.)
- **Acid-catalyzed gastric cleavage ($A_{AL}1$):** Under gastric acidity (pH `1.2–2.0`, 37°C), tertiary terpene esters cleave via **alkyl-oxygen fission** through a tertiary carbocation intermediate. Precedent with linalyl acetate (*JECFA/INCHEM summary of Hall 1979 & Letizia et al. 2003*) shows **$t_{1/2} < 5\text{ min}$** in simulated gastric fluid with cyclization/rearrangement to α-terpineol and dehydration byproducts. Terpinyl cinnamate similarly risks rapid pre-absorptive loss to **cinnamic acid + α-terpineol** (and limonene/terpinolene-like dehydration products), compounded by dissolution-limited absorption (`LogP ~5.5–5.8`).

### 4.2 Parent Ester Free-Concentration vs Potency (`MW = 284.40 g/mol`)

Formula: `Cmax,tot (µM) = [Dose (mg) × F / Vd (L)] / 284.40 × 1000`; `Cmax,u (nM) = Cmax,tot (µM) × fu × 1000`.

| Dosing Scenario | Oral `%F` (est.) | Assumed `Vd` / `fu` | `Cmax,tot` | **`Cmax,u` (free)** | Required `IC50` for 50% Occupancy | Deficit vs Realistic `1–50 µM` Hit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **EU MSDI flavoring** (`0.1 µg/day`, JECFA) | `1%` | `70 L` / `0.01` | `5.0 × 10⁻⁵ nM` | **`5.0 × 10⁻⁷ nM`** | `≤ 5 × 10⁻⁷ nM` | **`2×10⁹–1×10¹¹×`** |
| **US MSDI flavoring** (`4 µg/day`, JECFA) | `1%` | `70 L` / `0.01` | `2.0 × 10⁻³ nM` | **`2.0 × 10⁻⁵ nM`** | `≤ 2 × 10⁻⁵ nM` | **`5×10⁷–2.5×10⁹×`** |
| **Hypothetical `100 mg` oral** (unvalidated) | `0.5%` | `150 L` / `0.01` | `11.7 nM` | **`0.12 nM`** | `≤ 0.12 nM` | **`8,500×–427,000×`** |
| **Hypothetical `500 mg` oral** (unvalidated) | `0.5%` | `150 L` / `0.01` | `58.6 nM` | **`0.59 nM`** | `≤ 0.59 nM` | **`1,700×–85,000×`** |
| **Enteric + liposomal best-case** (`500 mg`) | `10%` | `100 L` / `0.02` | `1,758 nM` | **`35.2 nM`** | `≤ 35 nM` | **`28×–1,420×`** |

*Note:* Achieving 50% target inhibition from oral intact terpinyl cinnamate at realistic `F ~0.5%` would require **`SW033291`-like sub-nanomolar potency (`≤0.59 nM`)** — chemically implausible without polar anchor redesign.

### 4.3 Hydrolysis Metabolite Exposure & Off-Target Liability (`500 mg` Parent = `1.758 mmol`)
- **Cinnamic acid (`CHEMBL27246`, MW `148.16`, max `260.5 mg` released):** Rapid human oral absorption (`Tmax 15–36 min`), short half-life (`t1/2 ~30–45 min`, glycine conjugation to hippuric acid), moderate human plasma protein binding (`64–66%`, `fu ~0.34–0.36`). From 5 g cinnamon in humans, `Cmax ≈ 1.9 µM` → **`Cmax,u ≈ 0.66 µM`** (cf. related propolis cinnamate PK in humans, `PMID:33688872`). **0 records on `15-PGDH`**, yet shows off-target ChEMBL potencies: `HDAC` (`CHEMBL2093865`, `Ki 8.21 nM` — verify assay context), `Tankyrase 1/2` (`CHEMBL3038515`, `IC50 685 nM`), `HCAR2` (`CHEMBL3785`, `Ki 4.9 µM`), `AKR1B1` (`CHEMBL1900`, `IC50 68.1 µg/mL` / `~460 µM`), and `xanthine oxidase` (`CHEMBL1929`, `IC50 26.4 µg/mL` / `~178 µM`).
- **α-Terpineol (`CHEMBL447597`, MW `154.25`, max `271.2 mg` released):** Quantitative human oral `Cmax`/`%F`/`t1/2` remain uncharacterized. Low acute toxicity (rat oral `LD50 ~4,300–5,170 mg/kg`; mouse `LD50 ~2,830 mg/kg`; Ames-negative; developmental screening `NOAEL ~200 mg/kg/day`). **0 records on `15-PGDH`.**

---

## 5. Safety, Regimen Classification & Formulation Workarounds

- **Regimen Classification: `INTERMITTENT_PULSE_ONLY` (target-class constraint); NOT a `CHRONIC_DAILY_CANDIDATE`.**
  - **On-target GI neoplasia / metastasis risk:** `15-PGDH` genetic deletion causes a **7.6-fold increase in colon tumors** in `Min` mice and abolishes C57BL/6J resistance to AOM-induced adenomas/carcinomas (`PMID:16880406`). Pharmacologic inhibition with `SW033291` **increases colon cancer metastasis via EMT gene induction** (`PMID:36288851`). Any geroprotective 15-PGDH program targeting sarcopenia (`PMID:33303683`, `PMID:43017731`, `PMID:43176735`) or acute tissue/stroke repair (`PMID:38188604`) must use **intermittent/pulsed or tissue-localized dosing** with GI malignancy screening, not indefinite daily oral exposure.
  - **Compound-level safety:** `JECFA 669` concluded "no safety concern at current levels of intake" strictly for **Class I dietary flavoring** (`0.1–4 µg/day`, well below `1,800 µg/day` TTC). No dedicated terpinyl cinnamate 90-day NOAEL, hERG/QT, or DILI study exists; read-across from **linalyl cinnamate** (`CAS 78-37-5`, `PMID:27475043`, `PMID:12804654`: non-genotoxic; reproductive/local respiratory TTC Cramer Class I `0.03`/`1.4 mg/day`) and **benzyl cinnamate** (`CAS 103-41-3`, `PMID:32360217`, `PMID:18037214`) supports trace safety only. *In vivo* high-dose hepatotoxicity (DILI), hERG, and CYP inhibition remain **unprofiled**. Note: **BBB penetration** is likely high for intact neutral ester (`TPSA 26.3 Å²`, `HBD 0`), raising uncharacterized CNS/seizure risk if systemic ester levels were artificially boosted via non-oral routes.
- **Delivery & Redesign Workarounds:** Oral phytosomes/liposomes alone **cannot fix gastric $A_{AL}1$ acidolysis or lack of potency**. If pursued experimentally, **enteric-coated lipid/SEDDS formulations** or **sublingual/transdermal/intra-articular local delivery** (to avoid gastric acid + systemic colon PGE2 elevation) would be required — though medicinal-chemistry replacement of the labile tertiary ester with an **acid-stable amide/sulfonamide** anchored toward `Ser138`/`Tyr151`/`Phe185`/`Y217` (and removing the Michael-acceptor alkene) is strongly preferred over formulating the parent flavor ester.
- **Commercial / Lab Access:** **Not available OTC** and not a cheap generic supplement. Listed via specialty flavor/fragrance suppliers (e.g., Penta Manufacturing; custom CROs) as **price-on-request** (`~$100–500+/g` research grade), typically as an **unseparated racemic/isomeric mixture**.

---

## 6. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| **Target Novelty** | Zero published 15-PGDH inhibition for parent ester, metabolites, or close cinnamate esters | **LOW** (favorable novelty) | PubMed `0` hits; ChEMBL `CHEMBL1293255` (`26,086` acts) = `0` records; CT.gov `0` trials |
| **Docking / SAR Credibility** | `-10.096 kcal/mol` likely hydrophobic tunnel bias; `0 HBD`, lacks lid-hinge anchors | **HIGH** | `TPSA 26.3 Å²`, `LogP ~5.5–5.8` vs `SW033291` (`Ki 0.1 nM`) & `PDB:8CVN`/`8CWL` (`Phe185`/`Tyr217`, `PMID:36774348`) |
| **Assay Artifact / Reactivity** | High colloidal aggregation risk (`LogP >5.5`); weak α,β-unsaturated ester Michael acceptor | **HIGH** | Brenk/RIFM cinnamate alert; low aq. solubility (`<1 mg/L` est.); thiol reactivity unscreened |
| **Oral PK / Bioavailability** | Rapid gastric $A_{AL}1$ acidolysis (tertiary ester) + dissolution-limited uptake; `Cmax,u` deficit `1,700×–85,000×` | **CRITICAL** | Linalyl acetate SGF precedent (`t1/2 < 5 min`); `500 mg` est. `Cmax,u ~0.59 nM` vs `1–50 µM` |
| **Chronic On-Target Safety** | 15-PGDH is a colon tumor suppressor; chronic systemic blockade risks neoplasia/EMT metastasis | **CRITICAL** | `PMID:16880406` (7.6× Min tumors); `PMID:36288851` (SW033291 EMT metastasis) |
| **Compound Safety & Tox Gap** | GRAS applies only to `0.1–4 µg/day`; no hERG, DILI, or 90-day NOAEL at drug doses | **HIGH** | `FEMA 3051`, `JECFA 669`, `EFSA FGE.15Rev1` (`PMID:37213860`), read-across `PMID:27475043` |
| **Access / Stereochemistry** | Not OTC; niche B2B (`POR`, `~$100–500+/g`); commercial CAS is racemic vs docked `(1S)` | **MODERATE** | `CAS 10024-56-3` vs `CID 20838599` (`CKYQZYGVFMSSKH-GWKQRERASA-N`) |

---

## 7. Recommended Kill-Gate Protocol (If Screened In Vitro)

Do **not** advance terpinyl cinnamate to animal or oral longevity studies without passing **all five** low-cost gates:
1. **Analytical/Stereo QC:** Verify `(1S),(E)` vs `(1R),(E)` identity by chiral GC/HPLC-MS before assaying.
2. **Detergent- & Thiol-Controlled Enzymatic `IC50`:** Recombinant human 15-PGDH (`SW033291` positive control) **± `0.01%` Triton X-100** (rules out colloidal aggregation) and **± `1–5 mM` GSH/DTT** (rules out covalent Michael addition). Abort if `IC50 > 1 µM` or shifts `>3×` with detergent.
3. **100 ns Explicit-Solvent MD:** Docked pose stability (`RMSD < 2.5 Å`) in `PDB:2GDZ`/`8CVN` monitoring `Phe185`/`Tyr217` lid dynamics and catalytic tetrad contacts.
4. **GI Stability / Microsome Screen:** Simulated gastric fluid (`pH 1.2`, 37°C, `0–60 min`) and human intestinal/hepatic S9 confirming `A_AL1` cleavage kinetics.
5. **Med-Chem Pivot Criterion:** If real micromolar activity survives detergent/GSH controls, pivot immediately to **acid-stable, polar-anchored amide/heteroaryl bioisosteres** for **intermittent/localized** delivery rather than developing the GRAS flavoring ester orally.