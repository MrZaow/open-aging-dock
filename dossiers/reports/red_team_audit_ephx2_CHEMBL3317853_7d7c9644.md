<!-- task_key=red_team_audit:ephx2_CHEMBL3317853 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Tier 4 Red-Team Audit — `ephx2_CHEMBL3317853` (`CHEMBL3317853` / `CID 49852187`)

### Verdict: `DOWNGRADE_RISK`
Do **not** allocate additional GPU MD compute to `CHEMBL3317853` under its current `PROMISING_NOVEL` ranking. The `prior_reason` overstates structural alignment with sEH pharmacophores, omits the compound's known ion-channel origin, and misclassifies an unstocked academic screening sample (`KUC108593N`) as a ready `"Catalog"` hit.

---

### 1. Challenge to `prior_verdict` & `prior_reason`
- **Pharmacophore Misclassification ("sEH urea-mimetic"):** Inspection of the SMILES `Cc1cccc(C(=O)Nc2cccc(NC(=O)c3ccc(C(F)(F)F)cc3)c2)c1` shows an **N,N'-(1,3-phenylene)bis-benzamide** (bis-anilide), **not** a urea (`-NH-C(=O)-NH-`). Canonical potent sEH inhibitors rely on a 1,3-disubstituted urea (or compact α-hydroxy/amide) to form bidentate syn-NH hydrogen bonds to catalytic `Asp335` alongside carbonyl acceptance from `Tyr383`/`Tyr466`. Separating two `-NH-C(=O)-` groups across a rigid *meta*-phenylene core prevents classic bidentate urea geometry. Thus, the `-11.13 kcal/mol` consensus docking score is vulnerable to hydrophobic pocket-filling bias (`ALogP 5.52`, `3` aromatic rings, `4-CF3`) rather than productive catalytic-triad stabilization.
- **Zero EPHX2 Validation or Neighbor SAR:** ChEMBL (`CHEMBL3317853`) contains **0 EPHX2 (`CHEMBL2409`) assays**, and querying the top 15 ChEMBL structural neighbors (similarity `68.3%–84.6%`, including `CHEMBL3183773`, `CHEMBL1403534`, `CHEMBL3181946`) against `CHEMBL2409` returned **0 EPHX2 bioactivity records**.
- **Unacknowledged Ion-Channel Scaffold Origin:** ChEMBL records tie `CHEMBL3317853` to a single medicinal chemistry paper (`CHEMBL3351482`, `PMID 25017033`, Flaherty et al., *Bioorg Med Chem Lett* 2014) optimizing bis-amides as **TASK-1 (`KCNK3`) potassium channel inhibitors**:
  - `CHEMBL3367859` (`TASK-1` / `CHEMBL2321613`): **20.2% inhibition at 3 µM** (thallium flux, CHO cells)
  - `CHEMBL3367860` (`TASK-1`): `IC50 > 3000 nM`
  - `CHEMBL3367861` (`TASK-3` / `KCNK9`): `IC50 > 30000 nM`
  Calling it `"0 sub-uM off-targets"` obscures that it already exhibits measurable low-µM activity (`20.2%` at 3 µM) on the exact off-target family its parent series was designed to inhibit.

---

### 2. PubMed Novelty & PubChem BioAssay Verification
- **PubMed Novelty:** Direct PubMed queries confirm **0 hits** for `KUC108593N OR CHEMBL3317853` (aside from the linked ChEMBL source paper `PMID 25017033` on TASK-1) and **0 hits** for `EPHX2 AND (bis-benzamide OR bisamide)`. As an EPHX2 hypothesis, the link is novel; chemically, however, the molecule is a previously disclosed MLSMR/KU screening analog (`KUC108593N`, `KSC-19-197`, `BDBM50050535`).
- **PubChem BioAssays (14 rows verified):** `11/14` rows are MLSMR two-pore potassium channel (`KCNK9`/`TASK1`) and selectivity screens marked `Inactive` (including `AID 540323`, a FluxOR thallium assay in hERG-expressing cells). The remaining `3/14` rows (`AID 1183444`, `1183445`, `1183446`) are ChEMBL mirrors of the TASK-1/TASK-3 assays marked `Unspecified`.

---

### 3. Oral `%F` / Unbound Plasma `Cmax,u` vs `IC50` Realism
- **Physicochemical Profile (`C22H17F3N2O2`, MW `398.38`):** `ALogP 5.52` (**1 Lipinski Ro5 violation**; PubChem `XLogP 4.8`), `TPSA 58.2 Å²`, `HBD 2`, `HBA 2` (ChEMBL) / `5` (PubChem), `RotatableBondCount 4`, `AromaticRings 3`, `QED 0.61`.
- **Solubility & Free-Fraction Trap:** Planar, conjugated *m*-phenylene bis-anilides with high lipophilicity (`ALogP 5.52`) suffer from strong crystal-lattice packing, poor aqueous kinetic solubility, and heavy plasma protein binding (`fu,p` typically very low). Even if oral absorption (`%F`) is rescued by formulation, low `fu,p` compresses unbound `Cmax,u`. Because abundant tissue sEH produces **Target-Mediated Drug Disposition (TMDD)** at low exposures, an unvalidated hit that would realistically require nanomolar potency to overcome low `Cmax,u` faces severe PK/PD headwinds unless `ALogP` is reduced by ≥1.5–2 log units.
- **Metabolic Soft Spot:** The *m*-tolyl methyl (`Cc1cccc(...)`) is prone to rapid CYP-mediated benzylic oxidation, further capping oral exposure.

---

### 4. Chronic vs Pulse Regimen Safety (DILI, hERG, On-Target, BBB)
- **DILI / Reactive Metabolite Alert (High Concern for Chronic Dosing):** Enzymatic amidase cleavage of either benzamide bond unmasks an **aniline / 1,3-phenylenediamine** derivative, a classic structural alert for CYP bioactivation to reactive quinone-imine/nitroso species, idiosyncratic DILI, and genotoxicity under chronic daily administration.
- **hERG & Cardiac Electrophysiology:** `AID 540323` (`Inactive` in FluxOR thallium flux) reduces immediate concern for potent hERG block, but `ALogP 5.52` + 3 aromatic rings + verified `20.2%` @ 3 µM activity on `TASK-1` (`KCNK3`, expressed in human atrium/CNS) requires formal patch-clamp hERG and K2P selectivity profiling before advancing analogs.
- **BBB Penetration:** With MW `398.4`, `TPSA 58.2 Å²`, `HBD 2`, and `XLogP 4.8`, passive BBB permeability is expected to be moderate-to-high (though high brain tissue binding and uncharacterized P-gp efflux will govern free brain levels).
- **On-Target EPHX2 Pharmacology:** While sEH inhibition shows anti-inflammatory and cardioprotective effects (e.g., `PMID 40139877`, `PMID 39962970`), chronic systemic EET stabilization carries potential on-target risks in aging cohorts—specifically **pro-angiogenic / tumor-permissive signaling**, hypotension interactions, and altered pulmonary vascular tone. Pulse or indication-targeted regimens would be preferable to chronic lifelong dosing if a true sEH lead emerged from this series.

---

### 5. CAS / Commercial Vendor Access
- **`phase: "Catalog"` Is Unverified:** PubChem PUG-View returns **`404 NotFound`** for both **CAS** and **Chemical Vendors** (`pubchem_cas: []`).
- **Deposit Provenance:** PubChem SIDs (`104221967`, `312349885`, `313069273`) map only to the **University of Kansas Specialized Chemistry Center / MLSMR** (`KUC108593N`), **ChEMBL**, and **BindingDB**. Acquisition requires custom synthesis (bis-acylation of 1,3-phenylenediamine) or academic archive request rather than standard catalog procurement.

---

### Recommended Next Gate (Before Further GPU MD)
1. **Pause GPU MD** on `CHEMBL3317853` as-is.
2. Require **experimental human EPHX2 (`sEH`) biochemical `IC50`** + **kinetic solubility (`PBS pH 7.4`)** + **hepatocyte/microsomal amidase stability (monitoring free 3-amino-benzamide / 1,3-phenylenediamine release)** via custom synthesis (~1–2 steps) **or** deprioritize in favor of true low-`ALogP` (`2.0–3.5`) polar-capped ureas/amides without a dianiline core.