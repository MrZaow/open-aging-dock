<!-- task_key=red_team_audit:15pgdh_CHEMBL4435844 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: `15pgdh_CHEMBL4435844`

**Verdict:** `DOWNGRADE_RISK` (Challenge to `prior_verdict = PROMISING_NOVEL`)  
**Compound:** `CHEMBL4435844` (`CID 155511477`, InChIKey `HQTNGNNCVJXQRC-UHFFFAOYSA-N`)  
**IUPAC:** `7-[2-(3,4-dihydro-1H-isoquinolin-2-yl)ethoxy]-3,4-dimethylchromen-2-one`  
**Formula / Properties:** `C22H23NO3`, MW `349.43`, ALogP `3.85` (XLogP `3.7`), TPSA `42.68 Å²` (PubChem `38.8 Å²`), HBD `0`, HBA `4`, RTB `4`, Aromatic Rings `3`, QED `0.67`, Ro5 violations `0`

---

## 1. Critique of `prior_reason` & Binding-Site Realism (`NAD302_A` Trap)
- **Cofactor-pocket competition:** The `-10.518 kcal/mol` consensus score and `1.692 Å` MD RMSD were generated on **`NAD302_A`**, the **NAD⁺ cofactor-binding site** of 15-PGDH (cf. PDB `2GDZ`), rather than the substrate/ternary inhibitor pocket occupied by validated 15-PGDH inhibitors such as **SW033291** (`Ki ≈ 0.1 nM`, stabilizes 15-PGDH in the presence of NAD⁺/NADH via Ser138, Tyr151, Gln148, Phe185) and clinical candidate **MF-300** (reversibly occupies the PGE₂ site).
- **Massive Cheng–Prusoff shift & SDR promiscuity:** Intracellular NAD⁺/NADH concentrations (~0.3–1 mM total) will severely outcompete a non-covalent ligand docked into `NAD302_A`, collapsing cellular potency unless true sub-nanomolar affinity is achieved—which is unsubstantiated (`0` experimental 15-PGDH assays). Moreover, targeting the conserved Rossmann-fold NAD⁺ pocket introduces broad off-target liability across short-chain dehydrogenases/reductases (SDRs).
- **Premature GPU spend:** Running additional GPU MD on a cofactor-displacing `NAD302_A` pose is not justified without first verifying whether the ligand binds the ternary (`NAD⁺`-bound) PGE₂ pocket or inhibits recombinant 15-PGDH biochemically.

---

## 2. PubMed Novelty & Hidden Scaffold Polypharmacology
- **15-PGDH novelty vs. chemical novelty:** `pubmed_novelty = []` and `clinical_trials_count = 0` confirm no prior association with 15-PGDH (`HPGD`). However, `CHEMBL4435844` is **not** a "clean" uncharacterized screening hit: it originates from **PMID: 30384046** (*Eur. J. Med. Chem.* 2019, DOI `10.1016/j.ejmech.2018.10.043`, ChEMBL doc `CHEMBL4325869`) as part of a **1,2,3,4-tetrahydroisoquinoline / 7-hydroxy-2H-chromen-2-one P-gp (ABCB1) modulator series**.
- **Sparse ChEMBL masking severe analog off-targets:** `CHEMBL4435844` itself only has 2 ChEMBL `nM` records (`ABCB1` `IC50 = 15,000 nM`, `pChEMBL = 4.82`; `MRP1` `IC50 > 100,000 nM`). However, ChEMBL structural analogs (`77–90%` Tanimoto similarity) reveal potent, multi-target CNS/efflux pharmacology across this exact chemotype:
  - **Monoamine oxidases & cholinesterases (`CHEMBL4425129`):** `CHEMBL4522235` (90.2% sim) inhibits **MAO-B (`IC50 = 298 nM`)**, **BChE (`950 nM`)**, **AChE (`1,220 nM`)**, and **MAO-A (`2,680 nM`)**; `CHEMBL4562275` (88.5% sim) inhibits **MAO-B (`612 nM`)**, **AChE (`1,150 nM`)**, **MAO-A (`2,240 nM`)**, and **BChE (`2,610 nM`)**.
  - **Nanomolar ABCB1 inhibition (`CHEMBL4325869`):** `CHEMBL4436042` (`380 nM`), `CHEMBL4514827` (`550 nM`), `CHEMBL4474386` (`910 nM`), and `CHEMBL4574355` (`2,700 nM`).

---

## 3. PK, Oral `%F`, and Unbound `Cmax,u` vs. `IC50` Realism
- **Absorption vs. metabolic softness:** Low MW (`349.43`), `0` HBD, and TPSA `38.8–42.7 Å²` favor passive permeability, but three soft spots undermine oral `%F` and half-life: (1) CYP O-dealkylation of the `7-O-CH₂CH₂-N` aryl ether, (2) N-dealkylation / oxidative metabolism of the `1,2,3,4-tetrahydroisoquinoline` ring (risking dihydroisoquinolinium/iminium intermediates), and (3) coumarin CYP oxidation / lactone hydrolysis.
- **Unbound exposure gap:** With `ALogP 3.85`, 3 aromatic rings, and a basic tertiary amine, high plasma protein binding (`fu,p` typically `~0.01–0.05`) is expected. Unbound plasma `Cmax,u` from feasible oral dosing (`~10–250 nM`) is unlikely to engage 15-PGDH against millimolar intracellular NAD⁺/NADH, while gut-lumen concentrations after oral dosing will exceed the `15 µM` `ABCB1` IC₅₀ and risk intestinal P-gp drug–drug interactions.

---

## 4. Safety Liabilities (hERG, DILI, BBB, and Chronic vs. Pulse 15-PGDH Pharmacology)
- **hERG / QTc prolongation (HIGH risk):** A basic tertiary amine (tetrahydroisoquinoline) tethered via a 2-carbon oxy-linker to a planar lipophilic aromatic core (`3,4-dimethylcoumarin`, `ALogP 3.85`, `HBD 0`) matches the canonical hERG channel blocker pharmacophore.
- **BBB penetration & CNS toxicity (HIGH risk):** `MW 349.4`, `TPSA ≤ 42.7 Å²`, `HBD 0`, `XLogP 3.7`, and only weak P-gp liability predict high brain penetration—amplifying the risk of central **MAO-B / MAO-A / AChE / BChE** off-target toxicity (cholinergic excess, serotonin/tyramine interactions) for a target (`15-PGDH`) intended for peripheral tissue/muscle regeneration.
- **DILI:** C3,4-dimethyl substitution blocks classic coumarin 3,4-epoxidation, but CYP-mediated 7-O-dealkylation, benzylic methyl oxidation, and tetrahydroisoquinoline bioactivation still warrant hepatotoxicity/reactive-metabolite caution under chronic dosing.
- **On-target 15-PGDH safety (Chronic vs. Pulse):** Sustained systemic 15-PGDH inhibition elevates PGE₂ chronically, which promotes tumor cell proliferation, EMT, and Kras-driven GI/colorectal/pancreatic/lung lesion progression. Clinical precedent (**MF-300** Phase 1 SAD/MAD; preclinical alternate-day/pulse regimens) favors **intermittent/pulse dosing** and peripheral restriction rather than chronic CNS-penetrant exposure.

---

## 5. CAS / Commercial Vendor Access
- Despite `"phase": "Catalog"` metadata, **`pubchem_cas = []`**, PubChem `Chemical Vendors` returned **404 (`PUGVIEW.NotFound`)**, ChEMBL has no `pref_name`, UniChem timed out, and web search for `HQTNGNNCVJXQRC-UHFFFAOYSA-N` found no indexed commercial catalog stock. This is an academic literature compound (`PMID: 30384046`) requiring custom synthesis or direct supplier confirmation rather than off-the-shelf procurement.

---

## 6. Recommended Gating Actions (Before Any Further GPU MD)
1. **Halt additional MD on `NAD302_A`:** Re-dock against ternary 15-PGDH (`NAD⁺` present, e.g., PDB `9PFL`/`9PFM` or `2GDZ` + substrate pocket) to test whether plausible PGE₂-site binding exists.
2. **Mandatory Wet-Lab Counter-Screens (if pursued):** Recombinant human 15-PGDH biochemical IC₅₀ (± high NAD⁺ challenge), **hERG** patch clamp, **MAO-A/B** & **AChE/BChE** panel, **microsomal stability / CYP2A6–3A4**, and **MDCK-MDR1** efflux/DDI check.