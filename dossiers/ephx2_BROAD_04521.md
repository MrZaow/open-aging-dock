# Tier 1 Primary Audit: Tulrampator (`ephx2_BROAD_04521`) vs. Soluble Epoxide Hydrolase (`EPHX2`)

## 1. Compound & Target Identity
- **Candidate:** **Tulrampator** (`S 47445`, `S47445`, `CX-1632`, `BROAD_04521`)
- **Identifiers:** CAS `1038984-31-4` | PubChem `CID:24857397` | `CHEMBL1276826` | InChIKey `JHCFQXNWYDLBOG-UHFFFAOYSA-N`
- **Physicochemical Profile:** MW `380.4 g/mol`, `XLogP = 3.5`, `RotatableBondCount = 4`, `QED = 0.693`
- **Target:** Human soluble epoxide hydrolase (**sEH / EPHX2**, `CHEMBL2409`, UniProt `P34913`)
- **Commercial / Regulatory Status:** Discontinued **Phase 2** investigational small molecule (Servier / Cortex Pharmaceuticals). **Not FDA/EMA-approved and not available OTC**; available only as a laboratory research reagent (e.g., MedChemExpress, InvivoChem).

---

## 2. Target Validation & Literature Novelty
- **Aging Target Relevance (`EPHX2`):** Genetic knockout or small-molecule inhibition of sEH (`P34913`) attenuates astrocyte/microglial neuroinflammation and amyloid pathology in 5xFAD Alzheimer's mice (`PMID:33298560`) and reduces colon cellular senescence (`p21`, `p16`, `Tp53`, SA-β-gal) and ER stress in aged mice (`PMID:36901999`).
- **Repurposing Novelty:** **Novel (`0` hits)** in Europe PMC linking `tulrampator` / `S 47445` / `CX-1632` to `EPHX2` or `epoxide hydrolase`. Structural novelty vs. known `CHEMBL2409` ligands is high (`max_tanimoto = 0.1867`).
- **In Silico Structural Evidence:** Strong consensus docking (`-11.467 kcal/mol`; conf1 `-11.552`, conf2 `-11.382 kcal/mol`) with 9 contacts (3 polar) engaging key hydrolase active-site residues (`ASP335_A`, `TRP336_A`, `ASP496_A`, `GLN384_A`, `MET339_A`, `THR360_A`, `LEU408_A`, `LEU417_A`, `LEU499_A`, `MET419_A`), corroborated by MD stability (`STABLE_BINDER`, `rmsd_mean_A = 0.811 Å`, `md_interaction_kcal = -32.04 kcal/mol`). However, **no experimental `EPHX2` `IC50` or `Ki` exists**.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Primary Known Mechanism:** Selective positive allosteric modulator of AMPA receptors (**AMPA-PAM** / ampakine). In ChEMBL (`CHEMBL1276826`, doc `CHEMBL1275320` / `PMID:20839777`), it shows `EC2 = 0.1 uM` (`100 nM`) AMPA potentiation.
- **Potency & Selectivity (`PMID:28886144`):** Potentiates human and rat AMPA receptor subtypes (`GluA1/2/4` flip/flop `EC50 = 2.5–5.4 uM`; `GluA4 flop` `EC50 = 0.7 uM`), enhances glutamate-evoked currents from `0.1–0.3 uM`, and protects rat cortical neurons at `10 uM`, while remaining inactive at NMDA and kainate receptors.
- **Repurposing Selectivity Risk:** Because tulrampator already modulates CNS AMPA receptors at `100 nM–5.4 uM`, achieving selective peripheral/CNS `EPHX2` inhibition without unintended ampakine CNS activity requires experimental `EPHX2` `IC50` / `Ki` well below `100 nM`.

---

## 4. Human Oral Bioavailability, PK & Unbound `Cmax` Gap
- **Clinical Dosing:** Administered orally once daily (`5 mg`, `15 mg`, `50 mg` PO QD) in 24-week Phase 2 Alzheimer's (`NCT02626572`, `n=520`, `PMID:31297437`) and adjunctive MDD (`NCT02805439`, `n=400`, `15/50 mg` QD) trials.
- **Preclinical Rat PK:** Oral bioavailability **`%F ~ 43%`**, `t1/2 ~ 2.7 h` (`2–3.6 h`), brain-to-plasma ratio `~0.8` at 1 h, and `Cmax ~ 1.2 ug/mL` (`~3.15 uM` total) at `10 mg/kg` PO (preclinical vendor summaries; chronic `10 mg/kg` PO also rescued LTP in aged mice, `PMID:28603025`, and neurotrophins in aged rats, `PMID:28442348`).
- **Critical Human PK Missingness:** Neither `NCT02626572` (`PMID:31297437`) nor `NCT02805439` publicly reports human `%F`, hepatic first-pass extraction, plasma protein binding (`fu`), or unbound human `Cmax` at `5–50 mg/day`. Consequently, **unbound `Cmax` vs. target `EPHX2` `IC50`/`Ki` cannot yet be quantitatively verified**.

---

## 5. Clinical Safety & Regimen Classification
- **Safety Profile:** Clean clinical safety in elderly humans. In `PMID:31297437` (24-week DBPC trial in 520 AD patients aged 55–85 at `5–50 mg/day` PO), tulrampator showed **no specific or unexpected safety signals** vs. placebo; development was halted solely due to lack of cognitive/depressive efficacy. Preclinically (`PMID:28886144`), acute doses up to `1000 mg/kg` in rodents caused no convulsions, tremors, or locomotor impairment. ChEMBL records `black_box_warning = 0`, and no hERG, DILI, or carcinogenic red flags are reported in public literature.
- **Regimen Fit Classification:** **`CHRONIC_DAILY_CANDIDATE`** (not `INTERMITTENT_PULSE_ONLY`, not `REJECTED_CLINICAL_SAFETY`), supported by 24-week daily oral tolerability (`5–50 mg QD`) in an elderly clinical population (`PMID:31297437`), contingent on experimental `EPHX2` `IC50` confirmation and `>10×` selectivity over AMPA (`0.1 uM`).

---

## 6. Verdict & Next Experimental Gates
- **Verdict:** **`UNCERTAIN_NEEDS_DATA`**
- **Required Verification:** (1) Biochemical human `EPHX2` (`P34913`) `IC50`/`Ki` assay (confirming `<100 nM` potency below `0.1 uM` AMPA `EC2`), (2) cellular target engagement (EET/DHET ratio), and (3) human plasma protein binding (`fu`) and Phase 1/2 human unbound `Cmax` at `5–50 mg` PO QD.