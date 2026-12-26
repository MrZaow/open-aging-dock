<!-- task_key=pk_cmax_audit:cd38_CD38_W3_02 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: `CD38_W3_02` (`cd38_CD38_W3_02`)

### 1. Candidate Identity & Pre-Fetched Status
- **Candidate**: `CD38_W3_02` (phthalazin-1(2H)-one · 78c scaffold-hop)
- **Target**: ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (CD38)
- **Phase**: `AI De Novo` (docking `consensus_kcal`: `-9.698`, MD: `STABLE_EXPLICIT`)
- **SMILES**: `COCCO[C@H]1CC[C@H](Nc2n[nH]c(=O)c3c(C)cc(-c4cncs4)cc23)CC1`
- **Public Registry Verification**:
  - **PubChem**: `HTTP 404 (PUGREST.NotFound)` — novel de novo structure, not indexed.
  - **PubMed / FDA / EMA**: `0` direct PK, safety, or label records for `CD38_W3_02`.
  - **ClinicalTrials.gov**: `0` trials for `CD38_W3_02` or `78c`.

---

### 2. Dosing Regimen, Oral Bioavailability (`%F`), and Human Plasma `Cmax` / BBB Penetration
Because `CD38_W3_02` is an **AI De Novo** NCE with no IND, FDA/EMA label, or human clinical data, direct human PK parameters are **unverified**:

| Parameter | `CD38_W3_02` (Candidate) | Benchmark `78c` (Parent Scaffold) | Benchmark `MK-0159` (Oral CD38i) |
| :--- | :--- | :--- | :--- |
| **Human Oral / OTC Dose** | None (AI De Novo) | None (preclinical tool; mouse 30 mg/kg PO) | None disclosed (mouse 3–30 mg/kg PO) |
| **Oral Bioavailability (`%F`)** | **Unverified** (no PK data) | Systemic/oral PD active in mice; exact `%F` not generalized in public abstract/text (PMID `25828863`, `29719225`) | Orally bioavailable in preclinical models; human `%F` unreleased (PMID `35762533`) |
| **Plasma Protein Binding (`fu`)** | **Unverified** | **Unverified** in public abstracts | **Unverified** in public abstracts |
| **Human `Cmax` (Total & Unbound)** | **Unverified (0 human data)** | **Unverified** (no human PK) | **Unverified** (no public Phase 1 human PK) |
| **Terminal Half-Life (`t1/2`)** | **Unverified** | Prolonged relative to congeners in mice (PMID `25828863`) | Favorable rodent/human microsomal stability (PMID `35762533`) |
| **BBB / CNS Penetration** | **Expected low** (polar phthalazinone-thiazole + 2-methoxyethoxy tail, 2 HBDs) | **Poor / negligible CNS penetration** in brain vs. peripheral tissues (prompted CNS-penetrant `NTX-748`, PMID `41542058`) | Tested primarily in peripheral cardiac I/R & immune models (PMID `35762533`, `43077502`) |

---

### 3. Target Potency Comparison & ClinicalTrials.gov Aging Landscape
- **Potency vs. Exposure Gap**:
  - Benchmark parent **`78c`** inhibits human CD38 with $\text{IC}_{50} \approx 7.3\text{ nM}$ (mouse CD38 $\text{IC}_{50} \approx 1.9\text{ nM}$; Haffner et al., *J Med Chem* 2015, PMID `25828863`; Tarragó et al., *Cell Metab* 2018, PMID `29719225`) and elevates peripheral tissue $\text{NAD}^+$ (liver, muscle, plasma) following oral dosing in mice.
  - `CD38_W3_02` retains the thiazole-linked hydrogen-bonding/aromatic architecture hopped onto a `phthalazin-1(2H)-one` core with a `2-methoxyethoxy-cyclohexyl` tail and strong predicted affinity (`-9.698 kcal/mol`, `STABLE_EXPLICIT`). However, **no experimental $\text{IC}_{50}$, `fu`, `%F`, or unbound human $C_{\max}$** exists to confirm that unbound plasma or CNS concentrations exceed low-nanomolar CD38 inhibition in humans.
  - Moreover, the polar surface topology of the `phthalazin-1(2H)-one` + `thiazole` + `2-methoxyethoxy` motif mirrors first-generation `78c`'s CNS liability, whereas age-related cognitive rescue via CD38 inhibition requires high unbound brain-to-plasma exposure (e.g., `NTX-748`, PMID `41542058`).
- **ClinicalTrials.gov Check**:
  - No clinical trials exist for small-molecule CD38 inhibitors `CD38_W3_02`, `78c`, or `MK-0159` in aging or age-related disease.
  - Registered `"CD38 AND aging"` studies track CD38 mainly as an immune-activation/senescence biomarker (e.g., `NCT07462767` *Precision Microbiota Interventions for Senoreduction Trial*; `NCT05829382` *Polyphenol Supplement*; `NCT01969058`; `NCT07416201`), while `"CD38 inhibitor"` trials investigate anti-CD38 biologics/oncology combinations (e.g., `NCT04104035`, `NCT03374085`).

---

### 4. Audit Conclusion & Verdict
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **Rationale**: `CD38_W3_02` is an uncharacterized AI De Novo scaffold-hop (`PubChem 404`, `0` human PK studies, `0` ClinicalTrials.gov records) with **zero verified human `%F`, `fu`, or unbound `Cmax`**, and carries an expected peripheral-biased / low-BBB profile inherited from parent `78c`. Before chronic human aging translation can be supported, experimental validation is required: (1) human/mouse CD38 enzymatic $\text{IC}_{50}$, (2) MDCK/Caco-2 permeability & efflux + human plasma `fu`, (3) hepatocyte intrinsic clearance, and (4) rodent oral PK (`%F`, total/unbound $C_{\max}$, $K_{p,uu,\text{brain}}$).