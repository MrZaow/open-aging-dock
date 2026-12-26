<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01451 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics & Safety Audit: Dihydrotachysterol (`BROAD_01451`) for NLRP3

**Verdict:** `PK_SAFETY_BLOCK`  
**Candidate:** Dihydrotachysterol (`BROAD_01451`, PubChem CID `5311071`, CAS `67-96-9`, ChEMBL `CHEMBL2356023`, DrugBank `DB01070`)  
**Target:** NLRP3 (`consensus_kcal = -9.256`, `md_verdict = null`)  

---

## 1. Dosing Regimen & Oral Bioavailability (`%F`)

* **Clinical Indication & Status:** Launched synthetic vitamin D2 analog (vitamin D receptor [VDR] agonist prodrug) historically used for hypoparathyroidism, pseudohypoparathyroidism, and hypocalcemia. Discontinued in multiple markets (e.g., withdrawn from the French market in 1982 per PMID `29709532`; `0` active SPLs in DailyMed).
* **Standard Adult Oral Regimen (Product Labeling / Historical Labels):**
  * **Loading / Initial Dose:** `0.8–2.4 mg/day` orally for up to 4 days.
  * **Maintenance Dose:** `0.2–1.0 mg/day` orally (average `~0.6 mg/day`), strictly titrated to maintain serum calcium at `9–10 mg/dL`.
* **Oral Bioavailability (`%F`):** Absolute human `%F` is **not established** in FDA/EMA labels or peer-reviewed PK literature. Intestinal absorption requires normal dietary fat and bile. Relative bioavailability varies substantially by formulation: in two randomized crossover trials in healthy volunteers (`n = 24` each) given a single `1 mg` oral dose (PMID `7988630`), three formulations yielded mean `AUC` values of `195.5–223 ng·h/mL`, whereas A.T.10 oral solution achieved only `111.5 ng·h/mL` (~50% lower exposure).

---

## 2. Human Plasma `Cmax`, Protein Binding (`fu`), `t1/2`, and BBB Penetration

| PK Parameter | Observed / Estimated Value | Source / Evidence Basis |
| :--- | :--- | :--- |
| **Molecular Weight / LogP / PSA** | `398.7 g/mol`, `XLogP = 7.7`, `PSA = 20.23 Å²` | PubChem CID `5311071` / ChEMBL `CHEMBL2356023` |
| **`Tmax` & Serum Decay** | `Tmax = 4 h` (0.4–0.8 mg/day × 8 d); `70%` decline by `24 h` | PMID `3379133` (`n = 6` healthy adults, HPLC) |
| **Exposure (`AUC`)** | `195.5–223 ng·h/mL` (`490–559 nM·h`) at `1 mg` PO; `111.5 ng·h/mL` for A.T.10 | PMID `7988630` (HPLC LOQ `0.5 ng/mL` = `1.25 nM`) |
| **Total Peak Plasma `Cmax`** | **Low-nM range** (estimated `~10–50 ng/mL` / `~25–125 nM` order of magnitude from `AUC` & `24 h` decay; exact value paywalled in `7988630`/`3379133`); downstream `1α,25-(OH)2DHT2` peaks at `~550 pmol/L` (`0.55 nM`) | PMID `7988630`, `3379133`, `8200953` |
| **Plasma Protein Binding (`fu`)** | **`>99%` bound** (`fu < 0.01`, bound to DBP & lipoproteins) | Vitamin D analog pharmacology / DrugBank `DB01070` |
| **Unbound Plasma `Cmax,u`** | **Sub-nanomolar (`< 1 nM`)** for parent DHT2; picomolar for `1α,25-(OH)2DHT2` | Derived from low-nM total `Cmax` × `fu < 0.01` |
| **Half-Life (`t1/2`) & Tissue Storage** | Plasma `t1/2 ~10–36 h`; **biological calcemic persistence up to `9 weeks`** (adipose/liver storage) | PMID `3379133`, FDA/clinical pharmacology refs |
| **BBB Penetration** | Passive CNS entry plausible (`MW 398.7`, `PSA 20.23 Å²`, `XLogP 7.7`); oral DHT alters CSF calcium and triggers mania/neuropsychiatric symptoms (PMID `476221`, `20507648`), but quantitative human `Kp,uu` is unmeasured and high `PPB` restricts `Cbrain,u` to `< 1 nM` | PMID `476221`, `20507648`, ChEMBL `CHEMBL2356023` |

---

## 3. Target Potency Comparison & ClinicalTrials.gov Verification

* **Unbound `Cmax` vs. NLRP3 Potency:** No experimental NLRP3 IC50/Kd is reported for dihydrotachysterol in PubMed or ChEMBL (`CHEMBL2356023` lists 84 qHTS PubChem BioAssay entries with weak `6.3–56.2 µM` potencies, including VDR counterscreens at `44.7–56.2 µM`, and zero NLRP3 assays). Even relative to an optimistic sub-micromolar biochemical potency (`~100 nM–1 µM`) inferred from a `-9.256 kcal/mol` docking score, **human unbound `Cmax` (`< 1 nM`) is 100- to >1,000-fold too low** for meaningful NLRP3 target engagement.
* **Prohibitive Safety Block (VDR Agonism & Narrow Therapeutic Index):** Unlike native vitamin D, dihydrotachysterol bypasses renal 1α-hydroxylation via hepatic 25-hydroxylation (`25(OH)DHT2`, active at VDR due to its pseudo-1α-hydroxyl group; PMID `11096138`, `8200953`). Even at standard doses (`0.4–0.8 mg/day` for 8 days), `2/6` healthy subjects developed hypercalciuria (PMID `3379133`). Minor overdosing or accumulation causes **severe, prolonged hypercalcemia (`3.7–4.14 mmol/L`), acute kidney injury, nephrocalcinosis, neuropsychiatric toxicity, and cardiac arrhythmias/ischemia** (PMID `29709532`, `20507648`; EudraVigilance VDR agonist pharmacovigilance, PMID `39770528`), persisting for weeks due to adipose sequestration and undetected by routine `25(OH)D` assays.
* **ClinicalTrials.gov Audit:** The 5 pre-fetched NCT IDs (`NCT06926348`, `NCT02142712`, `NCT00853697`, `NCT02651688`, `NCT07882797`) and broader `query.intr=dihydrotachysterol` API results (`NCT00490022`, `NCT00400335`, etc.) are **false-positive matches on the acronym "DHT"** (dihydrotestosterone or digital health technology). **Zero** ClinicalTrials.gov studies test dihydrotachysterol in aging or inflammasome/NLRP3 indications.

---

## 4. Conclusion

Dihydrotachysterol receives **`PK_SAFETY_BLOCK`**: standard oral doses (`0.2–1.0 mg/day`) yield only **sub-nanomolar unbound plasma exposure (`< 1 nM`)**—far below plausible NLRP3 inhibition thresholds—while on-target VDR agonism causes **narrow-therapeutic-index, long-lasting hypercalcemia, renal failure, and arrhythmia**, completely precluding dose escalation or chronic repurposing in aging cohorts.