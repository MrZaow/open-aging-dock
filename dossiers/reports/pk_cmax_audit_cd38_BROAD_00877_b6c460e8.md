<!-- task_key=pk_cmax_audit:cd38_BROAD_00877 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Cabotegravir (`cd38_BROAD_00877`) -> CD38

**Verdict:** `PK_LOW_EXPOSURE`  
**Candidate:** Cabotegravir (`BROAD_00877`, PubChem CID `54713659`, CAS `1051375-10-0` / `1264720-72-0`, MW `405.4 g/mol`, XLogP `2.1`)  
**Target:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`)  
**In Silico Profile:** Consensus docking `-10.636 kcal/mol` (`STABLE_BINDER`)

---

## 1. Human Dosing Regimen & Oral Bioavailability (`%F`)

* **Oral Dosing (FDA Vocabria):** **30 mg once daily** (approved as a ~1-month oral lead-in to assess tolerability prior to long-acting intramuscular [IM] therapy or as short-term oral bridging; not approved as chronic oral monotherapy).
* **Long-Acting IM Regimen (FDA Apretude / Cabenuva):** **600 mg IM** (3 mL gluteal injection) every 8 weeks for PrEP (after initiation injections 1 month apart), or **400 mg IM q4w / 600 mg IM q8w** with rilpivirine for HIV-1 treatment.
* **Bioavailability (`%F`):** Absolute oral bioavailability in humans has **not been established** (no clinical IV reference study). Population PK (PopPK) modeling across oral and IM formulations estimates relative oral tablet bioavailability at **~75.6%** compared to long-acting IM administration.
* **Half-Life (`t1/2`):** Mean terminal half-life is **41 hours** (range 31–45 h) for 30 mg oral tablets, versus an absorption-limited apparent half-life of **5.6–11.5 weeks** for IM extended-release suspension.

---

## 2. Human Plasma `Cmax` (Total & Unbound) & BBB Penetration

| PK Parameter | Value (30 mg QD Oral Steady-State, FDA Vocabria Label) | Molar Equivalent (`MW = 405.4 g/mol`) |
| :--- | :--- | :--- |
| **Total `Cmax` (Geo. Mean)** | **8.0 µg/mL** (5th–95th pct: 5.3–11.9 µg/mL) | **19.73 µM** (**19,734 nM**; 5th–95th: 13.07–29.35 µM) |
| **Plasma Protein Binding (`PPB`)** | **>99.8%** (`fu < 0.002`) | — |
| **Unbound `Cmax` (`Cmax,u`)** | **< 16.0 ng/mL** (upper bound at `fu = 0.002`) | **< 39.5 nM** (**< 0.0395 µM**) |
| **CSF Penetration (IM 400–600 mg)** | **11–13 ng/mL** total CSF (`0.30%–0.34%` CSF/plasma ratio) | **27.1–32.1 nM total CSF** (PMID `31873746`) |

* **CNS / BBB Restriction:** In Letendre et al. (*J Antimicrob Chemother* 2020; PMID `31873746`), median total CSF concentrations in HIV-infected adults on maintenance IM cabotegravir were only **11 ng/mL** (q4w) and **13 ng/mL** (q8w), corresponding to a **0.30%–0.34%** CSF-to-plasma ratio driven by `>99.8%` plasma protein binding.

---

## 3. Target Potency Comparison (`CD38`) & Safety Context

* **Unbound Exposure vs. Plausible CD38 Potency:** Cabotegravir achieves low-nanomolar free levels sufficient for its native target (HIV-1 integrase, protein-adjusted `EC50` ~0.10 ng/mL or ~0.25 nM), **but** no experimental CD38 biochemical or cellular `IC50` exists for cabotegravir. For an unoptimized virtual docking hit (`-10.636 kcal/mol`), typical off-target enzymatic `IC50` values fall in the sub-micromolar to micromolar range (`0.1–10 µM`). Because `>99.8%` protein binding strictly caps steady-state unbound plasma `Cmax` at **`< 39.5 nM`** (with `0.30%–0.34%` CSF/plasma partitioning), peripheral and CNS free concentrations are **~2.5× to >250× below** typical unoptimized off-target potency thresholds.
* **Safety Considerations:** FDA labels (Vocabria/Apretude) carry warnings for **hypersensitivity reactions**, **hepatotoxicity** (liver chemistry monitoring recommended; discontinue if suspected), and **depressive disorders**. While chronic IM dosing is approved for PrEP in HIV-negative adults, systemic toxicity monitoring and the lack of chronic oral monotherapy approval further limit repurposing margin if higher exposures were ever attempted.

---

## 4. ClinicalTrials.gov & Aging / Senescence Evidence

* **Direct Aging / CD38 Trials:** Searching ClinicalTrials.gov (142 total cabotegravir studies) returned **0 trials** explicitly testing cabotegravir for `aging` or `CD38` modulation.
* **Older-Adult / Senescence-Adjacent Evidence:**
  * `NCT06646562` (*Long Acting Cabotegravir Plus Rilpivirine in People Living With HIV-1 Aged ≥ 60 Years for 24 Months*): evaluates long-acting safety/efficacy specifically in older adults (≥60 years) with HIV-1.
  * Other HIV PK/safety trials include `NCT00920296` (DDI study, Completed), `NCT01593046` (repeat-dose LA PK/safety, Completed), `NCT05660980` (pediatric PK, Active), `NCT06411223`, `NCT06657885`, and `NCT07703748`.
  * **Literature Note (PMID `42300985`):** A 2026 *Immunology* study reported that long-acting cabotegravir/rilpivirine reduced immune-activation and immune-senescence markers in people with HIV and CMV co-infection; however, this reflects viral suppression/antiretroviral switch effects in HIV rather than direct pharmacological CD38 inhibition.

---

## 5. Conclusion

**Verdict: `PK_LOW_EXPOSURE`.** Although oral cabotegravir (30 mg QD) reaches a high total `Cmax` (`8.0 µg/mL` / `19.73 µM`) with a 41-hour half-life, extreme plasma protein binding (`>99.8%`, `fu < 0.002`) restricts unbound plasma `Cmax` to **`< 39.5 nM` (`< 0.04 µM`)** and limits CSF partitioning to **`0.30%–0.34%`**. Without experimental proof of single-digit nanomolar CD38 inhibition (`IC50 < ~20–40 nM`), standard human dosing cannot plausibly achieve target engagement.