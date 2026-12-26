<!-- task_key=red_team_audit:nlrp3_CHEMBL4436056 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Tier 4 Red-Team Audit: `nlrp3_CHEMBL4436056`

### 1. Executive Verdict: `DOWNGRADE_RISK`
Do **not** allocate additional GPU MD compute to `CHEMBL4436056` under the current `PROMISING_NOVEL` / `Catalog` designation. The `prior_reason` relies on three unsupported or refuted premises—commercial catalog availability, core scaffold novelty, and clean pharmacological selectivity—while docking (`-9.639 kcal/mol`) and MD (`md_rmsd_mean_A = 1.306 Å`) were performed on a molecule with an **unspecified chiral center** (`chirality: -1`, InChIKey `POCTUQSAEGYQQP-UHFFFAOYSA-N`) and **zero experimental NLRP3 data**.

---

### 2. Audit of `prior_reason` Claims vs. Verified Evidence

| Claim in `prior_reason` / Metadata | Red-Team Finding | Verified Evidence |
| :--- | :--- | :--- |
| **`phase: "Catalog"`** | **Refuted (no vendor/CAS)** | PubChem CID `155511578` has **0 CAS numbers** (`pubchem_cas: []`), **0 Chemical Vendors**, and **0 Patents** sections in PUG View. Its sole synonym is `CHEMBL4436056`. Accessing material requires bespoke multistep synthesis (oxazolone ring-opening, hydrazine cyclocondensation, nitrile hydrolysis per PMID `30996769`). |
| **"novel tetrahydroindazolone core"** | **Refuted (known scaffold)** | The `6,6-dimethyl-4-oxo-5,7-dihydroindazol-1-yl` + `p-benzamide` motif is the canonical pharmacophore of **SNX-2112 (`CHEMBL560895`)**, an established Hsp90 N-terminal ATP-site inhibitor, and was published in 2019 as an anti-HIV scaffold (`CHEMBL4316641`, PMID `30996769`, DOI `10.1021/acsmedchemlett.8b00511`). |
| **"clean, non-toxic"** | **Unverified & confounded** | While acute MT4 cell viability shows `CC50 = 118,700.0 nM` (`CHEMBL4321560`, AID `1525069`), the compound is **biologically active against HIV-1** in MT4 cells (`EC50 = 2,770.0 nM`, `pChEMBL = 5.56`, `CHEMBL4321559`, AID `1525068`) with time-of-addition blockade at late reverse transcription (`CHEMBL4321564`–`CHEMBL4321567`). Note also a source inconsistency: `CHEMBL4321561` / PMID `30996769` cite `Ratio CC50/EC50 = 68.0`, whereas `118,700 / 2,770 = 42.85`. |
| **"NLRP3 STABLE_BINDER"** | **Purely computational** | **0 PubMed hits** linking `CHEMBL4436056` or PMID `30996769` to NLRP3 (`pubmed_novelty: []`). Computational stability (`-9.639 kcal/mol`, `1.306 Å` RMSD) on an **unresolved racemate** (`chirality: -1`) does not establish NLRP3 NACHT binding or cellular IL-1β/pyroptosis inhibition. |

---

### 3. PubMed Novelty & Literature Check
- **Literature footprint**: Only **1** source publication exists (PMID `30996769`, *ACS Med Chem Lett* 2019, `CHEMBL4316641`), plus 3 close ChEMBL structural analogs (`CHEMBL4515537`, `CHEMBL4596524`, `CHEMBL4449873`) evaluated solely for HIV-1 inhibition.
- **NLRP3 novelty**: No published NLRP3 biochemical, structural, or cellular inflammasome data exist for `CHEMBL4436056` (`0` hits in PubMed; `0` clinical trials).

---

### 4. Oral %F, Unbound Plasma Cmax vs. IC50 Realism, & BBB Assessment
- **Physicochemical properties (PubChem CID `155511578` / ChEMBL)**: `C25H26N4O3`, MW `430.51`, `XLogP = 2.9` (`alogp = 3.62`), `TPSA = 107.08 Å²`, `HBD = 2`, `HBA = 4` (PubChem) / `5` (ChEMBL), `RotB = 5`, `QED = 0.64`, `0` Ro5 violations.
- **Oral %F & unbound Cmax vs. IC50**: No experimental PK (%F, hepatic clearance, plasma protein binding, or solubility) exists (`pubmed_pk_safety: []`). The two amide moieties (primary benzamide + secondary `1-benzamidoethyl`) and ketone present hydrolytic/CYP metabolic liabilities. Because no NLRP3 `IC50` has been measured—and the only cellular potency on record is micromolar (`HIV EC50 = 2.77 μM`)—achieving free unbound plasma `Cmax` sustainably above `IC50` via oral dosing is speculative.
- **BBB permeability**: `TPSA = 107.08 Å²` (> `90 Å²`) combined with `HBD = 2` and MW `430.51` predicts **low passive CNS penetration and P-gp efflux risk**, making this chemotype unsuitable as-is for CNS/neuroinflammatory NLRP3 indications without empirical brain-to-plasma (`Kp,uu`) data.

---

### 5. Safety: Chronic vs. Pulse Regimen (DILI, hERG, Off-Target & On-Target Risks)
- **Zero safety profiling**: No hERG, DILI, CYP inhibition, Ames, or in vivo tolerability data exist in PubMed, ChEMBL, or PubChem.
- **Hsp90 & host-factor off-target liability**: Because the `6,6-dimethyl-4-oxo-tetrahydroindazol-1-yl` benzamide core mirrors `SNX-2112` (`CHEMBL560895`), chronic dosing poses a serious risk of **Hsp90 chaperone inhibition** (associated clinically with ocular, GI, and hepatotoxicity/DILI) unless explicitly counter-screened out.
- **Chronic vs. pulse regimen**: Continuous chronic NLRP3 blockade carries on-target immunosuppression risks (impaired innate defense against bacterial/fungal pathogens). Given uncharacterized hERG/DILI and potential Hsp90/host-factor off-target activity at micromolar exposures, **chronic daily dosing cannot be justified**; any exploratory follow-up would favor peripheral, pulse/intermittent dosing only after selectivity is proven.

---

### 6. Required Gatekeeping Before Any Further Compute or Advancement
1. **Halt further GPU MD** on the undefined racemic SMILES (`chirality: -1`).
2. **Wet-lab counter-screen & target validation (only if custom-synthesized)**:
   - Measure direct NLRP3 NACHT ATPase/binding and cellular IL-1β/pyroptosis `IC50` on separated enantiomers `(R)` vs `(S)`.
   - Run an **Hsp90α/β binding counter-screen** alongside `SNX-2112` (`CHEMBL560895`) and a **hERG / HepG2 DILI / microsome stability** panel before considering any in vivo work.