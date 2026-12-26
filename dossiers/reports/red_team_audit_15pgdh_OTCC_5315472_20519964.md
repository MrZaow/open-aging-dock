<!-- task_key=red_team_audit:15pgdh_OTCC_5315472 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Bisdemethoxycurcumin (`15pgdh_OTCC_5315472`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict: `DOWNGRADE_RISK`** — **Do not allocate further GPU MD compute.** While Boltz-2 (`73.67%`, `ipTM 0.9671`), consensus docking (`-10.367 kcal/mol`), and `3x2 ns` explicit-water MD (`STABLE_EXPLICIT`, mean RMSD `1.606 ± 0.224 Å` across `[1.62, 1.325, 1.874] Å`, MM-GBSA `-34.00 kcal/mol`) indicate stable pocket residence, bisdemethoxycurcumin (BDMC; PubChem `CID 5315472`, `CHEMBL105350`, SMILES `O=C(/C=C/c1ccc(O)cc1)CC(=O)/C=C/c1ccc(O)cc1`) fails translational red-team gates across mechanism, pharmacokinetics, assay validity, and chronic safety.

---

### 1. Target Novelty & Mechanistic Directionality Conflict
- **No direct 15-PGDH enzymatic inhibition data:** Querying ChEMBL (`CHEMBL105350`, 178 bioactivity records) against human 15-PGDH (`CHEMBL1293255`) returns **0 direct binding or IC50 assays**. The only prostaglandin-pathway records for BDMC are weak micromolar cyclooxygenase hits (`CHEMBL230` COX-2 `IC50 = 36,370 nM`; `CHEMBL2949` COX-1 `41.7%` inhibition; `CHEMBL4102` COX-2 `33.2%` inhibition), which would confound cellular PGE2 readouts upstream of 15-PGDH.
- **Published opposite pharmacology via the exact same electrophilic motif:** In `PMID: 32735936` (*J Nutr Biochem*, 2020), curcumin **upregulated 15-PGDH mRNA and protein** in gastric mucosal cells and mouse stomach in vivo via ERK1/2–JNK phosphorylation, nuclear c-Jun/c-Fos (AP-1) binding to the 15-PGDH promoter, and DNMT1 suppression. Crucially, tetrahydrocurcumin (which lacks the α,β-unsaturated carbonyl) **failed** to induce 15-PGDH, proving the electrophilic enone Michael acceptor drives transcriptional induction. Because BDMC retains the identical bis-α,β-unsaturated β-diketone warhead, intact-cell exposure risks **increasing** 15-PGDH expression—directly opposing the anti-aging/regenerative goal of 15-PGDH inhibition.
- **PAINS / IMPS liability:** `PMID: 28074653` (Nelson et al., 2017) classifies curcuminoids as both **PAINS** and **IMPS** (invalid metabolic panaceas) due to covalent thiol/cysteine reactivity, colloidal aggregation, and >120 inconclusive clinical trials.

---

### 2. Oral Bioavailability, First-Pass Metabolism & Clinical PK Realism
- **Severe free-fraction bottleneck:** Despite moderate lipophilicity (`MW 308.3`, `XLogP 3.3`, 6 rotatable bonds), native oral curcuminoids exhibit near-zero systemic exposure due to poor aqueous solubility, high fecal loss, and rapid intestinal/hepatic glucuronidation and sulfation.
- **Even enhanced formulations fail to reach plausible IC50/Ki exposure:** In an independent human crossover PK study (`PMID: 40487425`, 2025) testing 570–2,280 mg of AOV, Longvida (lipid/SLCP), and NovaSOL (micellar) ± piperine, **unconjugated (free) plasma curcumin remained `<2 nM` in most subjects** (piperine provided zero benefit). Even micellar NovaSOL peaked transiently at **6.7–38 nM at 30 min** before rapidly clearing—at least 100-fold below typical in vitro active concentrations—while >99% of plasma exposure consisted of poorly membrane-permeable glucuronide/sulfate conjugates.
- **BDMC-specific gap:** BDMC represents only ~4–8% of standard *Curcuma longa* extracts. Although curcuminoid formulation trials exist (`NCT06300021` Turmipure Gold, `NCT01982734` micelles, `NCT05542394`), there is no clinical PK proof that oral BDMC (even as a phytosome or micelle) sustains free unbound plasma `Cmax` anywhere near micromolar target engagement.

---

### 3. Regimen & Clinical Safety Fit (`REJECTED_CLINICAL_SAFETY` for chronic daily use)
- **Idiosyncratic DILI warning:** A 2026 USP Dietary Supplement Admission Evaluation and Labeling Expert Committee (DSAEL EC) review (`PMID: 42364655`) documented clinically apparent hepatotoxicity (typically 1–4 months post-initiation, rarely progressing to acute liver failure) linked to turmeric/curcuminoid supplements—especially bioavailability-enhanced formulations—leading to a recommended USP monograph cautionary label.
- **Additional safety/promiscuity flags:** Curcuminoid extracts show cytotoxicity in cell panels (`PMID: 43219937`), and BDMC carries reactive Michael-acceptor promiscuity (`CHEMBL105350`, 178 activities; `PMID: 42939678`).
- **Classification:** Unsuitable as a **`CHRONIC_DAILY_CANDIDATE`**; classify as **`REJECTED_CLINICAL_SAFETY` / PK-unviable** for systemic chronic 15-PGDH inhibition.

---

### 4. Lab & OTC Access
- **CAS Numbers (verified):** `24939-16-0` (primary), `33171-05-0` (secondary/isomeric), `22608-12-4`.
- **Availability:** Widely available as a chemical reference standard/reagent (Sigma-Aldrich, MedChemExpress, LGC, Fisher) and as a minor (~4–8%) constituent of OTC turmeric supplements, but **not available as a pure, cheap regulated generic drug**.

---

### Recommended Action
Downgrade from MD queue (`DOWNGRADE_RISK`). Only revisit if an **in vitro recombinant human 15-PGDH (`CHEMBL1293255`) enzymatic assay** (with detergent + DTT thiol-scavenger controls to exclude PAINS/covalent artifacts) and a **cellular *HPGD* mRNA/protein counter-screen** prove direct inhibition without AP-1 transcriptional induction—or pivot to non-electrophilic scaffolds.