<!-- task_key=red_team_audit:cd38_BROAD_04267 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: `cd38_BROAD_04267` (`TC-O-9311`)

**Verdict:** `DOWNGRADE_RISK`  
**Candidate:** `TC-O-9311` (`BROAD_04267` | `CHEMBL3633893` | PubChem `CID 3376937` | `CAS 444932-31-4`)  
**Target:** Human CD38 (`ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1`)  
**Prior Verdict:** `PROMISING_NOVEL` (`-10.491 kcal/mol`, `STABLE_BINDER`, MD RMSD `1.405 Å`)

---

## 1. Executive Critique of `prior_verdict` & `prior_reason`
The `PROMISING_NOVEL` classification relies on two flawed assumptions that fail red-team verification:
1. **False Novelty (`0 PubMed hits` artifact):** Pre-fetched PubMed title/abstract search returned `[]`, and NCBI `esearch` for `"TC-O-9311"`/`"444932-31-4"` returned `0`. However, ChEMBL cross-referencing and EuropePMC full-text search confirm `TC-O-9311` (`TC-O 9311`) is a **well-characterized commercial GPR139 agonist probe** documented in `PMID: 26396690` (`CHEMBL3632607`, *ACS Med. Chem. Lett.* 2015), `PMID: 29599718`, `PMID: 30774960`, and `PMID: 30971885` (4 EuropePMC full-text hits). Out of **1,044 ChEMBL activity records** for `CHEMBL3633893`, **0 involve CD38**. The CD38 link is purely computational (`-10.491 kcal/mol`, RMSD `1.405 Å`).
2. **False "Clean" Profile (`PAINS=0` misses 5 ChEMBL structural alerts):** Although `PAINS=0` and Ro5-compliant (`MW 365.39`, `ALogP 3.32`, `TPSA 88.69 Å²`, `HBD 3`, `HBA 4`, `RotB 4`, `QED 0.62`), ChEMBL flags **5 structural alerts** on `CHEMBL3633893`:
   - **Glaxo:** `R17 acylhydrazide`
   - **Dundee:** `Oxygen-nitrogen single bond` (heteroatom–heteroatom single bond alert)
   - **MLSMR:** `Hetero_hetero`, `hydrazine`, and `acyl hydrazine`

**Recommendation:** Halt additional GPU MD compute on `TC-O-9311`. Do not advance this exact structure as a CD38 lead.

---

## 2. Primary Off-Target Conflict & Exposure Realism (PK / Unbound Cmax vs. IC50)
- **Potent Known Pharmacology (`GPR139` & `FFAR4`):** `CHEMBL3633893` is a potent full/super-agonist of human **GPR139** (`EC50 = 43.0 nM`, `Emax = 125.0%`, `pChEMBL = 7.37`, `CHEMBL3632607`; ~`39 nM` reported in vendor datasheets) and shows secondary **FFAR4 (GPR120)** agonism (`EC50 = 3,000.42 nM`, `pChEMBL = 5.52`, `CHEMBL5442687`).
- **Unbound Plasma `Cmax,u` vs. Putative CD38 `IC50`:** Unoptimized docking hits typically exhibit micromolar `IC50`s (0.5–20 µM). Achieving CD38 target engagement (`Cmax,u >= IC50`) would **saturate GPR139 (`43 nM`) by 10–500×**. Conversely, dosing below GPR139 activation (`Cmax,u << 43 nM`) leaves CD38 completely uninhibited unless `TC-O-9311` unexpectedly achieves low-nanomolar CD38 potency.
- **Poor In Vivo PK & Limited BBB Exposure:** Despite `ALogP 3.32` and `TPSA 88.69 Å²`, `PMID: 26396690` and subsequent SAR literature document that `TC-O-9311` suffers from **very limited rat brain exposure** and **suboptimal PK/metabolic stability** (motivating replacement with second-generation scaffolds such as `JNJ-63533054`). The acylsemicarbazide (`-C(=O)-NH-NH-C(=O)-NH-`) and 1-naphthyl rings (`3` aromatic rings, `np_likeness_score = -1.43`) confer solubility, plasma-protein binding, and amidase/CYP clearance liabilities that severely limit oral `%F` and `Cmax,u`.

---

## 3. Chronic vs. Pulse Regimen Safety (DILI, hERG, On-Target CD38)
- **DILI & Genotoxicity Risk (Acylsemicarbazide):** Enzymatic or chemical cleavage of the acylhydrazide/acylsemicarbazide bridge risks releasing **hydrazine-bearing fragments** and **1-naphthylamine / naphthylhydrazine** intermediates—classic drivers of reactive metabolites, covalent protein binding, and idiosyncratic DILI. This is unacceptable for **chronic** longevity dosing and remains a liability even under **pulse** regimens.
- **hERG / Cardiac Safety:** No experimental hERG data exist in the 1,044 ChEMBL records (`0` clinical trials). The lipophilic naphthyl-urea motif (`XLogP 3.3`) warrants hERG screening if any analog series is pursued.
- **On-Target CD38 & CNS Off-Target Pharmacology:** Unlike depleting anti-CD38 antibodies (e.g., daratumumab), catalytic CD38 inhibitors avoid immune cytopenia, but chronic CD38 inhibition perturbs bifunctional `cADPR`/`ADPR`-mediated intracellular Ca²⁺ signaling. More critically, CNS-enriched **GPR139** (habenula, hypothalamus, striatum) functionally interacts with dopamine D₂ receptors (`PMID: 30971885`), creating neuroendocrine and neuropsychiatric off-target risk under any systemic regimen—even with low brain-to-plasma partitioning if plasma concentrations must reach micromolar levels to inhibit CD38.

---

## 4. CAS / Vendor Access & Next-Step Gate
- **Vendor Access:** `CAS 444932-31-4` (`MFCD02372953`, `ZINC2761895`) is commercially available off-the-shelf (Sigma-Aldrich, MedChemExpress, R&D Systems, MedKoo).
- **Strict Triage Gate:** **Do NOT spend further GPU MD compute.** Only if `cd38_BROAD_04267` is retained as a cheap experimental validation benchmark, purchase `CAS 444932-31-4` solely for a **1-step human CD38 NADase `IC50` assay** alongside **mouse/human plasma stability**. If CD38 activity is confirmed (`IC50 < 1 µM`), treat the binding pose strictly as a **scaffold-hopping template** to replace the acylsemicarbazide linker and eliminate `43 nM` GPR139 agonism.