## Tier 1 Primary Audit: Triflusal (`BROAD_04483`) vs. NNMT (`CHEMBL2346486`)

**Verdict:** `PROMISING_NOVEL` | **Regimen Fit:** `CHRONIC_DAILY_CANDIDATE` (requires wet-lab verification of parent vs. active metabolite HTB)

---

### 1. Target & In Silico Summary
- **Candidate:** Triflusal (`CHEMBL1332032`, PubChem `CID 9458`, `CAS 322-79-2`, MW `248.15`, XLogP `2.1`, QED `0.644`).
- **Target:** Human Nicotinamide N-methyltransferase (NNMT; `CHEMBL2346486`, UniProt `P40261`).
- **Docking & MD:** Strong consensus affinity (`-9.5 kcal/mol`; conf1 `-9.373`, conf2 `-9.627 kcal/mol`) with high scaffold novelty (`max_tanimoto = 0.1974` vs. known NNMT ligands), `15` binding-site contacts (`8` polar across `LEU164_A`, `ASP167_A`, `ALA168_A`, `ASP197_A`, `ALA198_A`, `SER201_A`, `TYR203_A`, `SER213_A`, `ALA247_A`, `ASN249_A`), and a `STABLE_BINDER` MD trajectory (`mean RMSD = 1.763 Å`, `MM/interaction = -17.8 kcal/mol`).

### 2. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty:** **No prior PubMed/EuropePMC publications** link triflusal or its deacetylated metabolite **HTB** (2-hydroxy-4-(trifluoromethyl)benzoic acid, `CHEMBL3244577`) to direct NNMT inhibition or modulation (only broad transcriptomic/pharmacogenomic mentions such as `PMID:39408698` and `PMID:34948113` exist without mechanistic NNMT interaction).
- **Known Pharmacology & Off-Targets:** Triflusal (`CHEMBL1332032`, Phase 3/Launched, `black_box_warning = 0`) is a trifluoromethylated salicylate antiplatelet agent that irreversibly inhibits platelet COX-1 (sparing endothelial prostacyclin) and suppresses NF-κB activation and *de novo* COX-2 expression (`PMID:10101034`: LPS-activated human blood PGE2 `IC50 = 0.16 mM` for triflusal, `0.39 mM` for HTB). In ChEMBL bioassays, triflusal shows weak micromolar off-target activity on CYP2C19 (`CHEMBL3622`, `AC50 = 3981.07 nM` / `3.98 µM`), USP2 (`CHEMBL1293227`, `Potency = 5011.9 nM`), HSD17B10 (`CHEMBL4159`, `12.59 µM`), 15-PGDH (`CHEMBL1293255`, `14.13 µM`), ALDH1A1 (`CHEMBL3577`, `15.85 µM`), and KDM4E (`CHEMBL1293226`, `15.85 µM`), with `AC50 > 30 µM` (`>30000 nM`) in cell-free `CHEMBL221` (COX-1) and `CHEMBL2056` (D1A) screens. Notably, triflusal also improved fasting glucose via increased insulin secretion in human obesity (`NCT00162799`, `PMID:18460568`; `200 µM` HTB active in human islets).

### 3. Oral Bioavailability, Prodrug Metabolism & Clinical PK Realism
- **Oral Absorption:** High human oral bioavailability (`83–100%`, `Tmax = 0.55–0.92 h`, `PMID:24105106`, `PMID:25546165`); standard oral capsules suffice (no liposomal/phytosomal formulation needed).
- **First-Pass Deacetylation (Critical PK Caveat):** Parent triflusal undergoes rapid intestinal/hepatic esterase cleavage (`t1/2 = 0.35–0.65 h`) into its long-lived active metabolite **HTB** (`t1/2 = 52.5–65.57 h` in `PMID:24105106`; `~34.3 h` in earlier PK studies).
  - **Parent Triflusal Peak:** After `900 mg` PO (`PMID:25546165`), total parent `Cmax = 13.96 µg/mL` fasting (`~56.3 µM`) and `9.55 µg/mL` fed (`~38.5 µM`), clearing rapidly within ~2–3 h.
  - **Metabolite HTB Steady-State & Unbound Cmax:** At the standard clinical dose (`600 mg/day` PO), total steady-state HTB reaches `Cmax,ss = 131 µg/mL` (`600 mg q24h`) to `172.96 µg/mL` (`300 mg q8h`) (`PMID:1618249`; `97.15–110.2 µg/mL` after single `900 mg` dose, `PMID:25546165`). However, HTB is `>99%` bound to human serum albumin with an **unbound free fraction of `0.27%–0.43%`** (`PMID:1618249`), yielding an **unbound HTB `Cmax,ss` of `~1.7–2.7 µM`** (`~636 µM` total at `131 µg/mL`, MW `206.12`).
- **PK vs. Predicted Affinity:** Unbound steady-state HTB (`1.7–2.7 µM`) and transient parent triflusal peaks overlap plausible sub-micromolar to low-micromolar biochemical potency suggested by `-9.5 kcal/mol` docking, **provided HTB retains NNMT binding** after loss of the O-acetyl group. Both parent triflusal and HTB (`CHEMBL3244577`) must be assayed in vitro against `P40261` NNMT.

### 4. Regimen & Clinical Safety Fit (`CHRONIC_DAILY_CANDIDATE`)
- **Classification:** **`CHRONIC_DAILY_CANDIDATE`** — approved for long-term daily oral administration (`600 mg/day`, e.g., `300 mg` BID) across multiple completed Phase 2–4 trials (`NCT01174693`, `NCT01612273`, `NCT02904109`, `NCT00162799`).
- **Safety Profile:** `black_box_warning = 0` in ChEMBL; no significant idiosyncratic DILI or hERG liability flagged in clinical trials. In a Cochrane meta-analysis of 5,219 vascular patients (`PMID:16034926`), triflusal matched aspirin efficacy (`OR 1.04`) while exhibiting a significantly lower risk of minor (`OR 1.60`) and major (`OR 2.34`) hemorrhages for aspirin vs. triflusal, though non-hemorrhagic GI symptoms (dyspepsia/epigastric discomfort) were slightly more frequent (`OR 0.84`).
- **Caveats:** Antiplatelet COX-1 inhibition still carries bleeding risk; contraindicated in active hemorrhage/peptic ulcer, salicylate hypersensitivity, severe hepatic/renal impairment, and concurrent anticoagulants/NSAIDs.

### 5. Lab & Commercial Access
- **CAS & Vendors:** `CAS 322-79-2` is widely stocked by standard research suppliers (e.g., Sigma-Aldrich, Cayman Chemical, MedChemExpress) alongside metabolite HTB (`CAS 328-90-5` / `CHEMBL3244577`).
- **Clinical Access:** Marketed internationally as an oral prescription generic/branded antiplatelet (`Disgren`, `300 mg` capsules; **not OTC** in most jurisdictions).

### Recommended Next Step
Run a comparative recombinant human NNMT (`P40261`) enzymatic `IC50`/`Ki` assay for **both parent triflusal (`CHEMBL1332032`) and HTB (`CHEMBL3244577`)** to determine whether the sustained unbound HTB exposure (`~1.7–2.7 µM`) drives target engagement in vivo.