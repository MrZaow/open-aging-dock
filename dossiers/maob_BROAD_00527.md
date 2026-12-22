# Primary Audit Dossier: AZD2461 (`maob_BROAD_00527`) vs. Monoamine Oxidase B (MAO-B)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` longevity regimens)*
- **Summary:** Despite strong consensus docking (`-11.644 kcal/mol`) and novelty against MAO-B (`CHEMBL2039`, `UniProt: P27338`), **AZD2461** (`CHEMBL4098253`, `CID: 44199317`) is a discontinued Phase 1 oncology **PARP1/2 inhibitor** (`IC50` ≈ `5 nM` PARP1, `2 nM` PARP2; `PMID:27550455`) with severe mechanism-based myelosuppression/DNA-repair toxicity liabilities, low oral bioavailability, and **ABCB1 (P-gp)/BCRP-mediated blood-brain barrier (BBB) efflux** (`PMID:30252484`) that prevents safe CNS MAO-B engagement.

---

## 2. Structural & Docking Assessment (MAO-B)
- **Target:** Human Monoamine Oxidase B (`CHEMBL2039`, `UniProt: P27338` / `AOFB_HUMAN`), mitochondrial outer-membrane flavoenzyme (`FAD600_A`).
- **Ligand:** AZD2461 (`BROAD_00527`), SMILES `COC1CCN(C(=O)c2cc(Cc3n[nH]c(=O)c4ccccc34)ccc2F)CC1`, MW `395.4 Da`, `XLogP = 2.6`, `4` rotatable bonds, `QED = 0.7371`.
- **Docking Pose:** Consensus score `-11.644 kcal/mol` (`conf1: -12.057 kcal/mol`, `conf2: -11.231 kcal/mol`), `14` total contacts (`4` polar) spanning key catalytic/entrance residues (`CYS172_A`, `FAD600_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`).
- **Structural Novelty:** `max_tanimoto = 0.1954` against known MAO-B ligands; `pubmed_novelty = 0` hits linking AZD2461 to MAO-B. No experimental MAO-B `IC50` or `Ki` is reported, and MD verification (`md_verdict`, `md_rmsd_mean_A`, `md_interaction_kcal`) has not yet been performed.

---

## 3. Pharmacology, Off-Target Dominance & Safety Liabilities
- **Potent Primary Oncology Pharmacology:** AZD2461 (`CHEMBL4098253`) was engineered by AstraZeneca as a next-generation olaparib analog with nanomolar potency against **PARP1 (`IC50` ≈ `5 nM`)** and **PARP2 (`IC50` ≈ `2 nM`)**, alongside weaker activity on **PARP3 (`IC50` ≈ `200 nM`)** (`PMID:27550455`; PET binding characterization in `PMID:32342268`).
- **Non-Translatable Bone Marrow Sparing (`PMID:27550455`):** Although AZD2461 showed lower chemotherapy-induced myelosuppression than olaparib in mice, O'Connor et al. (`PMID:27550455`) demonstrated this protection was a **species-specific murine artifact** driven by high PARP3 expression in mouse bone marrow; **human and rat bone marrow express low PARP3**, and the bone-marrow-sparing advantage failed to translate to rats. Consequently, AZD2461 retains the core **PARP1/2 inhibition and DNA-repair blockade risks** (cytopenias/myelosuppression, clastogenicity, and genotoxicity) that preclude chronic or intermittent non-oncology longevity dosing.

---

## 4. Human PK, Oral Bioavailability (%F), Cmax & BBB Penetration
- **Clinical Trial Status (`NCT01247168`):** Evaluated in a single Phase 1 open-label dose-escalation monotherapy trial in advanced refractory solid tumors (`NCT01247168`, `COMPLETED`, `n = 75` actual enrollment, `hasResults: False`). Development was not advanced to Phase 2/3, and **human `%F`, `Cmax`, MTD, and clinical AE tables were never publicly released**.
- **Low Oral Bioavailability & Brain Efflux (`PMID:30252484`):** In vivo preclinical PK profiling demonstrated that despite good membrane permeability, AZD2461 suffers from **low oral bioavailability** and is a substrate for **P-gp (ABCB1)** and **BCRP (ABCG2)**. Crucially, **ABCB1 actively restricts AZD2461 brain penetration in vivo** (`PMID:30252484`), halting its CNS development for glioblastoma.
- **Exposure-Safety Mismatch:** Any systemic exposure sufficient to overcome P-gp efflux and reach CNS MAO-B (`UniProt: P27338`) would saturate peripheral PARP1/2 (`IC50 = 2–5 nM`), causing unacceptable systemic DNA-damage toxicity long before achieving central MAO-B target engagement.

---

## 5. Chemical Identifiers & Commercial Status
- **CAS Numbers:** `1174043-16-3`, `1342899-73-3` (PubChem `CID: 44199317`).
- **Availability:** Discontinued investigational oncology candidate; available strictly as a preclinical research reagent (not approved, not OTC). Safe, CNS-penetrant clinical MAO-B inhibitors already exist, leaving no therapeutic window for repurposing AZD2461.