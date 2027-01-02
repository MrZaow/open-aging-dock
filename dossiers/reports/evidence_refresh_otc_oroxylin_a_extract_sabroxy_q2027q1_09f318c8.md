<!-- task_key=evidence_refresh:otc:oroxylin_a_extract_sabroxy:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Verdict: CONFIRMED (Tier 3)

**Scope:** 90-day PubMed & ClinicalTrials.gov living-evidence watch for **Oroxylin A Extract (Sabroxy)** (`oroxylin_a_extract_sabroxy`, OTC) as of January 2, 2027.

#### 1. Human Clinical Trials & Reviews
- **No newly published human RCTs or meta-analyses** supersede the existing Tier 3 evidence base: the 12-week, N=82 Sabroxy® cognitive RCT (500 mg twice daily vs placebo, PMID `34531736`, *Front Aging Neurosci* 2021) and the Phase I SAD/MD/food-effect safety and PK trial of purified oroxylin A tablets in healthy Chinese volunteers (no DLTs/SAEs/deaths; higher GI AEs during multiple dosing vs single dosing; PMID `40903694`, *Clin Transl Oncol* 2026 Mar — already cited).
- **Newly added systematic review — PMID `41154001`** (*Foods*, 2025 Oct 10): PRISMA synthesis of 185 *Oroxylum indicum* articles (2010–2025) highlighting key flavonoids (baicalein, baicalin, oroxylin A, chrysin, oroxin A/B) and explicitly concluding that human clinical trials, standardized preparations, dose-response data, and long-term safety assessments remain major evidence gaps.
- **Oncology clinical pipeline unchanged:** No published Phase Ib/IIa efficacy/safety readouts were identified for oral oroxylin A tablets in hepatocellular carcinoma (background review already tracked under PMID `40653321`).

#### 2. Key Upcoming Trial Watch (ClinicalTrials.gov)
- **`NCT07220694` (Priority watch):** *Effects of Sabroxy® Supplementation on Insulin Resistance and Cognitive Function in Adults With Mild Cognitive Impairment and Insulin Resistance* — randomized, quadruple-masked, parallel-group 8-week trial of Sabroxy® formulated with BioPerine® vs placebo (primary endpoint: change in HOMA-IR; actual enrollment N=140). Status is **COMPLETED** (started 2026-04-27; primary completion 2026-06-28; last updated 2026-12-17), with **`hasResults=false`** and no linked publication yet. Re-evaluate tier once peer-reviewed or registry results post.
- **`NCT07189754`:** Historical completed trial registration (N=70, started 2020-11-02, primary completion 2021-02-08, last updated 2025-09-24; `hasResults=false`), no new readout.

#### 3. Safety, Toxicology & Regulatory Alerts
- **Regulatory scan:** No official FDA safety alerts/warning letters or EFSA hepatotoxicity warnings specifically targeting Sabroxy®, oroxylin A, or *Oroxylum indicum* were identified through 2026.
- **Already-tracked toxicology:** PMID `40394874` (*Toxicol Mech Methods*, 2025 Oct) appeared in the pre-fetched feed but is already present in `current_pmids` (excluded from `new_pmids`).
- **New preclinical safety/pharmacology context (non-alert, supportive/mechanistic):**
  - **PMID `39881662`** (*Drug Chem Toxicol*, 2025 Sep): OECD 420/424 acute oral toxicity (up to 2,000 mg/kg b.wt) and 28-day subacute neurotoxicity evaluation of a flavonoid-enriched *O. indicum* leaf fraction in Sprague-Dawley rats reported no deaths, organ histopathology lesions, or neurological deficits. *(Different plant part/fraction than Sabroxy® bark extract.)*
  - **PMID `40102927`** (*Thromb J*, 2025 Mar 18): Preclinical mechanistic finding that oroxylin A suppresses collagen-induced GPVI platelet activation via SHP-2 and reduces FeCl₃-induced arterial thrombosis, with less bleeding risk than aspirin in tested models. Worth noting as a theoretical antiplatelet/pharmacodynamic interaction consideration, not a human bleeding signal.
  - **PMID `41794265`** (*Biochem Pharmacol*, 2026 Jun): Murine sepsis-associated coagulopathy study showing oroxylin A targets ALOX12-mediated lipid peroxidation, restoring platelet counts and normalizing PT/APTT/D-dimer in vivo (preclinical only).

#### 4. Screening Disposition of Remaining Pre-Fetched & Live Hits
Excluded from `new_pmids` as non-clinical/indirect: `40394874` (duplicate of existing PMID), `40243521` (SH-SY5Y in vitro leaf extract), `39861577` (root review), `40650064` (polyherbal in vitro/in silico), `40192040` (*Scutellaria* HIV docking), `38616754` (*Scutellaria* in silico fibrosis), `38338331` (*S. lateriflora* in vitro), `40991455` (rat root-bark methanol extract hepatorenal model, 2026), and `41208870` (rat *Oroxyli* seed extract PK method, 2025).

#### 5. Conclusion
Existing **Tier 3** classification and safety framing remain accurate. Four verified 2025–2026 PMIDs (`41154001`, `40102927`, `39881662`, `41794265`) are queued for citation enrichment; monitor `NCT07220694` for posted results in the next 90-day cycle.

```json
{
  "new_pmids": [
    "41154001",
    "40102927",
    "39881662",
    "41794265"
  ]
}
```