<!-- task_key=red_team_audit:ephx2_CHEMBL6068043 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Balinatunfib (`CHEMBL6068043`) for sEH (`EPHX2`)

### 1. Verdict & Rationale: `NEEDS_COUNTER_SCREEN`
While `prior_verdict` (`PROMISING_NOVEL`) correctly identifies zero literature/ChEMBL overlap and strong oral human PK, **spending additional GPU MD compute is premature** until a **biochemical recombinant human sEH (`EPHX2`) IC50 assay** confirms genuine enzymatic inhibition (`<100 nM` target). Balinatunfib (`SAR441566`) is an allosteric **TNFR1 signaling inhibitor** lacking a classical sEH urea/amide transition-state mimetic, and its clinical profile carries non-trivial chronic tolerability and on-target immunomodulatory liabilities.

---

### 2. Novelty & Structural Plausibility Check
- **Verified Literature/Database Novelty**: ChEMBL (`CHEMBL6068043`, `max_phase: 2.0`) contains **0 activity records** (total nM records = 0), and PubMed shows **0 publications** linking balinatunfib/`SAR441566` to `EPHX2`/sEH.
- **Pharmacophore Skepticism**: Classical sEH inhibitors (e.g., urea/amide scaffolds) form tight bidentate H-bonds with the catalytic triad (`Tyr383`/`Tyr466`/`Asp335`). Balinatunfib (`CID 132042903`, `CAS 2248726-53-4`, `MW 502.5`, `XLogP 2.7`, `4` rotatable bonds) comprises a rigid bridged benzimidazopyridone-like lactam with a `-OCF2H` group linked to a pyrimidine-cyclobutylamine. The `-11.402 kcal/mol` consensus docking score (Tanimoto `0.1515`, `md_verdict: null`) is purely computational and carries substantial false-positive risk without wet-lab confirmation.

---

### 3. Human PK & Unbound Exposure (`Cmax,u`) Realism
- **PK Parameters (`PMID: 40159671`)**: In FIH SAD (5–600 mg) and MAD (100–600 mg/day, 14 days) studies, oral absorption is rapid (`Tmax` 2.5–5 h SAD; 3–6 h MAD), terminal `t1/2` is **22–30 h** (supporting QD dosing, steady state in 5–6 days), and food has no clinically relevant effect.
- **Unbound Plasma Exposure**: Human plasma protein binding shows moderate binding with **`fu ≈ 0.25`** (~75% bound). Applying `fu = 0.25` to the prior total `Cmax` (`320–1,954 nM`) yields an estimated **unbound `Cmax,u` of ~80–489 nM**.
- **Exposure Gap**: This `Cmax,u` range is pharmacologically viable *only if* sEH biochemical `IC50` is **≤100–200 nM**. Because balinatunfib already engages its primary target (`sTNFα`/TNFR1) in humans at 200 mg/day (reducing serum IL-22 `p=0.0001` and IL-17F `p=0.0025` in `PMID: 41671079`), any micromolar sEH potency would yield zero selectivity window over systemic TNFR1 inhibition.

---

### 4. Clinical Status, Chronic Safety & On-Target Liabilities
- **Phase 2 Program Discontinuation**: Although Phase 1 cardiac repolarization/TQT (`NCT07272629`, n=48), photosafety (`NCT05844735`), Japanese SAD (`NCT05858788`), and Phase 2 plaque psoriasis (`NCT06073119`) and RA (`NCT06073093`) trials completed—and psoriasis Phase 2b reportedly missed its primary endpoint in treatment-naïve patients—all three IBD Phase 2 trials were **TERMINATED** due to `"Business decision"`:
  - `NCT07222189` (SPECIFI-IBD-LTS, Phase 2, n=7) — `TERMINATED`
  - `NCT06867094` (Ulcerative Colitis, Phase 2) — `TERMINATED`
  - `NCT06637631` (Crohn's Disease, Phase 2) — `TERMINATED`
- **Tolerability & Chronic Dosing Friction (`PMID: 41671079`)**: In the 4-week 200 mg psoriasis pilot (`NCT05453942`, N=26 active vs 12 placebo), no severe/serious TEAEs occurred, but **dysgeusia (61.5% vs 0%)** and **nausea (19.2% vs 0%)** were highly prevalent—a significant adherence barrier for chronic geroprotective dosing.
- **Primary Pharmacology Liability**: Chronic systemic TNFR1 signaling blockade (even while sparing TNFR2) carries inherent immunosuppressive/infection-risk concerns for non-autoimmune aging indications.

---

### 5. Actionable Gate Before Further Compute
1. **Procure** via verified `CAS 2248726-53-4` (`CID 132042903`, commercially listed).
2. **Gate 1 (Required before GPU MD)**: Run recombinant human **sEH (`EPHX2`) biochemical IC50** (and counter-screen against microsomal `EPHX1` + human `TNFR1` cellular signaling). Only advance to MD and analog/scaffold-hopping if `EPHX2 IC50 < 100 nM` (ideally decoupling sEH activity from TNFR1 inhibition).