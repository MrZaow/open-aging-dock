<!-- task_key=red_team_audit:nnmt_CHEMBL36962 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `nnmt_CHEMBL36962`

### 1. Challenge to `prior_verdict` (`PROMISING_NOVEL`) & Novelty Claims
The prior verdict relies on two automated database blind spots (`chembl_total_nM_records: 0`, `pubmed_novelty: []`) that do **not** reflect biological novelty or target cleanliness:
- **Hidden Published Literature (`CHEMBL1130455`):** `CHEMBL36962` (CID `44284966`, InChIKey `DYKVUGYTSFVGRF-UHFFFAOYSA-N`, `2-(8-chloro-1,2,3,4-tetrahydroquinolin-6-yl)acetic acid`) is not an uncharacterized fragment. It was published by Yamanouchi Pharmaceutical Co. in Kohno et al., *"Synthesis and antirheumatic activity of novel tetrahydro-6-quinolineacetic acid derivatives"*, *Bioorg. Med. Chem. Lett.* 7(12):1519–1524 (1997), DOI `10.1016/S0960-894X(97)00262-X` (23 citations in OpenAlex). ChEMBL lists `pubmed_id: null` for this 1997 BMCL record, causing naive PubMed queries to miss it.
- **Missed In Vivo Bioactivity (4 ChEMBL Records):** Because the pipeline queried only `nM` records, it missed 4 whole-animal rodent assays in ChEMBL:
  - `CHEMBL720148` (*Mus musculus*): `1.44` inhibitory-rate ratio on vascular permeability (`100 mg/kg PO` vs. **diclofenac-Na** `CHEMBL1034` at `25 mg/kg PO`).
  - `CHEMBL787339`, `CHEMBL878808`, `CHEMBL787338` (*Rattus norvegicus*): `27.0%`, `20.0%`, and `55.0%` inhibition of adjuvant arthritis at `10`, `50`, and `100 mg/kg`, respectively.
- **False "0 off-targets" Claim:** Zero `nM` records means **zero biochemical target profiling**, not zero off-targets. As an arylacetic acid anti-inflammatory compound benchmarked directly against diclofenac, **COX-1/COX-2 (PTGS1/PTGS2)** and prostanoid/DMARD pathways are major unscreened off-target liabilities.
- **Docking & Ionization Artifact Risk (`-8.695 kcal/mol`, `LE ~ 0.58`):** In NNMT crystal structures (e.g., PDB `6CHH`, `7NBM`), `Tyr204` floors the hydrophobic nicotinamide Pocket C while `Asp197` and `Asp167` form key acidic/H-bond anchors near the catalytic center. At physiological pH 7.4, `CHEMBL36962` exists predominantly as an anionic carboxylate (`-CH2COO-`) with a weakly basic `8-chloro` anilinic NH. Docking an anionic carboxylate against `Asp167`/`Asp197` risks electrostatic repulsion or an artifactual neutral-acid protonation state (`O=C(O)...`) rather than authentic productive binding.

---

### 2. PK, Oral `%F`, and Unbound Plasma $C_{\max}$ vs. $IC_{50}$ Realism
- **Physicochemical Profile:** `MW 225.67`, `XLogP 2.4` (`alogp 2.33`), `TPSA 49.33 Å²`, `HBD 2`, `HBA 2`, `2` rotatable bonds (`Ro3` pass, `QED 0.81`).
- **Oral Exposure vs. Free Concentration:** Oral vascular-permeability activity at `100 mg/kg PO` (`CHEMBL720148`) indicates oral absorption occurs in mice, consistent with small arylacetic acids. However, **quantitative `%F`, clearance, and plasma protein binding (PPB) are unmeasured**. Small lipophilic carboxylic acids typically exhibit high albumin binding (>95–99%, low $f_u$). With no experimentally verified NNMT $IC_{50}$ (and known neutral/cationic NNMT benchmarks such as `JBSNF-000088` requiring `IC50 ~ 1.8 µM` with high solubility `>200 µM` and low efflux), achieving sustained unbound $C_{\max} > IC_{50}$ without suprapharmacological dosing is unproven.
- **BBB Penetration:** As an ionized arylacetic acid at pH 7.4 (`TPSA 49.3 Å²`), passive CNS/BBB penetration is expected to be low ($K_{p,uu} \ll 1$), which is acceptable if peripheral (liver/adipose) NNMT is targeted, though OAT/MRP active transport is uncharacterized.

---

### 3. Chronic vs. Pulse Regimen Safety
- **DILI & Reactive Metabolite Alert (High Concern for Chronic Use):** Arylacetic acids (`Ar-CH2-COOH`) carry a well-established structural liability for **UGT-mediated acyl-glucuronidation** and covalent protein adduct formation (idiosyncratic DILI, analogous to diclofenac/ibufenac-class NSAIDs). Additionally, the `8-chloro-1,2,3,4-tetrahydroquinoline` aniline core can undergo CYP bioactivation. If COX-1/2 inhibition is present, chronic dosing adds GI ulceration and renal toxicity risks. Pulse dosing mitigates peak accumulation somewhat, but acyl-glucuronide haptenization remains a chronic-use barrier.
- **hERG:** Expected low risk given low `MW` (`225.7`), moderate `XLogP` (`2.4`), and absence of a basic tertiary amine, though unassayed.
- **On-Target NNMT Pharmacology:** Preclinical NNMT inhibition raises $\text{NAD}^+$ and reduces hepatic steatosis, but chronic systemic inhibition perturbs SAM/SAH methylation flux, homocysteine kinetics, and renal/hepatic xenobiotic N-methylation, with **0 clinical trials** (`clinical_trials_count: 0`) validating long-term human safety.

---

### 4. CAS & Vendor Access
- `pubchem_cas` is empty (`[]`), and UniChem resolves `DYKVUGYTSFVGRF-UHFFFAOYSA-N` **only** to `CHEMBL36962` (`src_id: 1`) and PubChem CID `44284966` (`src_id: 22`)—**zero commercial catalog vendors** are linked. Despite `phase: "Catalog"`, off-the-shelf procurement is unverified and likely requires custom synthesis.

---

### 5. Recommendation Before GPU MD
**Downgrade (`DOWNGRADE_RISK`)** and withhold GPU MD compute until:
1. Binding-site protonation/ionization (`-COO-` vs. `Asp167`/`Asp197`) is audited;
2. Biochemical **NNMT $IC_{50}$** and **COX-1/COX-2** + **methyltransferase** counter-screens are run (or commercial synthesis/analog availability is confirmed).