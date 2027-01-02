<!-- task_key=evidence_refresh:otc:green_mandarin_narirutin_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (2024–2026 Watch)

**Verdict: CONFIRMED (Tier 3 retained)** — As of 2027-01-02, live NCBI PubMed screening across `narirutin`, `putgyul`, `green mandarin`, and `Citrus unshiu` found **no new standalone human RCT, meta-analysis, systematic review, or clinical safety alert** for Green Mandarin Narirutin Extract.

#### 1. Anchor Human Evidence (Already Indexed)
- **Skin Aging (`PMID 35405965`, 2022, *Nutrients*, RCT):** Remains the sole dedicated human RCT evaluating oral green mandarin (putgyul, *Citrus unshiu* Marcov.) extract standardized to narirutin (300 mg/day, 12 weeks). Periorbital wrinkle depth (p = 0.011), volume (p = 0.009), and roughness (p = 0.004) improved versus placebo, with no PTE-associated adverse reactions reported. An all-time PubMed query for `(putgyul OR "green mandarin") AND (skin OR wrinkle* OR clinical OR human OR safety)` returned only this trial and one 2017 preclinical study (`PMID 28946661`).
- **Mood / BDNF (`PMID 42382031`, 2026 epub Jun 25, *Prev Nutr Food Sci*, pilot RCT):** Whole *Citrus unshiu* fruit (2 fruits/day, n = 13 vs n = 13, 8 weeks). Primary linear mixed-effects group-by-time interaction for serum BDNF was null; exploratory unadjusted within-group change increased from Week 4 to Week 8 (median +0.636 ng/mL vs −2.453 ng/mL for Weeks 0–4), with POMS2 improvements in Depression-Dejection and Vigor-Activity change scores. Already indexed in `current_pmids`; does not alter the extract's tier.

#### 2. New 2024–2026 PubMed Additions (`new_pmids`)
- **Preclinical skin aging (`PMID 40612521`, 2025, *Toxicol Res*):** Immature *C. unshiu* peel ethanol extract attenuated UVB-induced ROS, senescence-associated β-gal activity, G1 arrest, MMP-1/2/9 expression, and apoptosis via JNK/SEK signaling in human HaCaT keratinocytes.
- **Preclinical skin matrix (`PMID 38736727`, 2024, *Cytotechnology*):** Immature mandarin orange extract upregulated hyaluronic acid synthase expression and hyaluronic acid output in human skin fibroblasts and keratinocytes (seasonal hesperidin and narirutin quantified; authors note hesperidin as likely contributor).
- **Confounded *C. unshiu* combination RCT (`PMID 38398818`, 2024, *Nutrients*):** 12-week double-blind RCT (n = 105 overweight adults, BMI 25–30 kg/m²) testing a *Crataegus pinnatifida* leaf + *Citrus unshiu* peel extract mixture (280 mg or 400 mg tid vs placebo). DXA/BIA fat %, body weight, BMI, and leptin decreased; high dose lowered triglycerides and VLDL in per-protocol analysis, with no adverse events reported. Multi-ingredient design precludes attributing effects to narirutin alone.
- **Confounded *C. unshiu* combination RCT (`PMID 41960680`, 2026, *Food Funct*):** Human trial (n = 30) plus rat studies of a *Citrus unshiu* fermented vinegar + *Hovenia dulcis* fruit extract + glucose formulation showing lower blood ethanol and acetaldehyde vs placebo (p < 0.05). Fermented multi-ingredient blend; not standalone narirutin extract.

Other 2026 preclinical/review entries noted for completeness (not added to `new_pmids` to keep citations focused): `PMID 42905002` (mouse exercise-fatigue study showing microbiota-dependent narirutin effects), `PMID 42790148` (osteoarthritis chondrocyte/mouse USP15–KEAP1–ferroptosis study), and `PMID 42939794` (mandarin bioactive review).

#### 3. Safety, Interactions & Scope Caveat
No new PubMed-indexed human hepatotoxicity, DILI, adverse-event case reports, or clinical OATP-interaction studies appeared in 2024–2026. Existing cautions remain warranted: in vitro OATP inhibition by narirutin (`PMID 33210911`), co-occurrence of trace synephrine in *C. unshiu* peel (`PMID 30934724`), toxicity profiling limits (`PMID 29274356`), and absence of >12-week standalone extract safety data. *Verification note:* non-PubMed web search was temporarily rate-limited (HTTP 429) during this run, so regulatory notices outside PubMed indexing (e.g., FDA/EFSA bulletins) were not independently polled.

```json
{
  "new_pmids": [
    "40612521",
    "38736727",
    "38398818",
    "41960680"
  ]
}
```