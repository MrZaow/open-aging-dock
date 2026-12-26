<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01532 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: Droperidol (`BROAD_01532`) for 15-PGDH

**Candidate:** Droperidol (`BROAD_01532`, PubChem CID `3168`, CAS `548-73-2`, `CHEMBL1108`)  
**Physicochemical Properties:** MW `379.4` g/mol, XLogP `3.5`, 6 rotatable bonds; SMILES `O=C(CCCN1CC=C(n2c(=O)[nH]c3ccccc32)CC1)c1ccc(F)cc1`  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `CHEMBL1293255`), consensus docking `-10.0 kcal/mol`, `md_verdict`: `null`  
**Verdict:** **`PK_SAFETY_BLOCK`**

---

## 1. Human Dosing Regimen, Formulations & Bioavailability (`%F`)

* **Approved Formulations:** Droperidol is marketed exclusively as a **parenteral (IV/IM) solution** (e.g., Inapsine®). There is **no approved oral product** for chronic outpatient dosing.
* **Clinical Dosing Regimen (FDA Label & Acute Care):**
  * **FDA Label (PONV, second-line):** Maximum recommended initial adult dose is **2.5 mg IM or slow IV**, with optional supplemental **1.25 mg** doses; low-dose PONV prophylaxis commonly uses **0.625–2.5 mg IV** (PMID `7653830`).
  * **Acute Agitation (non-US / ED protocols):** **5–10 mg IM/IV** (PMID `27530285`).
* **Bioavailability (`%F`):**
  * **IV:** `100%`.
  * **IM:** Rapid, near-complete absorption ($t_{1/2,\text{abs}} \approx 5\text{ min}$, $k_a = 10\text{ h}^{-1}$; PMID `27530285`).
  * **Oral (`%F`):** Regulatory datasheets (Medsafe/HPRA) report an estimated oral bioavailability of **~75%** with variable absorption and hepatic first-pass metabolism, though oral formulations are not clinically approved.

---

## 2. Human Plasma PK, Unbound $C_{\max}$, Half-Life & BBB Penetration

* **Plasma Protein Binding:** **85%–90%** bound (Medsafe/HPRA datasheets), corresponding to unbound fraction **$f_u = 0.10\text{–}0.15$**.
* **Terminal Half-Life ($t_{1/2\beta}$):** **~2.0–3.0 hours** across studies:
  * **127 min (2.12 h)** after 5–15 mg IV ($V_{dss} = 103\text{ L}$, $CL = 732\text{ mL/min}$, linear kinetics; PMID `3179149`).
  * **3.0 h** (IQR `2.5–3.6 h`; $\alpha$ half-life `0.32 h`, $V_c = 73.6\text{ L}$, $CL = 41.9\text{ L/h}$) after 5–10 mg IM (PMID `27530285`).
* **Peak Plasma Concentration ($C_{\max}$, MW = `379.4` g/mol):**
  * **Low-dose IV (`0.02 mg/kg`, ~`1.5 mg`, PMID `30574300`):** Median total $C_{\max} = \mathbf{26.6\text{ ng/mL}}$ (range `14.5–85.9 ng/mL`) = **`70.1 nM`** total (range `38.2–226.4 nM`). Applying $f_u = 0.10\text{–}0.15$ gives **unbound $C_{\max,u} \approx \mathbf{7.0\text{–}10.5\text{ nM}}$** (range `3.8–34.0 nM`).
  * **Intranasal (`0.02 mg/kg`, PMID `30574300`):** Median total $C_{\max} = \mathbf{6.5\text{ ng/mL}}$ (range `2.6–8.0 ng/mL`) = **`17.1 nM`** total, **unbound $C_{\max,u} \approx \mathbf{1.7\text{–}2.6\text{ nM}}$**.
  * **Standard/High Parenteral (`2.5–10 mg` IV/IM):** Linear PK scaling (PMID `3179149`) across the therapeutic plasma range (`10–400 nM` total; PMID `10636190`) yields total $C_{\max} \approx 117\text{–}467\text{ nM}$, or **unbound $C_{\max,u} \approx \mathbf{12\text{–}70\text{ nM}}$**. A `10 mg` IM dose sustains plasma levels $\ge 5\text{ ng/mL}$ (`13.2 nM` total; ~`1.3–2.0 nM` unbound) for ~`7 h` (PMID `27530285`).
* **BBB Penetration:** High passive CNS penetration driven by lipophilicity (`XLogP 3.5`), MW `379.4`, and high $V_{dss}$ (`103 L`), distributing into brain and CSF with clinical CNS onset in **3–10 minutes** (FDA label).

---

## 3. Target Potency Comparison & ClinicalTrials.gov Check

* **15-PGDH (`CHEMBL1293255`) Potency:** No experimental 15-PGDH bioactivity is reported for droperidol (`CHEMBL1108`) in ChEMBL or PubMed; candidacy is purely computational (`-10.0 kcal/mol`). Unbound plasma exposures at FDA-labeled doses (`~7–18 nM` at `1.5–2.5 mg`) with a `2–3 h` half-life are unlikely to sustain high occupancy for an unoptimized micromolar/high-nanomolar docking hit, and any dose escalation is immediately blocked by cardiotoxicity.
* **ClinicalTrials.gov Audit:** Registered trials cover acute procedural/ED uses—`NCT00702442` (Phase 4, Completed, postoperative vomiting), `NCT03825198` (Phase 3), `NCT03618082` (Phase 3), `NCT05065567` (Phase 3, Terminated, cannabis hyperemesis), `NCT05172739` (Phase 4)—and acute geriatric postoperative delirium (`NCT05401058`, Terminated; `NCT05068180`, Phase 4, Unknown). **Zero trials** investigate chronic dosing, aging biology, or 15-PGDH inhibition.

---

## 4. Safety Block Rationale (`PK_SAFETY_BLOCK`)

Droperidol is disqualified from chronic aging repurposing due to severe, dose-limiting human safety liabilities at or below therapeutic exposures:
1. **FDA Boxed Warning (2001):** QT prolongation and potentially fatal **Torsades de Pointes (TdP)** reported even at or below `1.25–2.5 mg` doses in patients without prior risk factors. Contraindicated if QTc `> 440 ms` (males) or `> 450 ms` (females); requires baseline 12-lead ECG and `2–3 h` post-dose ECG monitoring; restricted to refractory PONV.
2. **Zero Safety Margin vs. hERG / $I_{Kr}$ Block:** In vitro `KCNH2` (hERG) $\text{IC}_{50} = \mathbf{32.2\text{ nM}}$ (`CHEMBL1108`, PMID `10636190`) and cardiac $I_{Kr}$ $\text{IC}_{50} = \mathbf{28\text{ nM}}$ directly overlap clinical unbound $C_{\max,u}$ (`7–70 nM`). In healthy volunteers, even **1 mg IV** caused a mean maximal placebo-adjusted QTcF prolongation ($\Delta\Delta\text{QTcF}$) of **25 ± 8 ms** (PMID `18648229`).
3. **Potent Off-Target CNS & Autonomic Toxicity:** Potent $\alpha_{1A}$-adrenergic blockade ($\text{IC}_{50} = 1.65\text{ nM}$, $K_i = 0.67\text{ nM}$, `CHEMBL1108`) driving hypotension, alongside central $D_2$ antagonism causing marked sedation, extrapyramidal symptoms, and delirium/fall risk in older adults, compounded by parenteral-only administration.