<!-- task_key=red_team_audit:15pgdh_CHEMBL17809 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `CHEMBL17809` (`15pgdh_CHEMBL17809`)

### Executive Critique of Prior Verdict (`PROMISING_NOVEL`)
`CHEMBL17809` (`1,1,1-trifluoro-N-[3-(quinolin-3-ylmethoxy)phenyl]methanesulfonamide`, InChIKey `QYDVDPFQULSOPV-UHFFFAOYSA-N`, PubChem CID `14548131`) should be **downgraded (`DOWNGRADE_RISK`) before allocating further GPU MD compute**. While the scaffold is novel for 15-PGDH, the `PROMISING_NOVEL` rationale rests on an overstated CysLT1 selectivity claim, an unvalidated docking/MD pose with borderline drift (`2.593 Å` mean RMSD), likely non-catalog status, and significant ADME/PK liabilities.

---

### 1. Literature Novelty vs. Crowded Target Benchmark
- **PubMed / EuropePMC Novelty:** `0` EuropePMC hits for `CHEMBL17809` or `QYDVDPFQULSOPV-UHFFFAOYSA-N`, and `0` clinical trials (`clinical_trials_count: 0`). There is **no published link to 15-PGDH (`CHEMBL1293255`)**.
- **High Potency Bar Ignored:** `CHEMBL17809` has **0** biochemical 15-PGDH records. Meanwhile, ChEMBL `CHEMBL1293255` already holds **504** activity records with `pChEMBL >= 7` (`IC50 <= 100 nM`, e.g., `CHEMBL590265` 31 nM, `CHEMBL84603` 45 nM, `CHEMBL599406` 51 nM), and benchmark probe **SW033291** exhibits `Ki = 0.1 nM`. A `-10.317 kcal/mol` consensus docking score paired with a relatively loose `2.593 Å` MD RMSD is insufficient to justify expensive extended MD on a flexible NAD⁺/NADH-dependent SDR pocket without experimental `IC50` confirmation.

### 2. Challenging the "Inactive CysLT1 Screen" Claim
- The sole ChEMBL bioactivity record (`CHEMBL1124479`, *J. Med. Chem.* 1989, PMID `2498516`, DOI `10.1021/jm00126a006`) is **not** a human CysLT1 biochemical counter-screen: it is an *in vivo* guinea pig assay measuring `-3.0%` inhibition of LTD4-induced bronchoconstriction at `25 mg/kg` intraduodenally (`CHEMBL2094254`).
- `CHEMBL17809` belongs directly to an orally active leukotriene D4 antagonist SAR series: close analog `CHEMBL17774` (quinoxaline regioisomer, 73.1% ChEMBL Tanimoto similarity) achieves **96% intraduodenal** and **97% peroral** inhibition of LTD4 bronchoconstriction at `25 mg/kg` in the same paper.
- Lack of *in vivo* guinea pig i.d. efficacy at 25 mg/kg may reflect poor dissolution, rapid first-pass clearance, or species differences rather than clean human CysLT1/CysLT2 selectivity.

### 3. Oral `%F`, Unbound `Cmax,u` vs. `IC50`, and Metabolic Soft Spots
- **Physicochemical Profile:** `MW 382.36`, `ALogP 4.08` (`XLogP3 3.8`), `PSA 68.29 Å²` (PubChem `TPSA 76.7 Å²`), `HBD 1`, `HBA 4` (ChEMBL), `RotB 5`, `3` aromatic rings, `QED 0.72`, `0` Ro5 violations.
- **Triflamide PPB Trap (`Cmax,u` Deficit):** The acidic *N*-aryl triflamide (`-NHSO2CF3`) combined with `ALogP ~ 4.1` and 3 aromatic rings forms a classic lipophilic acid motif prone to **very high plasma protein binding** (`fu,p` often `< 0.01–0.02`). Unless biochemical 15-PGDH `IC50` is low-nanomolar (`< 20–50 nM`), unbound plasma `Cmax,u` from feasible oral dosing will not sustain target engagement *in vivo*.
- **Metabolic & Reactive-Metabolite Liabilities:**
  - **Heterobenzylic Ether (`-O-CH2-quinolin-3-yl`):** Vulnerable to CYP-mediated *O*-dealkylation, releasing **quinoline-3-carbaldehyde** (reactive aldehyde) plus **3-(trifluoromethanesulfonamido)phenol** (aminophenol/aniline motif carrying reactive-metabolite / idiosyncratic DILI risk).
  - **Quinoline Aldehyde Oxidase (AO):** Unsubstituted 3-quinolines are frequent substrates for cytosolic AO at C2, driving rapid human first-pass clearance missed in standard NADPH-supplemented microsomal screens.
  - **hERG & BBB:** Although acidity mitigates hERG relative to basic amines, `ALogP > 4` with 3 aromatic rings and a weakly basic quinoline N warrants a hERG patch-clamp check. Moderate PSA (`68–77 Å²`) with anionic charge at pH 7.4 and likely OAT/BCRP/P-gp efflux favors peripheral restriction (low brain `Kp,uu`), which is unsuitable for CNS indications but acceptable for peripheral regeneration.

### 4. Chronic vs. Pulse Regimen Pharmacology Safety
- **On-Target PGE2 Risk:** While `15-PGDH (-/-)` mice and short-term SW033291 dosing are well tolerated, **chronic** systemic 15-PGDH inhibition elevates PGE2 and downstream EP2/EP4–Wnt/β-catenin proliferative signaling, creating theoretical **tumor-promotion risk** in occult colonic/epithelial lesions alongside chronic GI/vasodilatory/hyperalgesic effects.
- **Regimen Requirement:** Any advancement of this target class should favor **intermittent/pulse regenerative dosing** rather than continuous daily exposure.

### 5. Vendor & CAS Access Verification
- Despite `phase: "Catalog"` in the queue metadata, PubChem `CID 14548131` lists only `CHEMBL17809` as a synonym, carries **no CAS number** in ChEMBL/PubChem/EuropePMC, and returned `pubchem_sid_count: 0` (no commercial vendor substance records identified). Procurement likely requires **custom 2–3 step synthesis** rather than off-the-shelf ordering.

---

### Recommended Gating Steps (Before Any Further MD Compute)
1. **Verify physical availability / synthesis cost** (confirm vendor stock vs. custom synthesis from 3-nitrophenol + 3-(chloromethyl)quinoline).
2. **Primary & selectivity screens first:** Run recombinant human **15-PGDH biochemical `IC50`** (against SW033291 benchmark) and **human CysLT1 binding/functional** counter-screen.
3. **Early ADME gate:** Measure human **PPB (`fu,p`)**, **hepatocyte S9/AO stability** (checking *O*-dealkylation and C2-oxidation), and **hERG** before investing additional GPU MD or in vivo PK resources.