<!-- task_key=red_team_audit:maob_BROAD_04703 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Xaliproden (`BROAD_04703`) for MAO-B (`maob_BROAD_04703`)

**Verdict:** `DOWNGRADE_RISK` (downgraded from `UNCERTAIN_NEEDS_DATA` prior to further GPU MD compute)  
**Identifiers:** Xaliproden (`SR57746` / `SR57746A`) | PubChem `CID 128919` | CAS `135354-02-8` | ChEMBL `CHEMBL1512580` | SMILES `FC(F)(F)c1cccc(C2=CCN(CCc3ccc4ccccc4c3)CC2)c1`

---

### 1. PubMed Novelty & Indirect Target Counter-Evidence
- **MAO-B novelty:** Both the pre-fetched search (`pubmed_novelty: []`) and targeted PubMed queries for `(xaliproden OR SR57746 OR SR57746A) AND (MAO OR "MAO-B" OR "monoamine oxidase" OR MPTP OR pyridinium)` returned **0 hits**. No published MAO-B `IC50`/`Ki` exists in ChEMBL (`CHEMBL1512580`) or PubChem BioAssay (`CID 128919`, 88 rows; only active in AID `2062` bioamine Class A GPCRs).
- **In vivo neurochemical counter-evidence:** Despite favorable docking/MD (`consensus_kcal = -13.027`, MAO-B MD RMSD `1.535 Å`), early pharmacology data (`PMID: 8314196`) show that xaliproden **increases** brain DOPAC, HVA, and 3-MT without altering dopamine or 5-HT levels. Because MAO-B inhibition suppresses dopamine deamination and *reduces* DOPAC/HVA, these data suggest xaliproden does not meaningfully inhibit MAO-B in vivo at CNS-active doses.

---

### 2. Oral Bioavailability, Delivery & PK/Dose Realism
- **Physicochemical profile:** MW `381.4` (`381.44` Da in ChEMBL), `XLogP = 6.2` (`ALogP = 6.19`), `PSA = 3.24 Å²`, `HBA = 1`, `HBD = 0`, `RotatableBondCount = 4` (1 Lipinski Ro5 violation due to high lipophilicity). While BBB-penetrant (`PSA 3.24 Å²`), high lipophilicity implies very high plasma protein binding and low unbound fraction (`fu`).
- **Clinical dosing ceiling & missing human PK:** In Phase 3 ALS trials (`PMID: 15204012`, n=867 and n=1,210), xaliproden was dosed at only **1 mg or 2 mg orally once daily** (and `2 mg/day` in Phase 2, `PMID: 15204011`). Because Sanofi-Aventis discontinued development after Phase 3 failures (`NCT00603577`, `PMID: 19814656`), definitive human absolute oral bioavailability (`%F`), first-pass metabolism, and unbound plasma `Cmax` at 1–2 mg/day remain undisclosed in public literature.
- **On-target selectivity barrier:** Xaliproden is a potent **5-HT1A receptor agonist** (`CHEMBL214`) with human `pKi = 9.00` (`Ki = 1.0 nM`, `PMID: 19508400`) and functional h5-HT1A `pEC50 = 7.24–7.39` (`~41–58 nM`), plus rat hippocampal `Ki = 2.0 ± 0.7 nM` (`PMID: 8314196`, other 5-HT subtypes `IC50 > 650 nM`). At 1–2 mg/day, unbound plasma/brain concentrations sit in the low-nanomolar/sub-nanomolar range—calibrated for `1–2 nM` 5-HT1A engagement. Escalating doses to reach plausible off-target MAO-B inhibition would trigger dose-limiting serotonergic adverse events (nausea, dizziness, asthenia, headache, dorsal raphe firing suppression) before meaningful MAO-B occupancy is achieved.

---

### 3. Regimen & Safety Classification
- **Regimen fit:** **Not suitable for `CHRONIC_DAILY_CANDIDATE`**; best classified as high-risk / **`INTERMITTENT_PULSE_ONLY` (not recommended)** for aging repurposing due to:
  1. **On-target 5-HT1A ceiling (`Ki = 1.0 nM`):** Chronic daily CNS serotonergic agonism at exposures needed for secondary target engagement carries unacceptable pharmacodynamic liability.
  2. **1,2,3,6-Tetrahydropyridine structural alert:** The `4-(3-(trifluoromethyl)phenyl)-1-(2-(naphthalen-2-yl)ethyl)-1,2,3,6-tetrahydropyridine` core is structurally analogous to MPTP-class tetrahydropyridines, which are classic MAO-B substrates bioactivated to neurotoxic pyridinium species. If xaliproden binds the MAO-B catalytic pocket as predicted, enzymatic oxidation vs. reversible inhibition must be ruled out.
  3. **Profibrotic TGF-β1 induction:** Oral xaliproden increases circulating **TGF-β1** and exacerbates radiation-induced intestinal and cardiac injury in rat models (`PMID: 23936211`), a major concern for chronic longevity use.
  4. **Discontinued clinical asset & missing safety/DILI/hERG gaps:** All major Phase 3 programs in Alzheimer's (`NCT00103649`, `NCT00104013`), ALS (`PMID: 15204012`), and oxaliplatin neuropathy (`NCT00305188`, `NCT00272051`, `NCT00603577` terminated due to `"development of product discontinued"`) failed to support approval (`PMID: 19814656`). ChEMBL shows weak BSEP inhibition (`IC50 = 117,100 nM`), while public human hERG `IC50` and DILI clearances are absent.

---

### 4. Lab & OTC Access
- **CAS & Availability:** Confirmed CAS **`135354-02-8`** (`CID 128919`, `CHEMBL1512580`).
- **Commercial status:** **Not available OTC and not an approved/cheap generic.** Available strictly as a research-grade biochemical reagent from specialty chemical vendors (e.g., MedChemExpress).

---

### 5. Recommendation
Do **not** allocate additional GPU MD compute to `maob_BROAD_04703`. Only reconsider if an inexpensive biochemical MAO-B `IC50` + metabolite (pyridinium formation) + hERG counter-screen is explicitly desired, though the `1 nM` 5-HT1A primary pharmacology ceiling, undisclosed 1–2 mg/day PK, and TGF-β1 liability strongly favor deprioritizing xaliproden.