<!-- task_key=deep_red_team:15pgdh_CHEMBL4541964:r1 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

# Deep Red-Team Review: Zatolmilast (`CHEMBL4541964`) vs 15-PGDH (`CHEMBL1293255`)

**Verdict:** `PATENT_BLOCK`  
**Candidate:** Zatolmilast (BPN14770; CAS `1606974-33-7`; PubChem CID `90111638`; MW `405.8`; XLogP `5.4`)  
**In Silico Context:** Consensus docking `-10.36 kcal/mol`; MD verdict `STABLE_BINDER`

---

## 1. Patent / Freedom-to-Operate (FTO) & Commercial Access
- **Active Composition-of-Matter & Method-of-Use Block:** Zatolmilast (BPN14770) is a proprietary investigational asset originated by **Tetra Discovery Partners** and acquired by **Shionogi & Co., Ltd.** (2020). Key granted IP includes **U.S. Patent No. 10,093,686** (issued Oct 9, 2018, covering heteroaryl PDE4 inhibitors and methods of use), with core patent family protection extending into the **mid-2030s (~2034–2035)**.
- **Regulatory Exclusivity & Active Clinical Pipeline:** Holds **FDA & EC Orphan Drug Designations** and **FDA Fast Track Designation** for Fragile X syndrome (FXS). Although Shionogi's pivotal Phase 2b/3 **EXPERIENCE** trials (`NCT05358886` adults; `NCT05163808` adolescents) missed their 13-week primary cognitive endpoint (NIH-TCB CCC), the 208-week open-label extension (`NCT05367960`) and a Phase 2 trial in Jordan's Syndrome / PPP2R5D (`NCT06717438`) remain `ACTIVE_NOT_RECRUITING`.
- **Lab & OTC Access:** **Not FDA-approved, not available OTC, and no cheap generic exists.** Only available as a specialty chemical reagent (e.g., MedChemExpress, Cayman Chemical, Axon Medchem) for research use under FTO restrictions.

---

## 2. PubMed Novelty & ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto)
- **PubMed Novelty:** `0` publications (`pubmed_novelty = []`) link Zatolmilast / BPN14770 to **15-PGDH (`HPGD`, `CHEMBL1293255`)**. All published literature (e.g., PMID `31013090`, `39488698`, `37525115`) characterizes it exclusively as an allosteric negative modulator of **PDE4D**.
- **Primary Off-Target Saturation Risk (`PMID 31013090` / `CHEMBL4396869`):**
  - Activated dimeric **PDE4D3** (S54D): `IC50 = 7.4 nM` ($I_{\max} = 89.0\%$)
  - Activated dimeric **PDE4D7** (S129D): `IC50 = 7.8 nM` ($I_{\max} = 90.2\%$)
  - Wild-type **PDE4D7** / **PDE4D2** / **PDE4D** $\Delta$UCR2: `IC50 = 1018 nM` / `127 nM` / `6561 nM`
  - **PDE4B1** (S133D): `IC50 = 2013 nM`
  - *Implication:* Any biochemical or in vivo attempt to engage 15-PGDH will potently saturate dimeric PDE4D and elevate intracellular cAMP, creating severe mechanistic confounding (cAMP elevation can indirectly modulate prostaglandin signaling independently of 15-PGDH).
- **ChEMBL Similarity (`>= 0.70` Tanimoto):** Only 3 close structural analogs exist in ChEMBL: `CHEMBL5845675` (0.82), `CHEMBL5776627` (0.77), and `CHEMBL5912453` (0.73). All three have activities recorded solely against `PDE4B` (`CHEMBL275`) and `PDE4D` (`CHEMBL288`), with zero screening data against `15-PGDH` (`CHEMBL1293255`, 26,086 total records).

---

## 3. Clinical PK, Oral Bioavailability & Dose Realism
- **Oral Absorption & First-Pass Metabolism (`CHEMBL4396869`):** High preclinical oral bioavailability (**82%** C57Bl/6 mouse; **80%** rat; **80%** dog), high apical-to-basal MDCK-MDR1 permeability ($53 \times 10^{-6}\text{ cm/s}$, low efflux ratio `1.3`), and strong microsomal stability (**88% remaining** at 30 min across human, dog, rat, and mouse liver microsomes). Mouse $t_{1/2} = 10\text{ h}$, brain-to-plasma ratio $= 0.45$ (unbound $K_{p,uu} \approx 0.18$). Aqueous kinetic solubility at pH 7.4 is `95 µM`. No liposomal/phytosome reformulation is needed for oral absorption.
- **Unbound Human $C_{max}$ vs Predicted Affinity:**
  - At the clinical Phase 2/3 **25 mg** oral dose (25 mg BID regimen), human single-dose mean total $C_{max} \approx 362\text{ ng/mL}$ ($\approx 892\text{ nM}$ at MW `405.8`; $T_{max} \approx 2.1\text{ h}$; $\text{AUC} \approx 2101\text{ h}\cdot\text{ng/mL}$).
  - **High Plasma Protein Binding:** Human PPB is **99.5%** ($f_u = 0.005$, `CHEMBL4396869`), yielding an estimated **unbound human $C_{max,u} \approx 4.5\text{ nM}$**.
  - *PK Gap:* `~4.5 nM` unbound is calibrated for its single-digit nanomolar primary target (`PDE4D`, `7.4–7.8 nM`). Unless Zatolmilast inhibits 15-PGDH with $\text{IC}_{50} \lesssim 10\text{ nM}$—which is unverified—clinical doses will fail to achieve meaningful unbound target occupancy, while dose escalation is capped by PDE4-class emesis and CNS adverse effects.

---

## 4. Safety, Toxicity Flags & Counter-Screen Plan
- **hERG / QT:** `CHEMBL240` `IC50 > 10,000 nM` (>2,200× above unbound human $C_{max,u}$); low clinical QT/hERG risk.
- **CYP450 DDI:** `CYP3A4` `15,000 nM`, `CYP2C19` `43,000 nM`, `CYP2C9` `> 51,000 nM`, `CYP2D6` `> 100,000 nM` (low CYP inhibition liability at clinical exposure; Phase 1 rosuvastatin DDI study `NCT07011992` completed).
- **AMES / Preclinical Tox / DILI:** Bacterial mutagenicity was assessed in the preclinical package (`CHEMBL4396869`) alongside 90-day dog vascular toxicity, rat CNS/pulmonary safety (up to 60 mg/kg PO), and high-dose tolerability (100 mg/kg PO in dog/rat caused emesis, tremor, inappetence, and weight loss). Human Phase 2/3 FXS trials reported clean tolerability without acute DILI or severe adverse event flags.
- **Regimen & Safety Classification:** `CHRONIC_DAILY_CANDIDATE` from a clinical tolerability standpoint (25 mg BID oral in FXS), **not** `REJECTED_CLINICAL_SAFETY`, yet **non-actionable due to `PATENT_BLOCK`**.
- **Required Counter-Screens (if academic tool validation is pursued):**
  1. Direct biochemical human **15-PGDH (`HPGD`)** enzymatic $\text{IC}_{50}$ assay (NAD+/PGE2) to confirm whether `-10.36 kcal/mol` translates to `< 10 nM` potency.
  2. Parallel **PDE4D3 / PDE4D7** counter-screen and cellular PGE2 vs cAMP orthogonal readouts to decouple 15-PGDH inhibition from PDE4D-driven cAMP signaling.