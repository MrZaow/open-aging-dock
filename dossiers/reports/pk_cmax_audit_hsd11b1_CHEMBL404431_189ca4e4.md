<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL404431 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical PK Audit: OZ277 (Arterolane) for 11β-HSD1 (`hsd11b1`)

**Candidate:** OZ277 (Arterolane / RBx11160; `CHEMBL404431`, CID `10475633`, CAS `664338-39-0`, MW `392.5 g/mol`, XLogP `2.4`)  
**Target:** 11-beta-hydroxysteroid dehydrogenase 1 (`hsd11b1`) | **Docking:** `-10.712 kcal/mol` (`STABLE_BINDER`)  
**Verdict:** `PK_LOW_EXPOSURE`

---

## 1. Human Dosing, Oral Bioavailability (`%F`), and PK Profile

OZ277 (arterolane maleate) is a synthetic 1,2,4-trioxolane antimalarial approved in India as a 3-day fixed-dose combination (**Synriam**: `150 mg` arterolane maleate + `750 mg` piperaquine phosphate QD × 3 days; pediatric dispersible tablet `37.5 mg` / `187.5 mg`, PMID `26818020`, `29020247`). Phase I/II trials evaluated single oral doses of `25–600 mg` and 7-day multiple doses of `25–200 mg` QD (PMID `24242999`, `20687837`, `21148048`).

| PK Parameter | Verified Value | Source / Notes |
| :--- | :--- | :--- |
| **Standard Oral Dose** | `150 mg` QD × 3 days (maleate salt) | Synriam FDC label / Phase II PD modeling (PMID `21148048`, `26818020`) |
| **Oral Bioavailability (`%F`)** | Human `%F` unestablished (no IV arm); **rat `%F`: `35–61%`** | Nonlinear/CYP3A & P-gp first-pass modulation; human fed exposure increases `>33%` (PMID `24242999`) |
| **Plasma Protein Binding (`fu`)** | `~93%` bound (**`fu = 0.07`**) across `200–2000 ng/mL` | Human plasma protein binding data |
| **Peak Plasma `Cmax` (150 mg)** | Total: **`44.0–61.1 ng/mL`** (`112.0–155.7 nM`)<br>Unbound: **`7.8–10.9 nM`** | Calculated using MW `392.5 g/mol` and `fu = 0.07` |
| **Phase I SAD/MAD `Cmax` Range** | `100 mg`: `32.6–44.4 ng/mL` total (`5.8–7.9 nM` unbound)<br>`200 mg`: `~116 ng/mL` total (`~20.7 nM` unbound)<br>`600 mg`: `~398 ng/mL` total (`~71.0 nM` unbound) | Healthy volunteers (PMID `24242999`); dual peaks at `2–3 h` and `~5 h` |
| **Terminal Half-Life (`t1/2`)** | **`2–4 hours`** (`~3.2 h` in *P. vivax* patients) | Rapid clearance, minimal accumulation on QD dosing (PMID `24242999`, `26818020`, `28296396`) |
| **Metabolism & Elimination** | CYP450 hydroxylation on adamantane bridgehead | Forms inactive carbinol metabolites (PMID `18262417`, `35706363`) |
| **BBB / CNS Penetration** | **Not established** (no human CSF/brain `Kp,uu`) | Excluded from severe/cerebral malaria; systemic blood-stage indication only |

---

## 2. Exposure vs. Target Potency & Safety Assessment

- **Target Potency Gap:** No biochemical or cellular `11β-HSD1` IC50 exists for OZ277 in ChEMBL or PubMed. In ChEMBL (`CHEMBL404431`), potent activity is restricted to *Plasmodium falciparum* (`CHEMBL364`: `IC50`/`EC50` `1.6–2.55 nM`, `pChEMBL` `8.59–8.80`, peroxide-bond dependent per PMID `17562801`), while the only non-plasmodial entries (`CHEMBL612545`, Unchecked) show `IC50 = 7,700 nM` and `Ki = 7,900 nM`. Although OZ277 contains a spiro-adamantane motif (chemically reminiscent of 11β-HSD1 inhibitors, explaining the `-10.712 kcal/mol` docking score), **unbound human `Cmax` at the standard `150 mg` clinical dose is only `7.8–10.9 nM`** (`~20.7 nM` at `200 mg`). This falls well below typical unoptimized off-target potencies (`>50–500 nM`) and ~`700–1,000×` below `7.7 µM`.
- **Chronic Coverage & Metabolic Liability:** Even if a low-nanomolar `11β-HSD1` IC50 were confirmed biochemically, the short `2–4 h` half-life prevents sustained 24-hour target inhibition on QD dosing, and CYP450 rapidly hydroxylates the adamantane ring itself (PMID `18262417`).
- **Safety Context:** Short-term tolerability in healthy young and elderly subjects (`≤600 mg` single dose, `≤200 mg` × 7 days QD) was comparable to placebo (PMID `24242999`). However, OZ277 carries a reactive 1,2,4-trioxolane endoperoxide pharmacophore (rat whole-embryo RBC NOEL `0.175 µg/mL` = `~446 nM`, PMID `20708075`; Fe(II)-heme reductive radical generation, PMID `26819968`, `34472830`) and has no chronic (>7-day) human safety data.

---

## 3. ClinicalTrials.gov Check

All **3** registered trials for OZ277/arterolane are exclusively acute malaria studies; **zero** aging, metabolic, or `11β-HSD1` trials exist:
- `NCT03452475` (Phase 3, `COMPLETED`): Arterolane-piperaquine ± mefloquine vs. artemether-lumefantrine in Kenyan children (*P. falciparum*).
- `NCT00362050` (Phase 2, `COMPLETED`): RBx11160 dose-ranging study in *P. falciparum* malaria.
- `NCT02461186` (Phase 2/3, `WITHDRAWN`): Arterolane-PQP vs. DHA-PQP in Eastern Myanmar (*P. falciparum*).

---

## 4. Conclusion

**Verdict: `PK_LOW_EXPOSURE`.** At approved oral dosing (`150 mg`), high plasma protein binding (`93%`, `fu = 0.07`) limits unbound human `Cmax` to **`7.8–10.9 nM`**, compounded by rapid systemic clearance (`t1/2 = 2–4 h`), unquantified human `%F`, lack of demonstrated BBB penetration for CNS `11β-HSD1`, and absence of confirmed `11β-HSD1` potency.