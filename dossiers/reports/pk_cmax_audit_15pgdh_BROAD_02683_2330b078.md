<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02683 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Mebendazole (`BROAD_02683`) vs. 15-PGDH (`15pgdh`)

**Candidate ID:** `15pgdh_BROAD_02683` | **PubChem CID:** `4030` | **CAS:** `31431-39-7` | **MW:** `295.29 g/mol` | **Docking Consensus:** `-10.014 kcal/mol`  
**Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Dosing Regimens & Oral Bioavailability (`%F`)
* **FDA-Approved Standard Anthelmintic Regimens:**
  * **VERMOX™ Chewable** (FDA label, effective `20211005`): `500 mg` single oral dose for soil-transmitted helminths (*A. lumbricoides*, *T. trichiura*).
  * **EMVERM™ Chewable** (DailyMed SPL `a8c46363-f739-4f6e-bca8-1ce5e8d3f78d`): `100 mg` single dose (pinworm) or `100 mg` twice daily for 3 days (whipworm, roundworm, hookworm).
* **Repurposed High-Dose Clinical Oncology Regimens:**
  * `25–200 mg/kg/day` oral chronic dosing in high-grade glioma (`NCT01729260`, PMID `33506200`) and individualized TDM-guided dosing up to `4 g/day` BID in gastrointestinal cancers (`NCT03628079`, PMID `33903692`).
* **Oral Bioavailability (`%F`):** **~2% to 10%** under fasted conditions due to very poor aqueous solubility (`XLogP 2.8`) and extensive first-pass hepatic metabolism. The majority of an oral dose remains unabsorbed in the GI lumen. Co-administration with a **high-fat meal** increases systemic `Cmax` ~4-fold and `AUC` ~2.6-fold (FDA VERMOX label, Section 12.3).

---

## 2. Human Plasma PK, Unbound `Cmax`, and BBB Penetration
From the FDA VERMOX™ Chewable (`500 mg` single oral dose, healthy adults `n=16`) prescribing information (`MW = 295.29 g/mol`; plasma protein binding **`90–95%`**, unbound fraction **`fu = 0.05–0.10`**):

| Regimen / Condition | Total `Cmax` (ng/mL) | Total `Cmax` (nM) | Unbound `Cmax,u` (nM) | `Tmax` (h) | `AUClast` (ng·h/mL) | Apparent `t1/2` (h) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **500 mg single, Fasted** (FDA label) | `14.0 ± 9.17` | `47.4 nM` | **`2.37 – 4.74 nM`** | `1.5` (0.5–3.0) | `175 ± 129` | `3 – 6` |
| **500 mg single, High-Fat Fed** (FDA label) | `56.2 ± 35.8` | `190.3 nM` | **`9.52 – 19.0 nM`** | `4.0` (2.0–6.0) | `456 ± 249` | `3 – 6` |
| **High-dose TDM target (`≤4 g/day`)** (`NCT03628079`, PMID `33903692`) | `300 ng/mL` *(target)* | `1,016 nM` | **`50.8 – 101.6 nM`** *(achieved in only 5/10 pts)* | — | — | — |

* **Distribution & Clearance:** `Vd = 1–2 L/kg`; extensively metabolized in the liver to inactive hydrolyzed/reduced forms; `<2%` excreted in urine, remainder in feces with partial enterohepatic recirculation (FDA VERMOX label).
* **BBB Penetration:** Standard anthelmintic doses produce negligible CNS exposure due to ultra-low systemic absorption. Preclinical orthotopic glioma PK demonstrates that **polymorph C** crosses the BBB with a brain-to-plasma `AUC0-24h` ratio of **`0.82`** (versus markedly lower exposure for polymorph A; PMID `25862759`), enabling CNS repurposing trials only at massive oral doses (`25–200 mg/kg/day`).

---

## 3. Target Potency Comparison, ClinicalTrials.gov Audit & Chronic Safety
* **Unbound `Cmax` vs. Predicted Target Potency:** The consensus docking score of `-10.014 kcal/mol` corresponds thermodynamically to a theoretical `Kd` around `~45–80 nM` (docking scores frequently overestimate biochemical `IC50`, and no direct experimental 15-PGDH inhibition data for mebendazole were identified in PubMed). At standard oral doses (`100–500 mg`), **unbound human `Cmax` (`2.4–19.0 nM`) is ~2.5× to 30× below** even this optimistic potency threshold, and rapid elimination (`t1/2 = 3–6 h`) precludes sustained target engagement.
* **High-Dose Absorption Ceiling & Chronic Toxicity Barriers:** Even with aggressive TDM escalation up to `4 g/day` (`NCT03628079`, PMID `33903692`), **only 50% (5/10) of patients achieved the `300 ng/mL` (`51–102 nM` unbound) serum target** due to erratic solubility-limited absorption. Furthermore, chronic high-dose mebendazole is unsuitable for aging/geroprotective indications:
  1. **Hepatotoxicity:** In the Phase 1 glioma study (`NCT01729260`, PMID `33506200`), `4/15` patients at `200 mg/kg/day` developed **Grade 3 ALT/AST elevations** after 1 month.
  2. **Hematologic / Systemic Warnings:** FDA labeling (EMVERM/VERMOX) warns of **agranulocytosis, neutropenia**, hepatitis, alopecia, and glomerulonephritis with higher-than-recommended or prolonged dosing.
  3. **Off-Target Antimitotic Cytotoxicity:** Mebendazole disrupts mammalian microtubule/tubulin polymerization at `IC50 = 0.1–0.3 µM` (`100–300 nM`; PMID `21764822`) and triggers pro-inflammatory cytokine release (`TNFα`, `IFNγ`, `IL6`, `IL1β`) at `0.3–10 µM` (PMID `30112108`).
* **ClinicalTrials.gov Check (49 total mebendazole-indexed studies):** **Zero trials** investigate aging, sarcopenia, frailty, or 15-PGDH modulation. Active/completed non-parasitic trials focus on oncology (`NCT01729260` completed Phase 1 glioma; `NCT01837862` active pediatric gliomas; `NCT02644291` completed Phase 1 pediatric brain tumors; `NCT03628079` terminated Phase 1/2 GI cancer; `NCT03925662` recruiting Phase 3 colon cancer), ulcerative colitis (`NCT06335160` recruiting), and food-effect PK (`NCT02051738` completed Phase 1).

---

## 4. Conclusion
**Verdict: `PK_LOW_EXPOSURE`** — Standard oral mebendazole (`100–500 mg`, `%F = 2–10%`, `fu = 0.05–0.10`) yields sub-therapeutic unbound plasma `Cmax` (`2.4–19.0 nM`) with a `3–6 h` half-life. Attempting multi-gram chronic dosing (`4 g/day` or `200 mg/kg/day`) hits an erratic absorption ceiling and introduces unacceptable Grade 3 hepatotoxicity, neutropenia/agranulocytosis, and off-target antimitotic tubulin cytotoxicity. Systemic repurposing as an oral 15-PGDH inhibitor would require a soluble prodrug or reformulation (e.g., PMID `43093735`) only if off-target tubulin binding is first engineered out.