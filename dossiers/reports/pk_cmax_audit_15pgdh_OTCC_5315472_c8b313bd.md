<!-- task_key=pk_cmax_audit:15pgdh_OTCC_5315472 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical PK Audit: Bisdemethoxycurcumin (`15pgdh_OTCC_5315472`)

**Verdict:** `PK_LOW_EXPOSURE`  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `15pgdh`)  
**Candidate:** Bisdemethoxycurcumin (BDMC; PubChem CID `5315472`; CAS `33171-05-0` / `24939-16-0` / `22608-12-4`; MW `308.3 g/mol`; XLogP `3.3`; consensus docking `-10.367 kcal/mol`, MD `STABLE_EXPLICIT`)

---

## 1. Human Dosing Regimen & Oral Bioavailability (`%F`)
- **Regulatory Status:** No FDA or EMA prescription drug label exists; BDMC is an OTC nutraceutical constituent of *Curcuma longa* extracts, typically comprising **~3–10%** of standardized curcuminoid mixtures (alongside ~75–80% curcumin and ~15% demethoxycurcumin).
- **Typical Human Oral Dose:** Clinical and OTC trials administer **300–2,280 mg/day** of total curcuminoids (e.g., `570 mg` and `2,280 mg` in [PMID: 40487425](https://pubmed.ncbi.nlm.nih.gov/40487425/); `300 mg` TurmiPure Gold® in `NCT06300021`), delivering ~10–200 mg/day BDMC equivalent in standard supplements.
- **Oral Bioavailability (`%F`):** **Critically low (`<< 1%` for unconjugated parent BDMC)**. Although comparative human/in vitro analyses suggest BDMC has ~2.5-fold higher relative bioaccessibility than curcumin, poor aqueous solubility, high fecal excretion, and rapid intestinal/hepatic Phase II glucuronidation and sulfation leave systemic free parent exposure negligible ([PMID: 40487425](https://pubmed.ncbi.nlm.nih.gov/40487425/)).

## 2. Human Plasma `Cmax`, Protein Binding (`fu`), Half-Life & BBB Penetration
| PK Parameter | Unformulated / Piperine OTC | Enhanced Formulations (Micellar / Colloidal) | Evidence |
| :--- | :--- | :--- | :--- |
| **Unconjugated `Cmax`** | `< 2 nM` (free BDMC often `< LLOQ`, `< 0.1–1.0 ng/mL` / `< 0.3–3.2 nM`) | `6.7–38 nM` total unconjugated curcuminoids (NovaSOL® 570 mg; BDMC is a minor fraction) | [PMID: 40487425](https://pubmed.ncbi.nlm.nih.gov/40487425/) |
| **Total `Cmax` (incl. conjugates)** | `~10–30 ng/mL` (`~30–100 nM`, mostly inactive glucuronides/sulfates) | Up to ~7×–46× higher total AUC (`AQUATURM®`, `CHC`, `NovaSOL®`) | [PMID: 40732360](https://pubmed.ncbi.nlm.nih.gov/40732360/), [PMID: 24461029](https://pubmed.ncbi.nlm.nih.gov/24461029/), [PMID: 40487425](https://pubmed.ncbi.nlm.nih.gov/40487425/) |
| **Protein Binding (`fu`)** | `~0.06–0.12` (88–94% bound, primarily serum albumin) | `~0.06–0.12` | Curcuminoid plasma binding estimates |
| **Unbound `Cmax,u`** | **`< 0.12–0.24 nM` (`< 0.3 nM`)** | **`~0.4–4.6 nM`** (upper-bound transient peak if scaled to pure micellar curcuminoid exposure) | Derived from [PMID: 40487425](https://pubmed.ncbi.nlm.nih.gov/40487425/) |
| **`Tmax` & Persistence** | Rapid decline; `< LLOQ` in most subjects after `4 h` | `Tmax ~0.5–0.73 h` (micellar); detectable conjugates up to `12 h` (`AQUATURM®`) | [PMID: 40487425](https://pubmed.ncbi.nlm.nih.gov/40487425/), [PMID: 40732360](https://pubmed.ncbi.nlm.nih.gov/40732360/) |
| **BBB Penetration** | Negligible free CNS exposure at OTC doses | Measurable brain/hippocampal penetration in mice at `50–100 mg/kg` or with nanocarriers | [PMID: 42266508](https://pubmed.ncbi.nlm.nih.gov/42266508/), [PMID: 42939678](https://pubmed.ncbi.nlm.nih.gov/42939678/) |

- **Safety Note:** Chronic OTC use is broadly tolerated, though rare idiosyncratic hepatotoxicity (1–4 months onset) led the 2026 USP DSAEL EC review ([PMID: 42364655](https://pubmed.ncbi.nlm.nih.gov/42364655/)) to recommend liver-injury cautionary labeling on turmeric/curcuminoid monographs. Safety is not the primary block here; systemic free exposure is.

## 3. Unbound `Cmax` vs. Predicted Potency & ClinicalTrials.gov
- **Exposure-to-Potency Gap:** The docking consensus score (`-10.367 kcal/mol`, `STABLE_EXPLICIT`) corresponds to an idealized thermodynamic `Kd ≈ 25–35 nM` at 298–310 K, while experimentally validated BDMC enzymatic IC50s typically sit in the micromolar range (e.g., tyrosinase `12.5 ± 0.2 µM` in [PMID: 39423987](https://pubmed.ncbi.nlm.nih.gov/39423987/); ClpP `2.612 µg/mL ≈ 8.5 µM` in [PMID: 43192610](https://pubmed.ncbi.nlm.nih.gov/43192610/)). Unbound human `Cmax` (`< 0.3 nM` unformulated; `~0.4–4.6 nM` transient micellar upper bound) falls **10- to >100-fold below** even the optimistic `~30 nM` docking `Kd`, and **>1,000-fold below** typical micromolar biochemical IC50s. Moreover, literature primarily associates curcuminoids with transcriptional *induction* rather than direct enzymatic inhibition of 15-PGDH.
- **ClinicalTrials.gov Coverage:** Trials test multi-curcuminoid formulations rather than isolated BDMC:
  - **PK / Bioavailability:** `NCT06300021` (TurmiPure Gold®, Completed), `NCT01982734` (micelles, Completed), `NCT01925287` (micronized/micelles, Completed), `NCT05542394` (PK pilot, Completed).
  - **Aging / Neuro / Inflammation:** `NCT03085680` (*Curcumin and Function in Older Adults*, Phase 2/3, Completed), `NCT03289832` (skin aging/inflammation, Completed), `NCT00164749` & `NCT06470061` (Alzheimer's disease), `NCT06063486` (CCUS/low-risk MDS, Phase 2, Recruiting).

## 4. Conclusion & Formulation Workaround
**Verdict: `PK_LOW_EXPOSURE`.** Standard oral BDMC/curcuminoid supplementation fails to achieve pharmacologically meaningful unbound systemic or target-tissue concentrations (`< 0.3 nM` unbound `Cmax`). Advanced delivery systems (micellar `NovaSOL®`, colloidal `TurmiPure Gold®`, water-soluble `AQUATURM®`, or TPGS-PEG liposomes [PMID: 41605301](https://pubmed.ncbi.nlm.nih.gov/41605301/)) improve total absorption 7- to 46-fold, but unconjugated free parent spikes remain brief and sub-nanomolar to low-nanomolar—insufficient for chronic 15-PGDH engagement without medicinal-chemistry stabilization against Phase II conjugation.