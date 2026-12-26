<!-- task_key=pk_cmax_audit:ephx2_BROAD_02995 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: Netilmicin (`BROAD_02995`) for EPHX2

## 1. Compound & Target Identity
- **Candidate:** Netilmicin (`BROAD_02995`; PubChem CID `441306`; CAS `56391-56-1`; ChEMBL `CHEMBL1572`, sulfate salt `CHEMBL3989829`)
- **Physicochemistry:** MW `475.59 g/mol` (freebase), formula `C21H41N5O7`, XLogP `-4.2` (ALogP `-3.20`), PSA `199.73 Å²`, HBD `8`, HBA `12` (2 Lipinski Rule-of-5 violations).
- **Target:** Soluble epoxide hydrolase (`sEH / EPHX2`, `CHEMBL2409`), consensus docking `-7.374 kcal/mol` (`md_verdict: null`).
- **Experimental Target Evidence:** `0` bioactivity records for netilmicin against `CHEMBL2409` in ChEMBL (out of `1,393` total records for `CHEMBL1572`).

---

## 2. Human Dosing Regimen & Oral Bioavailability (`%F`)
- **Oral / OTC Dosing:** **None.** Like all aminoglycoside antibiotics, netilmicin is highly polar and polycationic (`XLogP -4.2`, `PSA 199.73 Å²`), resulting in **negligible oral bioavailability (`%F ~ 0%` / `<1%`)** and no systemic activity by mouth (`PMID:7521830`, `PMID:14671426`).
- **Clinical Dosing Regimens:** Approved exclusively for **parenteral (IV infusion / IM injection)** use in severe Gram-negative infections and **topical ophthalmic** formulations (`PMID:39434544`, `PMID:40551245`, `NCT02973880`).
  - Typical adult systemic dose: **1.5–3 mg/kg IM/IV every 8–12 h** (total `4–6.5 mg/kg/day`, or single daily `6 mg/kg/day` IV regimens in clinical studies; `PMID:7325637`, `PMID:7112061`, `PMID:11775826`, `PMID:16028643`).

---

## 3. Human PK Parameters (`Cmax`, `fu`, `t1/2`, BBB Penetration)
| Parameter | Oral Route | Parenteral Route (IV / IM) | Reference |
| :--- | :--- | :--- | :--- |
| **Bioavailability (`%F`)** | **~0% (negligible)** | Rapid/complete IM (~100% IV) | `PMID:7521830` |
| **Protein Binding (`fu`)** | `fu >= 0.90` (<10% bound) | `fu >= 0.90` (<10% bound) | `PMID:7521830` |
| **Total `Cmax`** | **~0 µg/mL (~0 µM)** | **3–10 µg/mL** (1.5–3 mg/kg); up to **27.2 mg/L** (6 mg/kg q24h IV) | `PMID:7112061`, `PMID:11775826` |
| **Unbound `Cmax,u`** | **~0 µM (0 nM)** | **~5.7–21.0 µM** (standard); transient **~51–57 µM** (6 mg/kg IV) | `MW 475.59 g/mol` (`1 µg/mL = 2.103 µM`) |
| **Elimination `t1/2`** | N/A | **2.0–2.5 h** (normal renal function; `1.99–2.2 h`, gamma `36.9 h`, up to `42 ± 10 h` anephric) | `PMID:520400`, `PMID:699461` |
| **BBB / CSF Penetration** | Negligible | **Poor / meagre (<5%)** even with inflamed meninges; requires intraventricular dosing for CNS levels | `PMID:7521830`, `PMID:1565167`, `PMID:6369087` |

---

## 4. Target Exposure vs. Potency & Safety Assessment
- **PK/PD & Compartmental Mismatch:**
  - Under oral dosing, unbound human `Cmax,u` is **~0 µM**, failing to reach any plausible off-target IC50 for EPHX2.
  - Although acute IV/IM dosing yields transient extracellular plasma `Cmax,u` of **~5.7–21.0 µM**, netilmicin is confined predominantly to extracellular fluid (`PMID:7521830`) and exhibits negligible passive membrane/BBB permeability (`PSA 199.73 Å²`). Because sEH/EPHX2 is an **intracellular (cytosolic/peroxisomal)** enzyme and a key CNS/vascular aging target, intracellular and brain target engagement are severely constrained even at parenteral peaks.
  - Furthermore, with a short `t1/2` of **~2.2 h**, maintaining continuous target coverage would require frequent parenteral dosing or high troughs.
- **Severe Class-Wide Safety Block (Aminoglycoside Boxed Warnings):**
  - **Nephrotoxicity:** Reversible proximal tubular injury (serum creatinine rise, azotemia), strongly linked to cumulative dose, duration **>7 days** (`PMID:7325637`), and sustained serum trough concentrations **>2 µg/mL (`>4.2 µM`)** (`PMID:7521830`).
  - **Irreversible Ototoxicity:** Cochlear (hearing loss) and vestibular toxicity that is frequently permanent and can occur even at therapeutic levels in carriers of mitochondrial *MT-RNR1* (m.1555A>G) variants.
  - **Neuromuscular Blockade:** Risk of respiratory paralysis, particularly with neuromuscular blockers or myasthenia gravis.
  - Chronic systemic dosing for aging/geroprotection is strictly contraindicated; clinical guidelines mandate short courses and Therapeutic Drug Monitoring (TDM).

---

## 5. ClinicalTrials.gov Check
Only **4** trials are registered for netilmicin, all acute/topical anti-infective studies and **none** investigating aging, longevity, or EPHX2:
- `NCT02973880` (Phase 3, Completed) — Topical ocular anti-inflammatory/antibiotic gel after cataract extraction.
- `NCT02701595` (Phase 3, Completed) — Oral switch in streptococcal left-sided endocarditis.
- `NCT02099240` (Early Phase 1, Terminated) — Early switch to oral therapy in osteomyelitis.
- `NCT01559753` (Phase 4, Completed) — 8 vs. 15 days antibiotic treatment in ventilator-associated pneumonia.

---

## 6. Conclusion
**Verdict: `PK_SAFETY_BLOCK`** — Netilmicin has **~0% oral bioavailability** (`Cmax,u ~ 0 µM` orally), **poor BBB and intracellular penetration** (`PSA 199.73 Å²`), and **severe dose- and duration-limiting systemic toxicities** (cumulative nephrotoxicity, irreversible ototoxicity, neuromuscular blockade) that prohibit chronic systemic administration for EPHX2 modulation in aging.