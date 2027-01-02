<!-- task_key=atlas_expansion:rx:endocrine_bone_muscle:w8 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 8 Scope & Deduplication Summary

This expansion identifies **12 genuinely novel off-patent Rx generics** targeting the `endocrine_bone_muscle` theme (bone mineral density, antiresorptive/PTH-VDR signaling, skeletal muscle mass/sarcopenia, wasting/cachexia, adrenal steroidogenesis, pituitary prolactin regulation, tissue-selective estrogen signaling, and postmenopausal endocrine health). None overlap with `existing_sample` (including `Maxacalcitol`, `Androstanolone`, `Dydrogesterone`, `Diazoxide`, or `Formoterol`) or common wave 1–7 core staples (e.g., alendronate, risedronate, zoledronate, raloxifene, tamoxifen, testosterone, estradiol, calcitriol, alfacalcidol, cabergoline, bromocriptine, oxandrolone, nandrolone, spironolactone).

All 12 primary PMIDs were verified live against NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and full `efetch.fcgi` XML abstracts).

### Mechanistic Clusters

- **Bisphosphonates & Bone Turnover (3):**
  - **Minodronate** (`33019463`): 3rd-gen oral nitrogen-containing bisphosphonate (MHLW generics in Japan); lowers vertebral fracture incidence vs comparators.
  - **Neridronate** (`18946626`; corroborated by ADT bone-loss RCT `15476575`): intermittent IM aminobisphosphonate (foundational patent expired; EU/Italy market; newer method patents exist for CRPS, so scope should remain metabolic bone/BMD).
  - **Tiludronate** (`9307742`): 1st-gen non-nitrogen bisphosphonate (distinct ATP-analog osteoclast mechanism; human patents long expired, narrow commercial supply).
- **Calcium-Sensing & VDR/PTH Axis (3):**
  - **Eldecalcitol** (`31087185`; corroborated by postural balance RCT `32719981`): active vitamin D3 analog (ED-71) with MHLW/authorized generics in Japan, improving BMD over alfacalcidol without supplementation.
  - **Cinacalcet** (`19261825`): globally generic oral calcimimetic (CaSR positive allosteric modulator) suppressing PTH and serum alkaline phosphatase.
  - **Paricalcitol** (`9808145`): AB-rated US/EU/JP generic selective VDR activator (`19-nor-1α,25-(OH)2D2`), distinct from `Maxacalcitol`.
- **Skeletal Muscle, Wasting & Cachexia (2):**
  - **Oxymetholone** (`12388137`): off-patent scheduled oral androgen demonstrating substantial LBM and 1-RM strength gains in older men aged 65–80 yr; requires hepatic (ALT) and lipid (HDL) monitoring.
  - **Megestrol Acetate** (`23543530`): globally generic progestin improving appetite and weight in anorexia-cachexia; note Cochrane evidence of increased edema, thromboembolism, and mortality.
- **Hormone-Axis & Receptor Modulators (4):**
  - **Toremifene** (`20723926`): FDA-approved generic chlorinated SERM reducing vertebral fractures and improving BMD/lipids during ADT, with elevated VTE risk.
  - **Metyrapone** (`40966724`): off-patent 11β-hydroxylase inhibitor (no active FDA Orange Book patents; no US ANDA yet) achieving sustained urinary free cortisol normalization in endogenous Cushing's syndrome.
  - **Quinagolide** (`36761195`): non-ergot selective D2 dopamine agonist (off-patent EU/UK, though branded UK supply was discontinued) normalizing prolactin and downstream gonadal/bone axis.
  - **Estriol** (`39388913`): globally off-patent weak endogenous estrogen widely marketed in EU/Japan, reducing postmenopausal UTI incidence and improving vaginal pH at ultra-low local doses.

### Key Safety & Regulatory Notes for Downstream Dossiers

Candidates excluded after verification included **tiratricol** (active *Emcitate* patents extending to 2045), **trilostane** (human market withdrawal in US/UK), and **dienogest** as a bone-sparing agent (2026 meta-analysis `41855532` reported modest BMD declines at 6–12 months). Prioritize safety callouts on hepatotoxicity/HDL suppression (`Oxymetholone`), thromboembolism (`Toremifene`, `Megestrol Acetate`), adrenal insufficiency (`Metyrapone`), and regional generic availability (`Minodronate`, `Eldecalcitol`, `Neridronate`, `Quinagolide`).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Minodronate",
      "pmid": "33019463",
      "rationale": "Third-generation oral bisphosphonate with generic equivalents approved in Japan (MHLW). In a 2020 systematic review and meta-analysis (13 studies, n=3,740), minodronate reduced vertebral fracture incidence (RR 0.520, 95% CI 0.363–0.744)"
    },
    {
      "name": "Neridronate",
      "pmid": "18946626",
      "rationale": "Aminobisphosphonate with expired foundational composition patents used in Europe/Italy (note newer method-of-use patents apply to CRPS, not BMD). A 2008 Phase II RCT (n=188 postmenopausal women) showed 12 months of IM neridronate"
    },
    {
      "name": "Tiludronate",
      "pmid": "9307742",
      "rationale": "First-generation non-nitrogen bisphosphonate (long off-patent human molecule with narrow commercial supply) acting via osteoclast ATP-analog cytotoxicity. A 1997 double-blind multicenter placebo-controlled RCT in Paget's disease of bone"
    },
    {
      "name": "Eldecalcitol",
      "pmid": "31087185",
      "rationale": "Active vitamin D3 analog (ED-71) with generic and authorized generic approvals in Japan (MHLW), mechanistically distinct from maxacalcitol. In a 2019 double-blind multicenter RCT (n=265), 0.75 μg/day eldecalcitol increased lumbar spine"
    },
    {
      "name": "Cinacalcet",
      "pmid": "19261825",
      "rationale": "Globally off-patent oral calcimimetic (CaSR positive allosteric modulator) regulating PTH and mineral-bone metabolism. A pooled post hoc analysis of three 26-week Phase III RCTs plus extension (n=890 hemodialysis patients with secondary"
    },
    {
      "name": "Paricalcitol",
      "pmid": "9808145",
      "rationale": "Selective vitamin D receptor activator (19-nor-1α,25-dihydroxyvitamin D2) with AB-rated generic versions available in major markets. Double-blind clinical trials in secondary hyperparathyroidism demonstrated a 60% reduction in PTH while"
    },
    {
      "name": "Oxymetholone",
      "pmid": "12388137",
      "rationale": "Off-patent, scheduled oral anabolic-androgenic steroid targeting androgen receptors in skeletal muscle. In a 2003 double-blind RCT in 31 older men (65–80 yr), 50 or 100 mg/day for 12 weeks increased lean body mass (+3.3 and +4.2 kg vs 0.0"
    },
    {
      "name": "Toremifene",
      "pmid": "20723926",
      "rationale": "Chlorinated SERM with FDA-approved generic tablets available. In a 2-year Phase III double-blind placebo-controlled RCT (n=1,284 men on androgen deprivation therapy), 80 mg/day toremifene cut new vertebral fractures from 4.9% to 2.5% (50%"
    },
    {
      "name": "Metyrapone",
      "pmid": "40966724",
      "rationale": "Off-patent adrenal 11β-hydroxylase inhibitor (no active FDA Orange Book patents, though no US ANDA is approved yet) directly suppressing cortisol synthesis. The 2025 prospective multicenter PROMPT trial (n=49 evaluable adults with"
    },
    {
      "name": "Quinagolide",
      "pmid": "36761195",
      "rationale": "Non-ergot selective dopamine D2 receptor agonist (off-patent in EU/UK, though branded Norprolac was discontinued in the UK) normalizing pituitary prolactin and downstream gonadal axes."
    },
    {
      "name": "Estriol",
      "pmid": "39388913",
      "rationale": "Globally off-patent weak endogenous estrogen widely prescribed in EU/Japan for postmenopausal endocrine health. In a 2024 multicenter double-blind placebo-controlled RCT across 28 Spanish sites (n=108 postmenopausal women), ultra-low-dose"
    },
    {
      "name": "Megestrol Acetate",
      "pmid": "23543530",
      "rationale": "Globally off-patent synthetic progestin prescribed for anorexia-cachexia and wasting syndromes. A 2013 Cochrane systematic review and meta-analysis (35 RCTs, n=3,963 effectiveness"
    }
  ]
}
```