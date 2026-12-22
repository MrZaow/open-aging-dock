# Primary Audit: JNJ-54175446 (`BROAD_02346`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Fit
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (investigational Phase 1/2 clinical candidate with only 10–11 day human multiple-dose safety data and potent constitutive P2X7R/IL-1β immunosuppression; chronic daily aging use is unsupported without >28-day safety and orthogonal ROCK2 validation).
- **Rationale:** JNJ-54175446 (`CHEMBL4079239`, `CID 90409366`, `CAS 1627902-21-9`) shows strong *in silico* docking to human ROCK2 (`UniProt:O75116`, consensus `-10.307 kcal/mol`) with high scaffold novelty (`max_tanimoto = 0.17`, `0` PubMed hits linking it to ROCK2 or aging). However, it is a known nanomolar **P2X7 receptor antagonist** (`UniProt:Q99572`, `IC50 = 3.47 nM`, `Ki = 5.01 nM`) with **no experimental ROCK2 biochemical or cellular validation** and **no MD simulation data** (`md_verdict: null`).

---

## 2. Target Novelty & In Silico Binding Assessment
- **Target:** Rho-associated protein kinase 2 (`ROCK2_HUMAN`, `CHEMBL2973`, `UniProt:O75116`, EC `2.7.11.39`).
- **Docking & Structural Contacts:** Consensus `-10.307 kcal/mol` (`conf1: -10.111 kcal/mol`, `conf2: -10.503 kcal/mol`; theoretical $K_d \approx 27.5\text{ nM}$ at 298 K), forming `15` contacts (`2` polar) across `ILE98_A, ARG100_A, GLY101_A, ALA119_A, LYS121_A, LEU123_A, MET169_A, LEU221_A, ALA231_A, ASP232_A`, engaging the hinge (`MET169_A`) and catalytic/DFG pocket (`LYS121_A`, `ASP232_A`).
- **PubMed Novelty:** `0` PubMed articles link `"JNJ-54175446"` to `ROCK2`, `ROCK`, `aging`, `longevity`, or `senescence` (out of `17` total indexed JNJ-54175446 papers). MD stability/free-energy metrics are missing (`md_verdict: null`).

---

## 3. Known Pharmacology, Off-Targets & Confounding Risk
- **Primary Target (P2X7R, `UniProt:Q99572`):** Selective, CNS-penetrant allosteric P2X7 antagonist (`PMID:28493698`, `PMID:41330895`):
  - Human P2X7 $\text{Ca}^{2+}$ flux (1321N1 cells): `IC50 = 3.47 nM` (`0.003467 uM`); $[{}^3\text{H}]$-A-804598 binding `Ki = 5.01 nM` (`0.005012 uM`) (`PMID:28493698`).
  - Human whole blood BzATP-induced IL-1β release: `IC50 = 7.94 nM` (`0.007943 uM`); PBMC `IC50 = 19.95 nM` (`PMID:28493698`).
  - Rat P2X7 (`UniProt:Q64663`): `IC50 = 1.55 nM`, `Ki = 5.01 nM` (`PMID:28493698`).
- **Selectivity & CYP/hERG Panel (`PMID:28493698`):**
  - Purinergic selectivity: inactive up to `10 uM` against P2X1 (`P51575`), P2X2 (`Q9UBL9`), P2X3 (`P56373`), P2X2/3, and P2X4 (`Q99571`).
  - Cardiac safety: hERG (`UniProt:Q12809`, $[{}^3\text{H}]$-dofetilide binding) `IC50 = 10 uM`.
  - CYP450 inhibition: CYP1A2 (`P05177`), CYP2C9 (`P11712`), CYP2C19 (`P33261`), CYP2D6 (`P10635`), CYP3A4 (`P08684`) `IC50 = 10 uM`; CYP2C8 (`P10632`) `IC50 = 9.6 uM`.
- **Confounding Risk:** Because JNJ-54175446 potently suppresses microglial/peripheral P2X7-driven IL-1β/IL-18 release (`PMID:37482560`, `PMID:38259288`), any phenotypic aging/anti-inflammatory signal could arise entirely from P2X7R antagonism rather than ROCK2 inhibition.

---

## 4. Human PK, Bioavailability & Exposure vs. Predicted Affinity
- **Physicochemical Properties:** MW `440.8 Da`, `XLogP = 3`, `TPSA = 76.8` Å², `HBD = 0`, `HBA = 9`, `RotatableBonds = 2`, `QED = 0.5687`, `InChIKey: CWFVVQFVGMFTBD-SECBINFHSA-N`.
- **Human Clinical PK (`PMID:30260294`, `PMID:30262518`, `PMID:32248747`):**
  - **Oral Bioavailability (`%F`):** Absolute `%F` is not published in open human SAD/MAD reports (no IV human arm; relative solid vs. suspension BA studied in `NCT02930694`). Food significantly increases oral bioavailability/exposure; $AUC_\infty$ scales dose-proportionally while $C_{\text{max,plasma}}$ increases sub-proportionally (`PMID:30260294`).
  - **Cmax & CNS Penetration:** At `600 mg` fed (`PMID:30260294`), total $C_{\text{max,plasma}} = 1,475 \pm 163\text{ ng/mL}$ ($\approx 3.35\text{ }\mu\text{M}$). At `300 mg`, unbound $C_{\text{max,plasma}} = 88.3 \pm 35.7\text{ ng/mL}$ ($\approx 200\text{ nM}$) and $C_{\text{max,CSF}} = 114 \pm 39\text{ ng/mL}$ ($\approx 259\text{ nM}$), confirming high BBB permeability.
  - **Exposure vs. Affinity:** While unbound plasma/CSF $C_{\text{max}}$ ($\sim 200\text{–}259\text{ nM}$ at `300 mg`) exceeds the docking-derived theoretical $K_d$ ($\sim 27.5\text{ nM}$), brain P2X7 PET occupancy (`NCT03088644`, `PMID:30262518`) already approaches saturation above `50 mg` (`IC50 = 82 ng/mL` for ex vivo IL-1β suppression, `PMID:30260294`), leaving zero pharmacological window free of P2X7 blockade.

---

## 5. Clinical Safety & Commercial Availability
- **Clinical Trials (`5` registered):** `NCT02515955` (Phase 1 SAD/MAD, `COMPLETED`), `NCT02930694` (Phase 1 BA, `COMPLETED`), `NCT03088644` (Phase 1 PET occupancy, `COMPLETED`), `NCT02902601` (Phase 1 MDD, `COMPLETED`), and `NCT04116606` (Phase 2 MDD, status `UNKNOWN`).
- **Safety Profile:** Well tolerated up to `600 mg` single dose (`PMID:30260294`: 55.9% $\ge 1$ TEAE, headache most common at 18.6%, 0 SAEs), `50–450 mg` q.d. × 11 days (`PMID:32248747`), and 10 days in MDD patients (`N = 69`, `PMID:37482560`, mild-to-moderate AEs). No acute DILI, hERG (`IC50 ~10 uM`), or black-box flags, but chronic >11-day human safety and long-term immunomodulatory effects are uncharacterized.
- **Availability:** Investigational drug (not FDA/EMA approved, not OTC). Commercially available for research (`CAS 1627902-21-9`) via MedChemExpress (`HY-117508`) and Sigma-Aldrich/Merck.

---

## 6. Recommended Next Steps
1. Run MD simulations (`>=100 ns`) of JNJ-54175446 bound to ROCK2 (`UniProt:O75116`).
2. Test direct recombinant human `ROCK2` and `ROCK1` biochemical `IC50`/`Ki` alongside an orthogonal kinase panel before attributing any cellular phenotype to ROCK2 rather than P2X7 (`UniProt:Q99572`).