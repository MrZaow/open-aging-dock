<!-- task_key=pk_cmax_audit:15pgdh_GRAS_20838599 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: TERPINYL CINNAMATE (`15pgdh_GRAS_20838599`)

## 1. Candidate & Target Summary
- **Candidate:** Terpinyl cinnamate (`GRAS_20838599`), PubChem CID `20838599`, CAS `10024-56-3`
- **Regulatory Identifiers:** FEMA `3051` (GRAS flavoring), JECFA `669`, FLAVIS `09.737`, CoE `330`
- **Physicochemistry (PubChem):** MW `284.4 g/mol`, `XLogP = 4.5`, rotatable bonds `5`
- **SMILES (task / PubChem):** `CC1=CC[C@@H](C(C)(C)OC(=O)/C=C/c2ccccc2)CC1` / `CC1=CC[C@H](CC1)C(C)(C)OC(=O)/C=C/C2=CC=CC=C2`
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **Pre-audit Evidence:** Consensus docking score `-10.096 kcal/mol`; `md_verdict: null`; PubChem bioassay summary returned `404 NotFound` (no bioassay potency records); PubMed E-utilities returned HTTP 429 on direct API call, and literature/regulatory searches confirm no human PK studies.

---

## 2. Human Oral Dosing Regimen & Oral Bioavailability (`%F`)
- **Clinical / OTC Regimen:** None. Terpinyl cinnamate is not an FDA/EMA-approved drug and is not marketed as a standardized oral nutraceutical supplement. Its sole sanctioned human oral exposure is as a trace food flavoring agent (FEMA `3051` GRAS).
- **Estimated Human Dietary Intake:** JECFA (`669`) and related flavoring evaluations estimate typical human dietary intake at approximately **`0.0002 µg/person/day`** (Europe) and **`0.009 µg/person/day`** (USA) — equivalent to ~`0.7–32 pmol/day`.
- **Oral Bioavailability (`%F`) & Metabolic Liability:** Absolute human oral `%F` of the intact ester is **not empirically reported** in FDA/EMA labels or PubMed literature. Structurally, terpinyl cinnamate is an ester of α-terpineol and cinnamic acid. Per JECFA metabolic class evaluation (cinnamyl alcohol and related substances), it is anticipated to undergo **rapid enzymatic hydrolysis** by gastrointestinal and hepatic/plasma carboxylesterases into **α-terpineol** and **cinnamic acid** (which is oxidized to benzoic acid, glycine-conjugated to hippuric acid, or glucuronidated for urinary/fecal excretion). Consequently, systemic `%F` of the **intact parent ester** is expected to be negligible/near zero.

---

## 3. Human Peak Plasma `Cmax`, Protein Binding (`fu`), `t1/2`, and BBB Penetration
| PK Parameter | Observed / Regulatory Status | Audit Assessment |
| :--- | :--- | :--- |
| **Total `Cmax`** | Not reported (no human PK trials or FDA/EMA label) | Negligible (`<< 1 nM`, sub-picomolar range at GRAS dietary intake of `0.0002–0.009 µg/day`) |
| **Plasma Protein Binding (`fu`)** | Not empirically measured | Expected low `fu` given high lipophilicity (`XLogP = 4.5`) |
| **Unbound `Cmax` (`Cu,max`)** | Not empirically measured | Negligible (`<< 1 nM` intact parent; esterase cleavage further depletes parent) |
| **Half-life (`t1/2`)** | Not reported | Expected very short for intact ester due to rapid carboxylesterase hydrolysis |
| **BBB Penetration (`Kp,uu`)** | Not reported (no brain/CSF PK data) | Unlikely to achieve meaningful intact CNS `Cu,brain` due to rapid first-pass hydrolysis and low `Cu,max` |

---

## 4. Target Potency Comparison & ClinicalTrials.gov Check
- **Potency vs Unbound `Cmax`:** No experimental `IC50` or `Ki` for terpinyl cinnamate against `15-PGDH` exists in PubChem bioassays or published literature; only an unvalidated *in silico* docking consensus score (`-10.096 kcal/mol`) is available. Even against a hypothetical nanomolar-to-submicromolar biochemical potency (`~100 nM–1 µM`), intact human unbound `Cmax` under real-world GRAS exposure (`<< 1 nM`) is lower by **>3 to 6+ orders of magnitude**, and oral escalation of the intact ester is blocked by pre-systemic esterase cleavage and lack of clinical safety/PK validation.
- **ClinicalTrials.gov:** `clinical_trials_count = 0`. Zero registered clinical trials evaluate terpinyl cinnamate in aging, tissue regeneration, or any clinical indication.

---

## 5. Verdict: `PK_LOW_EXPOSURE`
Terpinyl cinnamate (`GRAS_20838599`, CAS `10024-56-3`) has no clinical or OTC therapeutic dosing regimen, no published human PK (`%F`, `Cmax`, `fu`, `t1/2`, BBB penetration), and zero ClinicalTrials.gov studies. Because human intake is trace-level (`0.0002–0.009 µg/day`), lipophilicity is high (`XLogP = 4.5`), and esterase hydrolysis rapidly cleaves the intact ester into α-terpineol and cinnamic acid, systemic unbound exposure of intact terpinyl cinnamate is vastly insufficient for `15-PGDH` engagement.