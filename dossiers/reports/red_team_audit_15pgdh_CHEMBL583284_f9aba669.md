<!-- task_key=red_team_audit:15pgdh_CHEMBL583284 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

### Executive Audit Summary

`CHEMBL583284` (PubChem CID `24178187`, InChIKey `OTPRETHMSRRHTI-UHFFFAOYSA-N`, `MLS-0202011.0001`; 5-fluoro-2-methoxy-N-(quinolin-3-yl)benzenesulfonamide) should be **downgraded from `PROMISING_NOVEL` (`DOWNGRADE_RISK`)** before allocating additional GPU MD compute. While physicochemical properties appear favorable on paper (MW `332.36`, QED `0.80`, ALogP `3.18` / XLogP `2.8`, TPSA `68.29` Å², HBD `1`, HBA `4`, 0 Ro5 violations) and MD shows low backbone drift (`1.072 Å` at `-9.776 kcal/mol`), the prior rationale rests on a misleading interpretation of ChEMBL selectivity, ignores severe NAD+-pocket competition and analog ADMET liabilities, and misclassifies an uncataloged archival MLSCN sample (`phase: "Catalog"`) with no CAS number or PubChem commercial vendors.

---

### 1. Challenge to `prior_reason` ("Outstanding... >10 uM inactive ChEMBL assays")

- **Illusion of Broad Selectivity:** The ">10 µM inactive ChEMBL assays" reflect **only 3 confirmatory records across 2 targets** (`CHEMBL5979` TNAP and `CHEMBL2284` GAPDH) from a single 2009 TNAP medicinal chemistry paper (`CHEMBL1154612`, PMID `19821572`) and its MLSCN/PubChem BioAssay follow-up (`CHEMBL1201862`). There is **zero** broad kinase, protease, GPCR, hERG, CYP, or dehydrogenase profiling.
- **GAPDH Assay Is Not Cleanly Inactive:** Inspection of PubChem BioAssay for CID `24178187` shows AID `1227` (*GAPDH Dose Response Colorimetric Assay*) is explicitly flagged **`Inconclusive`** (despite ChEMBL storing `IC50 > 10000.0 nM`), and AID `440259` (COS1 cell TNAP) is **`Unspecified`**. Only AID `1056` is `Inactive`.
- **TNAP Activity Cliff & Scaffold Risk:** Every close 5-substituted analog of `CHEMBL583284` (≥76% ChEMBL Tanimoto similarity) in the 2-methoxy-N-(quinolin-3-yl)benzenesulfonamide series is a **potent TNAP (`CHEMBL5979`) inhibitor**:
  - `CHEMBL1569928` (5-Cl): TNAP `IC50 = 6.0 nM`
  - `CHEMBL4215759` (5-CF3): TNAP `IC50 = 26.0 nM`
  - `CHEMBL569639` (5-Br): TNAP `IC50 = 91–141 nM`
  - `CHEMBL567850` (5-OMe): TNAP `IC50 = 190–270 nM`
  - `CHEMBL571720` (5-Me): TNAP `IC50 = 649–650 nM`
  Thus, `CHEMBL583284` sits on a razor-thin activity cliff on a privileged TNAP-inhibiting scaffold (note also a corrupted PubChem depositor synonym `"5-Chloro-2-methoxy-N-(quinolin-3-yl)benzenesulfonamide"` on CID `24178187`). Potent TNAP off-target activity risks impaired skeletal/dental mineralization (hypophosphatasia-like toxicity).

---

### 2. PubMed Novelty & Target-Site Realism (`NAD301_A`)

- **Novelty Confirmed, Validation Absent:** `pubmed_novelty = []`, `pubmed_pk_safety = []`, `clinical_trials_count = 0`, and EuropePMC shows 0 pharmacology papers linking `CHEMBL583284`/`OTPRETHMSRRHTI` to 15-PGDH (`CHEMBL1293255`, which has 26,086 ChEMBL records). Novelty is real solely because this compound is an untested singleton from an unrelated TNAP screen.
- **Cofactor-Pocket (`NAD301_A`) Translation Hurdle:** Docking onto the **NAD+ cofactor pocket** subjects any reversible inhibitor to fierce competition against physiological intracellular `[NAD+]` (~`0.1–0.5 mM`). Even a low-nanomolar intrinsic `Ki` suffers a large Cheng-Prusoff potency shift in cells unless binding is non-competitive/uncompetitive (unlike established 15-PGDH tool inhibitors such as `SW033291`). Moreover, NAD+-mimetic binding raises substantial cross-reactivity risk across the **SDR / dehydrogenase superfamily** (GAPDH, HSD11B1/2, CBR1, ALDHs), which more MD trajectories cannot resolve.

---

### 3. Oral %F, Unbound Plasma Cmax vs. Cellular IC50 Realism

While `CHEMBL583284` itself has no PK/ADMET records, **measured ChEMBL ADMET data on its closest structural analogs** expose significant liabilities:
- **Microsomal Instability (`CHEMBL613694`):** `48.0%` remaining (`CHEMBL571720`, 5-Me), `49.0%` (`CHEMBL569639`, 5-Br), and `78.0%` (`CHEMBL567850`, 5-OMe)—indicating substantial CYP-mediated clearance (likely 2-methoxy O-demethylation and quinoline oxidation).
- **Permeability & Solubility (`CHEMBL612558`, `CHEMBL2362975`):** Permeability drops as low as **`7.0%`** (`CHEMBL571720`) up to `54–58%` (`CHEMBL569639`/`CHEMBL567850`); solubility is `37.9–138.2 µg/mL`.
- **Unbound Exposure Gap:** Secondary aryl sulfonamides with `ALogP 3.18` typically exhibit high plasma protein binding (`PPB > 95%`, `fu,p < 0.05`). Combining high PPB, ~50% microsomal turnover, variable permeability, and NAD+ cofactor shift makes achieving `unbound plasma Cmax >= cellular IC50` orally unrealistic without significant med-chem optimization.

---

### 4. Safety: Chronic vs. Pulse Regimen, DILI, hERG, and BBB

- **On-Target Pharmacology (Chronic vs. Pulse):** 15-PGDH inhibition elevates systemic and tissue **PGE2**. While intermittent/pulse dosing supports stem-cell and tissue regeneration (muscle, bone marrow, colon, cartilage), **chronic continuous PGE2 elevation** carries known theoretical risks of tumor promotion/angiogenesis (notably colorectal neoplasia) and EP1–EP4-mediated GI cramping, diarrhea, flushing, and hyperalgesia.
- **BBB Penetration:** With `MW 332.36`, `TPSA 68.29` Å², and `HBD 1`, `CHEMBL583284` sits squarely inside CNS/BBB-penetrant physicochemical space—risking central PGE2 elevation (pyrexia, altered nociception/neuroinflammation) for peripheral indications.
- **DILI & hERG Alerts:** Cleavage or metabolic bioactivation of the N-(quinolin-3-yl) sulfonamide can liberate **3-aminoquinoline** (a heteroarylamine DILI/mutagenicity alert) or form reactive quinone/epoxide intermediates on the electron-rich 2-methoxyaryl ring. Lipophilic 3-ring quinoline sulfonamides also require early **hERG** screening.

---

### 5. CAS / Vendor Access

- `pubchem_cas = []`, and PubChem PUG View returns `404 NotFound` for both `Chemical Vendors` and `Patents`.
- Despite `phase: "Catalog"`, `CHEMBL583284` (`MLS-0202011.0001`) lacks verified commercial catalog availability and would require custom 1-step synthesis (5-fluoro-2-methoxybenzenesulfonyl chloride + 3-aminoquinoline) prior to assaying.

---

### Recommendation

**Halt additional GPU MD compute (`DOWNGRADE_RISK`).** Do not advance in silico until wet-lab gating confirms: (1) custom resynthesis/QC, (2) biochemical 15-PGDH `IC50` at physiological `[NAD+]` (0.5 mM), and (3) counter-screens against **TNAP**, **GAPDH**, representative **SDR/dehydrogenases**, **hERG**, and **human/mouse liver microsomes**.