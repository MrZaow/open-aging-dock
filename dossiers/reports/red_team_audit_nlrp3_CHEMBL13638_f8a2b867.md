<!-- task_key=red_team_audit:nlrp3_CHEMBL13638 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

### Executive Red-Team Assessment: `nlrp3_CHEMBL13638`

**Verdict: `DOWNGRADE_RISK`** (Challenge to `prior_verdict: PROMISING_NOVEL`).  
While `CHEMBL13638` (PubChem CID `11036845`, InChIKey `QNTKYCSCAPMCNS-UHFFFAOYSA-N`) is genuinely novel against NLRP3, **additional GPU MD compute should be halted** until stereochemical ambiguity, commercial unavailability, and severe bis-urea PK/solubility liabilities are addressed.

---

### 1. Novelty & Prior Literature Audit
- **True NLRP3 Novelty:** Pre-fetched `pubmed_novelty` and `clinical_trials_count` are `0`, and EuropePMC returns `0` hits for `CHEMBL13638` or `QNTKYCSCAPMCNS-UHFFFAOYSA-N`.
- **Hidden Non-nM ChEMBL Activity:** Pre-fetched `chembl_total_nM_records = 0` misses a percentage-inhibition record in ChEMBL/PubChem (`CHEMBL1136731`, PMID `12646018`, Wu et al., *J. Med. Chem.* 2003, 46(7):1112–1115). `CHEMBL13638` was synthesized in a virtual-screening series of non-peptidic **Cyclophilin A (CyPA / Peptidyl-prolyl cis-trans isomerase A)** ligands, showing **22.0% inhibition** (logged with `"10 M"` in the ChEMBL/PubChem assay string, reflecting screening-concentration unit formatting in the legacy record).

---

### 2. Structural & Binding-Site Red Flags (Challenging `prior_reason`)
- **Undefined Stereochemistry (Critical MD Flaw):** The 1,3-disubstituted cyclohexane SMILES (`N#Cc1cccc(NC(=O)NC2CCCC(NC(=O)Nc3cccc(C#N)c3)C2)c1`) has **2 undefined atom stereocenters** (PubChem CID `11036845` metadata). *Cis* (*1R,3S* meso) and *trans* (*1R,3R*/*1S,3S*) diastereomers project the two 3-cyanophenylurea arms along completely different vectors. Docking (`-9.356 kcal/mol`) and MD (`md_rmsd_mean_A = 2.654 Å`) on an unspecified isomer cannot validate a concrete physical molecule, and `2.654 Å` RMSD indicates only moderate pose stability.
- **Absence of Canonical NACHT Anionic Anchor:** Direct NACHT-pocket NLRP3 inhibitors (e.g., MCC950-class diarylsulfonylureas; EuropePMC `NLRP3 AND Arg578 AND Glu629` = 19 refs including PMIDs `42515785`, `43042108`) rely on an acidic sulfonylurea/heterocycle to form a charge-assisted interaction near `Arg578` alongside `Glu629`/`Asp662`. `CHEMBL13638` is completely **neutral**, so relying on `-9.356 kcal/mol` docking without an anionic anchor risks a false-positive hydrophobic/H-bond pose.

---

### 3. Oral %F, Unbound $C_{\max,u}$ vs $\text{IC}_{50}$, and BBB Realism
- **Physicochemical Profile:** `C22H22N6O2`, MW `402.46`, `XLogP = 2.4` (PubChem) / `ALogP = 3.68` (ChEMBL), `HBD = 4`, `HBA = 4`, `RB = 4`, `QED = 0.62`, `Ro5 = 0`, **`TPSA = 129.84 Å²`** (PubChem `130 Å²`).
- **"Brick-Dust" Bis-Urea Solubility Risk:** Symmetrical *N,N'*-bis(arylurea)cyclohexanes form dense intermolecular `NH···O=C` crystal lattices, resulting in high melting points and very poor aqueous solubility. Combined with high polar surface area (`129.84 Å²`) and `4` H-bond donors (high desolvation penalty), **oral bioavailability (`%F`) is likely low and dissolution-limited**. Achieving free plasma $C_{\max,u}$ above an unverified cellular $\text{IC}_{50}$ (typically $\mu$M for unoptimized primary hits) is unrealistic without salt/amorphous formulation or structural solubilization.
- **BBB Exclusion:** With `TPSA = 129.84 Å²` and `HBD = 4`, `CHEMBL13638` falls well outside standard CNS penetration bounds, disqualifying it for CNS/neuroinflammatory aging indications without peripheral restriction.

---

### 4. Safety, Off-Target & Regimen Risks (Chronic vs Pulse)
- **Off-Target Space:** Similarity search in ChEMBL (>=60% Tanimoto) highlights analogs active on **CyPA** (`CHEMBL429034`, 61.7% sim, $\text{IC}_{50} = 9500\text{ nM}$) and **EIF2AK1/HRI kinase** (`CHEMBL4065441`, 62.7% sim, `8200 nM` unchecked), and symmetrical arylurea-cyclohexanes strongly overlap the classic **soluble epoxide hydrolase (sEH / EPHX2)** pharmacophore.
- **hERG / DILI:** Lack of a basic tertiary amine lowers classical hERG block risk (`ALogP 3.68`, neutral), though poorly soluble bis-arylureas and *meta*-benzonitrile motifs still warrant CYP/GSH reactive-metabolite and hepatotoxicity (DILI) screening.
- **On-Target Regimen:** Chronic systemic NLRP3 blockade suppresses IL-1$\beta$/IL-18 innate immunity and increases infection susceptibility; if any optimized derivative advances, **pulsed/intermittent dosing** would be safer than continuous chronic dosing in older adults.

---

### 5. CAS / Vendor Access (Contradicts `"phase": "Catalog"`)
- `pubchem_cas = []` (no CAS number).
- PubChem CID `11036845` PUG-View has **no `Chemical Vendors` section** and **no `Patents` section** (only synonym `CHEMBL13638`).
- UniChem lookup for `CHEMBL13638` returned `404 NOT FOUND` (no ZINC/Mcule/eMolecules catalog cross-links).
- **Conclusion:** Not commercially available off-the-shelf; requires custom synthesis from stereopure *cis*- or *trans*-1,3-diaminocyclohexane + 3-cyanophenyl isocyanate.

---

### Recommended Next Actions (Before Further Compute)
1. **Do not spend more MD compute** on the ambiguous stereochemistry parent `CHEMBL13638`.
2. If pursuing this vector, enumerate **explicit *cis* vs *trans* stereoisomers** and replace one urea/benzonitrile arm with a solubilizing or weakly acidic group (to lower `TPSA`/`HBD` and test `Arg578` engagement).
3. Any synthesized isomer requires **kinetic solubility, NLRP3 inflammasome (IL-1$\beta$ / caspase-1) potency, and sEH / CyPA / hERG / HepG2 DILI counter-screens**.