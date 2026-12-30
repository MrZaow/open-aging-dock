<!-- task_key=atlas_expansion:rx:endocrine_bone_muscle:w2 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 2 Expansion Summary — Endocrine, Bone Density & Sarcopenia (Rx)

This wave adds **12 novel off-patent prescription generics** covering distinct hormonal, mineral-bone, GH/IGF-1, cortisol-antagonist, telomere-modulating, and muscle/anabolic mechanisms not represented in the 30-item `existing_sample` or core longevity staples. Every candidate is paired with a **live-verified human PubMed PMID** fetched via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and full `efetch.fcgi` XML abstracts).

| Candidate | Mechanism / Axis | Generic Market Status | Verified PMID & Evidence | Key Caveat / Risk |
| :--- | :--- | :--- | :--- | :--- |
| Cinacalcet | CaSR agonist (calcimimetic) | FDA/EMA off-patent generic | 19261825 (CJASN 2009, n=890 pooled Phase 3) | Post hoc total AP (not bone-specific); hypocalcemia risk |
| Alfacalcidol (1-Alpha-Hydroxyvitamin D3) | Active vitamin D prodrug | EU/UK/JP/CA generic (not FDA-approved) | 14728632 (JAGS 2004, n=378 RCT) | Overall fall OR NS; significant only in calcium >512 mg/d post hoc subgroup |
| Paricalcitol | Selective VDR activator | FDA/EMA off-patent generic | 16316359 (Kidney Int 2005, n=220 pooled RCTs) | Dipstick proteinuria endpoint; CKD-focused trials |
| Disodium Clodronate | Non-nitrogenous bisphosphonate | EU/UK/CA generic (not FDA-approved) | 17042717 (JBMR 2007, n=5,579 ITT RCT) | Hip fracture HR 1.02 (NS); GI intolerance |
| Tibolone | STEAR hormone modulator | EU/UK/global generic (not FDA-approved) | 18703472 (NEJM 2008, n=4,538 RCT) | Stopped early for elevated stroke risk (RH 2.19) in older women |
| Toremifene Citrate | SERM | FDA/EMA off-patent generic | 22014807 (J Urol 2011, n=847 post hoc) | VTE risk concentrated in men aged ≥80 y |
| Salmon Calcitonin | Antiresorptive peptide hormone | FDA/EMA generic (injectable) | 25566730 (Osteoporos Int 2015, n=90 RCT) | Primary BV/TV NS; EU nasal withdrawn, injectable short-term only |
| Danazol | Attenuated synthetic androgen | FDA/EMA off-patent generic | 27192671 (NEJM 2016, n=27 Phase 1–2) | Uncontrolled study; liver-enzyme elevations (41%) & virilization |
| Cabergoline | Dopamine D2 agonist | FDA/EMA off-patent generic | 9467544 (JCEM 1998, n=64 open-label) | Non-randomized; high-dose valvular fibrosis precautions |
| Octreotide | Somatostatin receptor ligand | FDA/EMA generic (IR/LAR competition) | 39378125 (JCEM 2025, n=72 Phase 3) | ACROINNOVA 1 tested CAM2029 SC depot formulation |
| Mifepristone | Glucocorticoid/PR antagonist | FDA/EMA generic (US REMS) | 22466348 (JCEM 2012, n=50 open-label) | Hypokalemia, endometrial thickening, strict REMS access |
| Nandrolone Decanoate | 19-nor anabolic steroid | Off-patent globally (EU/national; limited US supply) | 9102059 (Osteoporos Int 1997, n=123 RCT) | Open-label arm; antagonism with calcitonin; androgenic risks |

### Mechanistic Differentiation & Curation Exclusions
- **No overlap with existing sample:** Avoids Calcitriol (replaced by prodrug Alfacalcidol and selective VDR agonist Paricalcitol), Zoledronic Acid (added non-amino bisphosphonate Disodium Clodronate), Raloxifene (added Toremifene Citrate), Transdermal Estradiol/Estriol/Micronized Progesterone (added STEAR Tibolone), Teriparatide (added Salmon Calcitonin), and Testosterone/Clomiphene (added Danazol and Nandrolone Decanoate).
- **Avoided wave-1 staples:** Excluded Alendronate, Risedronate, Finasteride, Dutasteride, Spironolactone, Levothyroxine, Losartan, Telmisartan, Pioglitazone, Acarbose, and SGLT2 inhibitors to reduce backlog duplication risk against the 52 unseen atlas slugs.
- **Safety/availability exclusions:** Excluded Strontium Ranelate (centralized EU authorization withdrawn April 2020 amid cardiovascular restrictions) and Doxercalciferol (prevented excessive clustering of vitamin D analogs).
- **Evidence balance:** Several trials report null primary outcomes or open-label/post hoc designs (noted explicitly per entry) and are suitable for nuanced OpenAgingLab evidence grading alongside hard-endpoint RCTs (Clodronate, Tibolone).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Cinacalcet",
      "pmid": "19261825",
      "rationale": "Off-patent FDA/EMA calcimimetic (CaSR agonist) that lowers parathyroid hormone and bone-turnover-linked alkaline phosphatase in CKD-MBD; in a post hoc pooled analysis of Phase 3 double-blind RCTs (n = 890 hemodialysis patients), ≥20% total"
    },
    {
      "name": "Alfacalcidol (1-Alpha-Hydroxyvitamin D3)",
      "pmid": "14728632",
      "rationale": "Off-patent EU/UK/Japan/Canada active vitamin D prodrug (not FDA-approved) bypassing renal 1α-hydroxylation; in a 36-week double-blind RCT of 378 community-dwelling elderly adults (1 μg/day), iPTH fell 37.9% (P < 0.0001) while overall"
    },
    {
      "name": "Paricalcitol",
      "pmid": "16316359",
      "rationale": "Off-patent FDA/EMA selective vitamin D receptor activator targeting parathyroid hormone and cardiorenal-endocrine signaling; across three pooled double-blind placebo-controlled RCTs (n = 220 CKD stage 3–4 patients with secondary"
    },
    {
      "name": "Disodium Clodronate",
      "pmid": "17042717",
      "rationale": "Off-patent EU/UK/Canada non-nitrogenous bisphosphonate (not FDA-approved) with an antiresorptive mechanism distinct from aminobisphosphonates; in a 3-year double-blind RCT of 5,596 community-dwelling women aged ≥75 years unselected for"
    },
    {
      "name": "Tibolone",
      "pmid": "18703472",
      "rationale": "Off-patent EU/UK/global synthetic selective tissue estrogenic activity regulator (not FDA-approved) with estrogenic, progestogenic, and androgenic actions; in the LIFT RCT of 4,538 women aged 60–85 years (1.25 mg/day, median 34 months),"
    },
    {
      "name": "Toremifene Citrate",
      "pmid": "22014807",
      "rationale": "Off-patent FDA/EMA selective estrogen receptor modulator distinct from raloxifene; in a post hoc analysis of a Phase 3 RCT (n = 847 men <80 years on androgen deprivation therapy, 80 mg/day up to 24 months), new vertebral fractures fell"
    },
    {
      "name": "Salmon Calcitonin",
      "pmid": "25566730",
      "rationale": "Off-patent peptide hormone antiresorptive (active FDA/EMA injectable generics; nasal forms withdrawn or restricted in EU due to long-term malignancy reviews); in a 2-year double-blind RCT of 90 healthy postmenopausal women (200 IU/day"
    },
    {
      "name": "Danazol",
      "pmid": "27192671",
      "rationale": "Off-patent FDA/EMA attenuated synthetic androgen regulating sex-hormone-dependent telomerase expression; in an NIH Phase 1–2 study of 27 patients with telomere diseases (800 mg/day orally, 24 months), enrollment halted early after all 12"
    },
    {
      "name": "Cabergoline",
      "pmid": "9467544",
      "rationale": "Off-patent FDA/EMA long-acting dopamine D2 agonist modulating prolactin and the GH/IGF-1 axis; in a multicenter prospective open-label study of 64 acromegaly patients (1.0–3.5 mg/week), cabergoline suppressed IGF-I below 300 μg/L in 39%"
    },
    {
      "name": "Octreotide",
      "pmid": "39378125",
      "rationale": "Core somatostatin analog peptide off-patent across FDA/EMA markets that suppresses excess GH and IGF-1 signaling; in the 24-week Phase 3 ACROINNOVA 1 RCT (n = 72 controlled acromegaly patients, NCT04076462), a once-monthly subcutaneous"
    },
    {
      "name": "Mifepristone",
      "pmid": "22466348",
      "rationale": "Off-patent glucocorticoid and progesterone receptor antagonist (FDA/EMA generic; strict US REMS distribution) countering hypercortisolemic insulin resistance and adiposity"
    },
    {
      "name": "Nandrolone Decanoate",
      "pmid": "9102059",
      "rationale": "Globally off-patent 19-nor injectable anabolic steroid (national EU authorizations; limited fluctuating US generic availability) targeting bone density and muscle mass; in a 2-year 2×2 factorial RCT of 123 osteoporotic/osteopenic women"
    }
  ]
}
```