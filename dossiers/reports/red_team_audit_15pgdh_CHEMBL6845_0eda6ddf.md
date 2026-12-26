<!-- task_key=red_team_audit:15pgdh_CHEMBL6845 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `CHEMBL6845` (`15pgdh_CHEMBL6845`)

**Verdict:** `NEEDS_COUNTER_SCREEN` — **Pause additional GPU MD compute** until biochemical 15-PGDH potency, acidic PK/PPB behavior, metabolic/N–O stability, and procurement feasibility are experimentally gated.

### 1. Challenge to `prior_verdict` (`PROMISING_NOVEL`) & `prior_reason`
While `CHEMBL6845` (`CID 10521037`, `InChIKey: UKYBKKOFPSUPFF-MDWZMJQESA-N`, `BDBM50085953`) is genuinely novel against 15-PGDH (`0` EuropePMC/PubMed hits for its InChIKey; `0` ChEMBL records on `CHEMBL1293255`), the `prior_reason` overstates its readiness for deeper MD investment:
- **Zero 15-PGDH potency data:** `consensus_kcal = -9.914` and `1.69 Å` MD RMSD on `NAD301_A` reflect geometric fit, not functional inhibition. Interestingly, ChEMBL `CHEMBL1293255` contains `504` potent (`<= 100 nM`) 15-PGDH inhibitors—several sharing an analogous azolidinedione–aryl–alkoxy motif (e.g., `CHEMBL590265` `IC50 = 31.0 nM`, `CHEMBL84603` `IC50 = 45.0 nM`, `CHEMBL599406` `IC50 = 51.0 nM`). `CHEMBL6845` replaces the 5-arylidene-2,4-thiazolidinedione with an N-alkylated `1,2,4-oxadiazolidine-3,5-dione`, avoiding the Michael-acceptor alert, but whether that non-conjugated ring retains nM potency in the cofactor pocket is completely untested.
- **Unflagged empirical potency collapse in membranes:** In `CHEMBL1132971` (`PMID: 10715163`, *J. Med. Chem.* 2000), `CHEMBL6845` inhibited recombinant PTP1B (`CHEMBL335`) with `IC50 = 9,000 nM`, yet showed only **`5.0%` inhibition at `50 µM`** in rat hepatic membrane PTPase (`CHEMBL2371`). A >5–10× loss in native membranes directly challenges the assumption that its "clean" physicochemical properties (`MW 339.35`, `ALogP 2.21` / `XLogP 2.9`, `TPSA 90.12 Å²`, `QED 0.74`, `0` Ro5 violations) translate into free, cell-active target engagement.
- **Second legacy off-target (`PAI-1` / `tPA`):** `CHEMBL1147467` (`PMID: 15177456`, *BMCL* 2004) reports `IC50 = 24,000 nM` (`pChEMBL = 4.62`) for antagonizing PAI-1 inhibition of tPA (`CHEMBL1873`). If 15-PGDH potency is only low-micromolar, selectivity over PTP1B (`9 µM`) and PAI-1/tPA (`24 µM`) will be inadequate.

### 2. Oral `%F` / Unbound `Cmax` vs. `IC50` Realism
- **Acidic pTyr-mimetic PK bottleneck:** `1,2,4-oxadiazolidine-3,5-dione` bears an ionizable NH (`pKa` ~4–6), existing predominantly as a monoanion at pH 7.4. Historically, oxadiazolidinedione pTyr mimetics suffer from high plasma protein binding (PPB) and ionization-limited passive intestinal/membrane permeability.
- **Unbound `Cmax` realism:** Unless experimental 15-PGDH `IC50` is **sub-100 nM** (comparable to `CHEMBL590265` or clinical candidate **MF-300**), high PPB + clearance of the allylic/pyridylmethoxy scaffold makes achieving unbound plasma `Cmax >= IC50` via oral dosing unrealistic.

### 3. Regimen Safety (Chronic vs. Pulse), Metabolic Liabilities & BBB
- **Structural/Metabolic Liabilities (DILI risk):** Despite passing generic PAINS filters, `CHEMBL6845` (`2-{(E)-3-[3-(pyridin-2-ylmethoxy)-phenyl]-but-2-enyl}-[1,2,4]oxadiazolidine-3,5-dione`) contains three metabolically vulnerable motifs:
  1. **Cyclic `N–O` bond** in `1,2,4-oxadiazolidine-3,5-dione` (susceptible to reductive ring cleavage or hydrolysis).
  2. **N-allylic (`C=C-CH2-N`) linker** (prone to CYP allylic oxidation / N-dealkylation, potentially generating a reactive α,β-unsaturated aldehyde/ketone metabolite).
  3. **2-Pyridylmethoxy (`Ar-CH2-O-Ar`) ether** (prone to CYP oxidative O-dealkylation).
- **hERG & Safety:** No experimental hERG, Ames, or hepatotoxicity data exist (`0` clinical trials for `CHEMBL6845`).
- **On-target 15-PGDH Pharmacology (Chronic vs. Pulse):** 15-PGDH is a tumor suppressor that degrades PGE2. Chronic systemic 15-PGDH inhibition raises colorectal cancer/EMT progression risk in pre-neoplastic mucosa (why tool compound `SW033291` remains preclinical or studied via tissue-targeted delivery). Clinical oral inhibitor **MF-300** (Epirium Bio) demonstrated acceptable Phase 1 SAD (`75–800 mg`) / 5-day MAD (`75–200 mg QD`, `T1/2 12.2–15.9 h`) tolerability and entered a 24-week Phase 2 sarcopenia trial (`75/200 mg QD`), but chronic aging regimens still require **intermittent/pulse dosing** and GI/prostaglandin AE monitoring.
- **BBB:** `TPSA 90.12 Å²` plus monoanionic charge at pH 7.4 predicts **low passive BBB penetration**, favoring peripheral sarcopenia/tissue-repair indications over CNS targets.

### 4. CAS & Vendor Access
- `pubchem_cas: []` (PubChem `CID 10521037` returned HTTP 404 for both CAS and Patents headings), and `CHEMBL6845` is absent from clinical trials (`0`). Despite the `"Catalog"` label in task metadata, off-the-shelf availability is unverified and likely requires custom synthesis following `PMID: 10715163` / `PMID: 15177456`.

### 5. Required Gating Counter-Screens (Before More GPU MD)
1. **Biochemical & Cellular 15-PGDH `IC50`:** Enzymatic assay on human 15-PGDH (`NAD+` cofactor competition check) + cell-based PGE2 accumulation assay (require `IC50 < 200 nM` to overcome acidic PPB).
2. **ADME & Reactive Metabolite Screen:** Measured `pKa`, `LogD7.4`, human PPB, Caco-2 permeability, and hepatocyte/microsomal stability with GSH trapping (specifically monitoring `N–O` cleavage and allylic/pyridylmethoxy dealkylation).
3. **Selectivity & Cardiotox:** Counter-screen PTP1B (`CHEMBL335`), TCPTP, PAI-1/tPA (`CHEMBL1873`), and `hERG` patch-clamp, plus confirm physical vendor stock or custom-synthesis route.