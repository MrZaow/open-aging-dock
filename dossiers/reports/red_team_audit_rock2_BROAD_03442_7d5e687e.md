<!-- task_key=red_team_audit:rock2_BROAD_03442 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Tier 4 Red-Team Audit: Piketoprofen (`BROAD_03442`) for ROCK2

**Verdict:** `DOWNGRADE_RISK` (Challenging `prior_verdict: UNCERTAIN_NEEDS_DATA`)  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (for chronic daily oral systemic use without amide-stability & COX counter-screening)

---

### 1. Executive Critique of `prior_verdict` & `prior_reason`
While the prior computational signal is strong (`-9.89 kcal/mol` consensus docking, `STABLE_BINDER` MD with `0.816 Å` mean RMSD, Tanimoto `0.2361`), spending additional GPU MD compute on piketoprofen is **not justified**. The prior assessment underweights a decisive translational flaw: **piketoprofen (`CAS 60576-13-8`, `CID 68801`, `CHEMBL2106966`) is a topical-only ketoprofen amide (`Calmatel` 1.8% cream/gel/aerosol)** with **zero human oral PK data**, high vulnerability to **first-pass amide hydrolysis into systemic ketoprofen**, and **documented photoallergic/contact dermatitis liabilities** dominating its sparse clinical literature.

---

### 2. PubMed Novelty & ChEMBL Bioactivity Audit
- **PubMed Novelty (`0` ROCK2 hits):** A direct Entrez PubMed query for `"piketoprofen"` returns only **8 total publications** and **0 hits** connecting piketoprofen to ROCK2, ROCK1, Rho-kinase, or aging/longevity.
- **ChEMBL Bioactivity (`CHEMBL2106966`):** Contains only **7 assay records** (SARS-CoV-2 / Replicase polyprotein 1ab inhibition ≤13.52%; HDAC6 inhibition 3.29% and 39.14%). There are **0 experimental ROCK2/ROCK1 IC50/Ki assays** and no verified ChEMBL COX IC50 entries (activity is inferred from its ketoprofen NSAID scaffold).
- **Structural Caveat:** The `2-methylpyridin-4-yl` amide moiety likely drives hinge-region hydrogen bonding in ROCK2 docking/MD, while the benzophenone core mimics hydrophobic kinase subpockets—warranting biochemical verification only if systemic safety/PK hurdles could be solved.

---

### 3. Oral Bioavailability, First-Pass Metabolism & PK/Dose Realism
- **Topical-Only Clinical Formulation:** Unlike parent ketoprofen, piketoprofen is approved and formulated strictly for **topical dermal administration** (`Calmatel` 1.8%) to maximize local soft-tissue levels while keeping systemic plasma exposure minimal.
- **Missing Oral %F and Unbound Cmax:** There are **0 registered clinical trials** (`clinical_trials_count: 0`) and **0 human oral PK studies** in PubMed (the sole PK paper, `PMID:3487466`, examines percutaneous absorption in rabbits). Consequently, human oral `%F`, oral `Cmax`, and unbound plasma concentration vs. predicted ROCK2 affinity **cannot be benchmarked** and remain completely uncharacterized.
- **First-Pass Amide Hydrolysis Risk:** Chemically, piketoprofen (`Cc1ccnc(NC(=O)[C@H](C)c2cccc(C(=O)c3ccccc3)c2)c1`, MW `344.4`, `XLogP 4.2`, 5 rotatable bonds) is the 4-picolineamide derivative/prodrug of ketoprofen. Oral dosing introduces high risk of gut/hepatic amidase cleavage, liberating systemic **ketoprofen** (known ~99% plasma protein binding, t½ ~2–4 h) and **2-methylpyridin-4-amine**, undermining intact parent exposure while triggering systemic NSAID toxicity. High lipophilicity (`XLogP 4.2`) also predicts low aqueous solubility and high plasma protein binding, narrowing any achievable unbound `Cmax` for ROCK2.

---

### 4. Regimen & Safety Fit (`REJECTED_CLINICAL_SAFETY` for Chronic Oral Use)
- **Photoallergy & Contact Sensitization (Major Confirmed Signal):** Five of the eight PubMed papers for piketoprofen are dermatological toxicity reports documenting allergic contact dermatitis (`PMID:7774201`, `PMID:15725293`) and UVA-driven photoallergic/photocontact dermatitis (`PMID:11016682`, `PMID:15552721`, `PMID:18186752` including consort photocontact dermatitis) linked to its benzophenone photophore.
- **On-Target / Class Pharmacology (COX-1/COX-2):** Chronic systemic exposure—especially via ketoprofen release—carries classic non-selective NSAID risks (gastrointestinal ulceration/bleeding, acute/chronic nephrotoxicity, cardiovascular events), disqualifying it as a `CHRONIC_DAILY_CANDIDATE` for aging.
- **Uncharacterized Systemic Toxicities (DILI / hERG / BBB):** Because clinical use is topical, systemic DILI and hERG/QT liabilities are uncharacterized in humans (GHS hazard classifications for neat powder include skin/eye irritation H315/H319/H320; systemic NSAIDs carry rare idiosyncratic DILI risk). Lipophilicity (`XLogP 4.2`, MW `344.4`) permits passive BBB permeation, raising CNS COX/off-target uncertainty if dosed systemically.

---

### 5. Lab Access & Recommended Gate Before Any Further Compute
- **CAS & Availability:** `CAS 60576-13-8` is commercially available as a research reference compound via MedChemExpress (`HY-108297`), TargetMol, and QuantiMol (and topically OTC/Rx in Europe as `Calmatel`, **not** as an oral generic).
- **Recommendation:** Halt further GPU MD compute (`DOWNGRADE_RISK`). Only reconsider piketoprofen as a non-oral/chemical probe scaffold if cheap wet-lab counter-screens first confirm: (1) direct `ROCK2` biochemical `IC50` < 1 µM with `ROCK1`/kinome selectivity, (2) minimal `COX-1`/`COX-2` inhibition, and (3) resistance to human liver S9/hepatocyte amidase hydrolysis.