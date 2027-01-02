<!-- task_key=evidence_refresh:otc:self_emulsifying_omega_3_ethyl_esters_aquacelle:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh — Self-Emulsifying Omega-3 Ethyl Esters (AquaCelle)

**Verdict: CONFIRMED (Tier 2 retained)**

Live NCBI PubMed surveillance (`esearch`/`esummary`/`efetch`, 2024–2027 window) confirms that **no new human randomized controlled trials (RCTs), chronic supplementation/Omega-3 Index trials, or AquaCelle-specific regulatory safety alerts** have been published since the indexed baseline. The two landmark 2026 safety and regulatory publications are already included in `current_pmids`, and newly identified 2024–2025 formulation literature reinforces existing Tier 2 caveats rather than altering the tier or core verdict.

#### 1. Baseline Evidence Still Anchoring Tier 2
- **AquaCelle human PK (`PMID 31637467`, *Eur J Nutr* 2020):** Single-dose randomized double-blind study (680 mg oil: 272 mg EPA EE + 204 mg DHA EE) under low-fat conditions; instant emulsification (43 μm mean diameter) yielding **3.7-fold Cmax** and **7.1-fold AUC0–24h** for total EPA+DHA versus unformulated EE control.
- **Related SEDDS clinical context:** PhytoMarineCelle (`PMID 38752112`, *Food Sci Biotechnol* 2024, n=65) showed 3.1- and 3.2-fold greater AUC at 500 mg and 1000 mg (p<0.05), but no significant gain at 300 mg (1.6-fold). The four MND-2119 (Japan prescription self-emulsifying EPA EE) studies remain the complete indexed PubMed set (`PMID 35871058`, `PMID 36202740`, `PMID 36205347`, `PMID 37532570`); no new MND-2119 publications were found.
- **Already-indexed 2026 safety & regulatory anchors:**
  - **`PMID 42517224` (Abuknesha, *Circ Arrhythm Electrophysiol* Aug 2026):** Updated meta-analysis of 35 RCTs (37 datasets; n=114,592; ≥500 mg/d EPA/DHA, ≥12 months, age ≥50). Increased new-onset AF risk occurred **only** in high-CVD-risk patients receiving >1,500 mg/d EPA/DHA (OR 1.43, 95% CI 1.14–1.79; ARD 0.8%, 0.40%–1.1%). Low-dose and low-risk strata were null (OR 1.07, 1.06, 1.03), superseding smaller 8-RCT meta-analyses such as `PMID 39617283` (2025, RR 1.24).
  - **`PMID 41542352` (EFSA NDA Panel, *EFSA J* Jan 2026):** Retained the **1 g/day** safe level of intake for supplemental DHA alone (EPA/DHA ratio <0.3) across all population groups based on spontaneous bleeding risk (applying to TG, EE, and PL forms; no formal UL established due to insufficient dose-response data).

#### 2. Newly Verified PubMed References (Added to `new_pmids`)
- **`PMID 39736417` (Alijani et al., *Prog Lipid Res* Jan 2025 — Review):** Evaluates acute vs. chronic human EPA/DHA bioavailability (isolated chemical form order: NEFA > PL > rTAG > unmodified TAG > EE) and notes that **acute single-dose absorption gains often fail to translate into long-term chronic biomarkers**, underscoring the key data gap for AquaCelle.
- **`PMID 41338948` (Sinclair et al., *Asia Pac J Clin Nutr* Dec 2025 — Review):** Across 21 postprandial studies (36 treatments including emulsified EE), **65% of treatments showed AUC CV >50%**, indicating high inter-individual postprandial variability independent of lipid chemical form or emulsification.
- **`PMID 39770120` (Pardo de Donlebún et al., *Molecules* Dec 2024 — *In Vitro* Study):** The sole new PubMed hit explicitly citing AquaCelle; in a preterm infant *in vitro* digestion model, an enzymatic glycerolysis product achieved higher bioaccessibility (>80% micellar phase, <14% oily phase) than an emulsion containing Formulaid, AquaCelle, and human milk. Does not alter adult OTC supplementation evidence, but informs matrix-dependent performance.
- **`PMID 40263835` (Abdelhafez et al., *Food Res Int* May 2025 — Review):** Synthesizes oral n-3 PUFA formulation strategies, including self-emulsifying systems, micro-/nano-emulsions, and GI digestibility design factors.

#### 3. Additional Context Monitored (Not Added to `new_pmids`)
- `PMID 39299684` (Schmieta et al., *Lipids* Jan 2025, n=12 crossover): single-dose pure EPA EE (2.2 g) yielded 2.4-fold higher iAUC0–72h than DHA EE (2.3 g; 2461±279 vs. 1021±170 μg/mL, p<0.001).
- `PMID 42144851` (*Pharmacol Res Perspect* Jun 2026; 25 RCTs, n=25,578, search cutoff Dec 2021): neutral MACE and AF/POAF estimates with moderate combined EPA+DHA.
- No AquaCelle-specific FDA or EFSA adverse-event alerts were identified; monitoring remains focused on high-dose (>1,500 mg/d) EPA/DHA use in high-CVD-risk populations.

#### 4. Conclusion
Evidence tier **Tier 2** remains accurate: acute fasted/low-fat PK enhancement for omega-3 EE with AquaCelle is supported by human RCT data, while chronic clinical/Omega-3 Index superiority remains unestablished. No atlas copy rewrite is warranted.

```json
{
  "new_pmids": [
    "39736417",
    "41338948",
    "39770120",
    "40263835"
  ]
}
```