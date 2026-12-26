<!-- task_key=red_team_audit:maob_CHEMBL118660 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `maob_CHEMBL118660` (`CHEMBL118660` / PubChem `CID 2981363`)

**Audit Verdict:** `DOWNGRADE_RISK` (Challenge to `prior_verdict: PROMISING_NOVEL`)  
**Recommendation:** **Hold GPU MD compute.** Do not advance to expensive MD simulations unless a low-cost biochemical triage first demonstrates potent MAO-B inhibition (`IC50 <= 50 nM`), `>100x` MAO-A selectivity, and acceptable human AVPR2/AVPR1A margins.

---

### 1. Challenge to Novelty & `prior_reason` ("0 PubMed hits")
* **Misleading novelty signal:** Automated PubMed queries using `CHEMBL118660` or `BDBM50052935` return 0 hits (and `pubmed_pk_error` hit HTTP 429; ChEMBL API returned HTTP 500), creating a false appearance of an unexplored "novel" scaffold.
* **Verified literature origin (`PMID 8784453`):** PubChem BioAssay records (`AID 217680`, `AID 217226`) directly link `CID 2981363` (`2-chloro-N-[4-(3,4-dihydro-2H-quinoline-1-carbonyl)phenyl]benzamide`) to **PMID `8784453`** (*J. Med. Chem.* 1996: *"Orally active, nonpeptide vasopressin V2 receptor antagonists: a novel series of 1-[4-(benzoylamino)benzoyl]-2,3,4,5-tetrahydro-1H-benzazepines and related compounds"*).
* **Implication:** This is **not** a de novo or dark chemical matter hit—it is a classic 1996 vaptan (OPC-31260 / tolvaptan-like) **vasopressin receptor antagonist analog** lacking any published or bioassayed MAO-B activity.

---

### 2. Target Engagement Realism vs. Confirmed Off-Target Pharmacology
* **Docking artifact risk (`-12.29 kcal/mol`, `md_verdict: null`):** No experimental MAO-B assay data exist for `CHEMBL118660`, and no MD stability metrics (`md_rmsd_mean_A: null`) have been generated. The MAO-B bipartite/entrance cavity (`TYR398`, `TYR435`, `CYS172`) is strongly hydrophobic and routinely awards inflated docking scores (`-11` to `-13 kcal/mol`) to rigid, neutral, polyaromatic bis-amides (`MW 390.9`, `XLogP 4.8` / `ALogP 5.19`, `3` rotatable bonds, `28` heavy atoms) via nonspecific lipophilic/pi-stacking contacts rather than productive catalytic positioning near the FAD cofactor.
* **Confirmed sub-micromolar off-target activity:**
  * **Rat AVPR2 (`Q00788`):** `IC50 = 0.42 uM` (`420 nM`, `AID 217680`, `[3H]-AVP` displacement in rat kidney).
  * **Rat AVPR1A (`P30560`):** `IC50 = 1.6 uM` (`1600 nM`, `AID 217226`, `[3H]-AVP` displacement in rat liver).
  * Because human vs. rat GPCR orthologue shifts can tighten affinity further, AVPR2/AVPR1A antagonism is a **verified primary pharmacology**, whereas MAO-B inhibition remains purely speculative.

---

### 3. Oral `%F`, Unbound Plasma/Brain `Cmax` vs. `IC50` Realism
* **Missing oral-enabling solubilizing group:** In `PMID 8784453`, oral activity in the related tetrahydrobenzazepine series specifically relied on introducing an **ionizable alkylamino group** on the bicyclic ring. `CHEMBL118660` is a **neutral** unsubstituted tetrahydroquinoline bis-amide (`HBD = 1`, `HBA = 2`, `TPSA = 49.4 A^2`) with high lipophilicity (`XLogP 4.8`, `ALogP 5.19`) and high aromaticity (`Complexity 561`).
* **Solubility & first-pass liabilities:** Neutral high-logP bis-amides suffer poor aqueous dissolution and high hepatic extraction (CYP oxidation of the tetrahydroquinoline ring and ortho-chlorobenzamide, plus anilide hydrolysis), predicting low/erratic unformulated oral `%F`.
* **Unbound exposure mismatch:** At `XLogP 4.8` / `ALogP 5.19` for a neutral compound, plasma protein binding (`PPB > 98-99%`, `fu,p ~ 0.005-0.02`) and nonspecific brain tissue binding (`fu,brain < 0.01`) heavily restrict free drug. Even optimistic total plasma `Cmax` (`1-3 uM`) yields unbound plasma/brain `Cmax,u` of only `~5-60 nM`. Achieving >70-80% reversible MAO-B occupancy in brain would require an unproven `IC50 <= 10-30 nM`, while systemic/renal exposure risks encroaching on `AVPR2` (`420 nM`) and `AVPR1A` (`1.6 uM`).

---

### 4. Chronic vs. Pulse Regimen Safety (BBB, DILI, hERG, Primary Pharmacology)
* **Chronic daily dosing required (pulse infeasible):** `CHEMBL118660` lacks an irreversible MAO-B warhead (e.g., propargylamine or cyclopropylamine). Reversible MAO-B inhibition requires continuous chronic dosing (`Ctrough,u >= IC50`) rather than pulse/intermittent dosing.
* **BBB & CNS exposure:** `TPSA = 49.4 A^2` and `HBD = 1` permit passive BBB permeation, but high lipophilicity (`ALogP 5.19`) drives high nonspecific brain tissue binding and potential P-gp efflux, limiting free CNS target engagement.
* **DILI & reactive metabolite hazard:** Chronic administration of a lipophilic (`XLogP 4.8`) vaptan-like benzamide/anilide scaffold raises two distinct DILI flags: (1) class-level idiosyncratic hepatotoxicity seen in chronic vaptan benzazepine/benzanilide therapy, and (2) potential metabolic anilide cleavage liberating a 4-aminobenzoyl-tetrahydroquinoline aniline derivative susceptible to CYP bioactivation.
* **hERG & on-target/off-target risks:** Absence of a basic tertiary amine reduces classical hERG cation-pi affinity compared with basic CNS ligands, though `ALogP 5.19` still warrants hERG profiling (`>10 uM` target margin). Clinically, off-target **AVPR2 antagonism** causes aquaresis, polyuria, nocturia, volume depletion, and **hypernatremia**—particularly hazardous in elderly/aging populations—while any unverified cross-reactivity with **MAO-A** risks tyramine pressor ("cheese effect") and serotonergic toxicity.

---

### 5. CAS, Clinical Status, and Vendor Access
* **CAS & Clinical Trials:** No CAS RN is indexed in PubChem (`pubchem_cas: []`), and `ClinicalTrials.gov` shows `0` trials (`phase: Catalog`).
* **Commercial procurement:** Catalog availability is confirmed via PubChem Substance xrefs, including **ChemBridge (`7981175`, `SID 3691738`)** and **Molport (`MolPort-002-297-878`, `SID 89340810`)**, as well as ChemSpider (`2253380`), BindingDB (`BDBM50052935`), and ChEMBL (`CHEMBL118660`). If pursued at all, purchase catalog stock (with LC-MS/NMR purity QC) for direct biochemical counter-screening rather than burning GPU MD hours first.

---

### 6. Gate Criteria if Re-Evaluated
1. **MAO-B enzymatic `IC50 <= 50 nM`** and **MAO-A/MAO-B selectivity `> 100x`**.
2. **Human AVPR2 & AVPR1A functional counter-screen** demonstrating `> 50-100x` margin over unbound MAO-B `IC50`.
3. **Human hepatocyte CLint, kinetic solubility (`>= 20 uM` at pH 7.4), and hERG (`IC50 > 10 uM`)** before committing to MD or in vivo PK.