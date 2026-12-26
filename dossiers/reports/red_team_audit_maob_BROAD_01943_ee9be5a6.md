<!-- task_key=red_team_audit:maob_BROAD_01943 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Clinical & PK Audit: Gemigliptin (`maob_BROAD_01943`) vs MAO-B

## 1. Executive Critique of Prior Verdict
- **Prior Verdict:** `UNCERTAIN_NEEDS_DATA` (`-11.364 kcal/mol` MAO-B consensus docking; MD `STABLE_BINDER`, mean RMSD `1.161 Å`).
- **Red-Team Verdict:** **`DOWNGRADE_RISK`** — **Do NOT allocate additional GPU MD compute** prior to wet-lab validation.
- **Core Rationale:** While gemigliptin (`CHEMBL3707235`, PubChem CID `11953153`, CAS `911637-19-9`) is a clinically launched oral drug with true MAO-B repurposing novelty and good systemic oral bioavailability (`%F > 63%`), its **primary on-target DPP-4 potency (`IC50 ≈ 10.3 nM`, plus ~2× more potent active metabolite `LC15-0636`)**, **low unbound plasma ceiling at standard dosing (`~64–102 nM` at 50 mg QD)**, and **unfavorable physicochemical profile for passive BBB penetration (`XLogP = 0.7`, `MW = 489.4` Da)** create a severe CNS exposure and therapeutic-window bottleneck compared with established CNS-penetrant MAO-B inhibitors (e.g., selegiline, rasagiline). Note also a metadata discrepancy in the prior record: ChEMBL `CHEMBL3707235` lists `max_phase: 3.0` and `oral: False` with `0` bioactivities, whereas clinically gemigliptin (`Zemiglo` / `LC15-0444`) is an approved **oral** 50 mg QD prescription tablet in South Korea and select markets.

---

## 2. PubMed & Target Novelty Check
- **Pre-fetched PubMed Novelty:** `[]` (0 hits).
- **Independent EuropePMC / Literature Verification:** Searching `("gemigliptin" OR "LC15-0444") AND ("MAO-B" OR "monoamine oxidase")` returned 5 broad reviews/unrelated studies (e.g., `PMID:35836811`, `PMID:40003982`) and **zero experimental reports** of gemigliptin inhibiting MAO-B or MAO-A. ChEMBL `CHEMBL3707235` contains `0` recorded bioactivity rows.
- **Conclusion:** Predicted MAO-B binding is **novel**, not a literature duplicate.

---

## 3. Oral Bioavailability, PK & Exposure Realism
- **Absorption & Metabolism:** High human oral bioavailability (**`%F > 63%`**), rapid absorption (`Tmax ≈ 1–2 h`), and dose-linear PK across `50–400 mg` (`PMID:41084226`, `PMID:32009778`, `PMID:32274380`, `PMID:36496349`). Hepatic metabolism occurs primarily via **CYP3A4** to the active metabolite **LC15-0636** (~2× DPP-4 inhibitory potency of parent), with balanced renal/hepatic clearance requiring no renal dose adjustment (`PMID:31733799`). No phytosome/liposomal delivery workaround is needed for systemic oral exposure.
- **Unbound Plasma `Cmax` vs Target Potency:**
  - Standard clinical regimen: **`50 mg` once daily** (`NCT03355014`, `NCT07396844`, `NCT01823133`).
  - Total plasma `Cmax` after 50 mg oral dosing: **`~62.7 ng/mL`** (`≈ 128 nM` at `MW 489.4` g/mol).
  - Plasma protein binding: **`20%–50%`** (`fu ≈ 0.50–0.80`) → **unbound plasma `Cmax ≈ 64–102 nM`**.
- **Exposure & BBB Reality Gap:**
  1. **On-target saturation ceiling:** Gemigliptin inhibits human recombinant **DPP-4 with `IC50 ≈ 10.3 nM`**. At `50 mg` QD, unbound `Cmax` (`64–102 nM`) already achieves ~6–10× DPP-4 `IC50`, near-maximally inhibiting systemic DPP-4 and altering GLP-1/GIP signaling. Unless gemigliptin inhibits MAO-B at **≤50–100 nM** (unverified), dose escalation is pharmacologically constrained.
  2. **CNS / BBB barrier:** For brain MAO-B (Parkinson/neuro-aging), `XLogP = 0.7`, `MW = 489.4` Da, and a polar primary-amine/difluoropiperidinone scaffold predict **low passive BBB permeability**, and no human CSF/brain PK data confirm CNS target engagement. Peripheral MAO-B (vascular/hepatic/cardiac; cf. `PMID:36377343`, `PMID:31496870`) remains accessible at `64–102 nM` unbound plasma levels.

---

## 4. Safety, Regimen Fit & Off-Target Risks
- **Systemic Safety Profile:** Zero FDA Black Box Warning (`bbw: 0` in ChEMBL), low hypoglycemia risk as monotherapy, and low clinical DILI incidence (preclinical models even suggest anti-fibrotic/anti-inflammatory hepatic/macrophage effects: `PMID:36377343`, `PMID:34124273`).
- **On-Target & Class Liabilities:** As a prescription DPP-4 inhibitor (`Zemiglo`), chronic daily administration in non-diabetic subjects drives continuous systemic incretin elevation and carries DPP-4 class warnings (rare pancreatitis, severe arthralgia, bullous pemphigoid, nasopharyngitis, hypoglycemia when combined with insulin/sulfonylureas). Furthermore, **MAO-A selectivity** is completely uncharacterized (non-selective MAO-A inhibition poses tyramine/serotonin toxicity risks).
- **Regimen Classification:** **`CHRONIC_DAILY_CANDIDATE`** for T2DM (`50 mg` QD), **but** carries significant **chronic on-target endocrine perturbation** and unverified CNS/MAO-A risk for non-diabetic MAO-B aging repurposing.

---

## 5. Lab & OTC Access
- **Identifiers:** `CAS 911637-19-9`, `PubChem CID 11953153`, `CHEMBL3707235` (`NCT02290301`, `NCT07399470`).
- **Access:** **Prescription-only** (`Zemiglo`, LG Life Sciences / LG Chem; approved in South Korea and select regional markets, not US FDA-approved and **not OTC**). Research-grade pure material is commercially available from chemical suppliers (e.g., MedChemExpress) for biochemical assays.

---

## 6. Recommended Gating Actions (Before Any Additional MD)
1. **Do not run further GPU MD** until wet-lab screening confirms potency: run a **human recombinant MAO-B `IC50` assay** (go/no-go threshold: **`IC50 ≤ 100 nM`** to match `Cmax,u ≈ 64–102 nM`).
2. **Mandatory counter-screen:** Run **human MAO-A `IC50`** alongside MAO-B (require ≥50–100× MAO-B selectivity) and **DPP-4** comparison (`10.3 nM`).
3. **BBB gate:** Run an **MDR1-MDCK efflux / passive permeability (`Papp`)** assay before considering any CNS aging indication.