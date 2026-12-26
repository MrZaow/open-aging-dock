# Primary Scientific Audit: Lasmiditan (`BROAD_02458`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Verdict & Regimen Classification
- **Overall Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen & Safety Fit:** `INTERMITTENT_PULSE_ONLY` (not a `CHRONIC_DAILY_CANDIDATE` due to acute CNS depression/8-hour driving impairment, medication overuse headache, and DEA Schedule V controlled status; not `REJECTED_CLINICAL_SAFETY` as it lacks cytotoxicity, hERG/QTc prolongation, severe DILI, or FDA boxed warnings).

---

## 2. Compound & Target Identity
- **Candidate:** Lasmiditan (`BROAD_02458`, `CHEMBL3039520`, PubChem CID `11610526`, CAS `439239-90-4`), MW `377.4`, XLogP `2.8`, QED `0.8311`, FDA-approved (`Phase: Launched`, formerly Reyvow).
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`; reference crystal structure PDB `2GDZ`). Inhibition of 15-PGDH restores PGE2 levels and rejuvenates aged muscle mass and strength (`PMID:33303683`).

---

## 3. PubMed Novelty & ChEMBL Pharmacology
- **PubMed Novelty:** **Novel for 15-PGDH.** Pre-fetched PubMed novelty queries returned `0` hits linking lasmiditan to `15-PGDH` / `HPGD`, and web/literature cross-checks confirm no biochemical or functional validation (`IC50`/`Ki`) against `CHEMBL1293255`.
- **Structural Novelty & Docking:** `max_tanimoto = 0.2208` relative to known 15-PGDH ligands, with strong consensus docking (`-9.752 kcal/mol`; `conf1 = -9.704`, `conf2 = -9.799 kcal/mol`, `17` contacts, `3` polar interactions). Docked poses engage substrate-pocket residues (`ALA146_A`, `ASN95_A`, `GLN147_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`, `LEU191_A`) of UniProt `P15428` (PDB `2GDZ`), notably including `GLN148`, which is essential for PGE2 positioning, alongside pocket-lining `LEU139` and `GLY184`. MD stability (`md_verdict: null`) has not yet been evaluated.
- **Primary Pharmacology & Off-Target Liability:** Lasmiditan is a high-affinity, brain-penetrant selective **5-HT1F** (`HTR1F`, `CHEMBL1805`, UniProt `P30939`) agonist with `Ki ≈ 2.0–2.21 nM` (`pKi ≈ 8.66–8.70`) and low-nanomolar functional `EC50`.

---

## 4. Human Oral Bioavailability, PK & Affinity Realism
- **Oral Absorption & Delivery:** Good human oral bioavailability (`%F ≈ 55–66%` absolute; `50–58%` by population PK), `Tmax ≈ 1.5–2.0 h` (median `1.8 h`), and `t1/2 ≈ 5.7 h` (`4–6 h`). It can be taken with or without food (high-fat meal increases `Cmax` by ~22%, clinically non-significant). Specialized liposomal/sublingual delivery is **not** required for oral absorption.
- **First-Pass Metabolism:** Extensive hepatic and extrahepatic **non-CYP** metabolism predominantly via **ketone reduction** (converting the piperidine-pyridine carbonyl into inactive *S*-M8) and piperidine oxidation (inactive M7/M18); CYP450, MAO-A/B, FMO3, and ADH/ALDH play minimal roles.
- **Clinical `Cmax` vs. Predicted Affinity:**
  - **100 mg oral:** mean total plasma `Cmax ≈ 132 ng/mL` (`~350 nM`).
  - **200 mg oral:** mean total plasma `Cmax ≈ 299 ng/mL` (`~792 nM`).
  - With `55–60%` human plasma protein binding (`fu ≈ 0.40–0.45`), **unbound plasma `Cmax` is `~140–158 nM` (100 mg) to `~317–356 nM` (200 mg)** (`~0.14–0.36 µM`).
  - While `-9.752 kcal/mol` nominally maps to mid-nanomolar binding if uncalibrated, docking scores lack experimental `IC50`/`Ki` confirmation. Crucially, clinical unbound `Cmax` (`140–356 nM`) exceeds lasmiditan's `5-HT1F` `Ki` (`2.0–2.21 nM`) by **60- to 170-fold**, guaranteeing potent CNS 5-HT1F agonism at any exposure capable of engaging micromolar/sub-micromolar off-targets.

---

## 5. Clinical Safety & Regimen Assessment
- **Completed Clinical Evidence:** Supported by extensive migraine trials (e.g., `NCT03247790`, `NCT03009162`, `NCT02233296`, `NCT03962738`, `NCT00883051`) and recent real-world/meta-analytic safety data (`PMID:42982941`, `PMID:42871016`, `PMID:42723270`).
- **Absence of Organ-Toxic Red Flags:** Unlike triptans, lasmiditan avoids `5-HT1B/1D`-mediated vasoconstriction (`PMID:42723270`). Thorough QT studies show **no clinically meaningful QTc/hERG prolongation**, clinical packages show **no prominent DILI/hepatotoxicity signal**, and the FDA label carries **no black-box warning**.
- **Limiting CNS & Regulatory Liabilities:** Carries FDA warnings for **CNS depression** (dizziness, somnolence, fatigue) with a strict **8-hour post-dose prohibition on driving or operating machinery**, **serotonin syndrome** risk (especially with SSRIs/SNRIs/TCAs/MAOIs), **medication overuse headache**, and **DEA Schedule V** controlled substance classification due to misuse/euphoria potential.
- **Fit:** Strictly **`INTERMITTENT_PULSE_ONLY`** (incompatible with chronic daily geroscience dosing). Even for pulse regimens, repurposing requires separating potential 15-PGDH inhibition from 2 nM 5-HT1F agonism.

---

## 6. Commercial, OTC & Research Access
- **CAS:** `439239-90-4` (free base; clinical tablets used hemisuccinate/succinate salt).
- **OTC / Generic Status:** **Not available OTC** and **no FDA-approved generic** exists; Eli Lilly discontinued commercial manufacturing of brand **Reyvow** for business reasons, and Schedule V status restricts clinical access.
- **Research Vendors:** Available for preclinical/enzymatic validation (`CHEMBL1293255` biochemical `IC50` assay vs. SW033291) from chemical suppliers including MedChemExpress and Cayman Chemical.

---

## 7. Recommended Next Steps
1. Run an in vitro human recombinant 15-PGDH (`P15428`) enzymatic inhibition assay (`IC50`/`Ki`) with NAD+ to determine whether lasmiditan inhibits 15-PGDH at sub-micromolar concentrations or if its carbonyl acts only as a weak decoy/reductase substrate.
2. Execute MD simulation (`100 ns+`) on the `2GDZ` docked complex (`GLN148_A`, `LEU139_A`, `GLY184_A`) to verify pocket stability before any analog optimization aimed at abolishing 5-HT1F (`CHEMBL1805`) activity.