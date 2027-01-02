<!-- task_key=supplement_evidence_audit:heat_killed_lactiplantibacillus_pentosus_b240 | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Heat-Killed *Lactiplantibacillus pentosus* b240

**Verdict:** `TIER_2` (Moderate Human Evidence — Targeted Mucosal Immunity, Sponsor-Backed)  
**Atlas Category:** `inflammation` (mucosal immune resilience / immunosenescence)

## 1. Identity & Aging Rationale
*Lactiplantibacillus pentosus* b240 (formerly *Lactobacillus pentosus* b240; ONRICb0240) is a heat-inactivated (non-viable) postbiotic isolated from fermented tea leaves (*miang*) and developed by Otsuka Pharmaceutical Co., Ltd. (Japan). Rather than targeting canonical cellular aging pathways, its clinical rationale addresses **mucosal immunosenescence**: age-related declines in salivary secretory IgA (SIgA) and upper respiratory tract infection (URTI) susceptibility.

## 2. Human Clinical Evidence (DB-RCTs)
Four double-blind, placebo-controlled RCTs (**n = 553 randomized**) and zero meta-analyses were verified on PubMed:

1. **Common Cold & QoL (Shinkai et al., 2013; PMID 22947249; Corrigendum PMID 27470085):** 3-arm DB-RCT in 300 older adults (280 completed) given tablets with placebo, 2×10⁹, or 2×10¹⁰ heat-killed b240 cells/day for 20 weeks. Diary-assessed accumulated common cold incidence declined dose-dependently: **47.3% (placebo) vs 34.8% (low) vs 29.0% (high)** (P for trend = 0.012; log-rank P = 0.034). SF-36 general health perception improved dose-dependently (P < 0.025). *Caveats:* diary-assessed (no PCR confirmation) and a 2016 corrigendum exists (PMID 27470085).
2. **Salivary SIgA (Kotani et al., 2010; PMID 20796295):** 12-week DB-RCT in 80 healthy older adults (4×10⁹ cells/day in 125 mL sterile water vs placebo). Salivary SIgA secretion rose **+20% by week 4** and persisted to week 12 (significantly > placebo), with no difference in adverse events.
3. **Salivary SIgA + Exercise (Shimizu et al., 2014; PMID 24426193):** 12-week DB-RCT in low-fitness older adults (<3,500 steps/day; n = 57 analyzed) combining resistance training with 2×10⁹ cells/day beverage vs placebo. Salivary SIgA was higher with b240 (p < 0.05); physical fitness tests did not differ.
4. **Gingival Inflammation (Liu et al., 2026; PMID 42002984; jRCTs031220449):** 6-week DB-RCT in 116 adults with gingivitis taking gummies totaling 2×10⁹ heat-inactivated ONRICb0240 cells/day vs placebo. **ITT analysis showed no significant model effect on the primary endpoint (BOP).** Benefit emerged only in the pre-unblinding sensitivity set (NAS) excluding 18 NSAID users (BOP 17.6%→12.3%, p < 0.001 vs placebo 18.9%→16.6%, p = 0.344); Gingival Index fell modestly (1.3→1.1, p = 0.001 vs 1.4→1.3).

*Low-grade literature:* An uncontrolled 8-week athlete survey using a B240 + protein drink (PMID 34727685) lacks placebo control and is confounded; a 2025 murine lung microarray re-analysis (PMID 41425962) is strictly preclinical.

## 3. Bioavailability, Mechanism & First-Pass Metabolism
As intact non-viable bacterial particles, heat-killed b240 does not undergo small-molecule portal absorption or hepatic CYP450/UGT first-pass metabolism. Murine histology (Kotani et al., 2014; PMID 24632732) shows local co-localization with dendritic cells in the subepithelial dome of **Peyer's patches**, engaging **TLR2** (not TLR4/TLR9) to stimulate IL-6 secretion and B-cell IgA production, driving downstream mucosal (salivary) SIgA.

## 4. Safety, Upper Limits & Drug Interactions
- **Toxicology (Szabo et al., 2011; PMID 21056609):** Rat acute oral LD50 > 2,500 mg/kg (viable) and > 2,000 mg/kg (non-viable). In a 91-day subchronic non-viable study (500–2,000 mg/kg/day, up to ~3.0×10¹² CFU-eq/kg/day + 28-day recovery), no mortalities or treatment-related adverse changes occurred in hematology, clinical chemistry, organ weights, or histopathology (**NOAEL = 2,000 mg/kg/day**). Ames mutagenicity and rat clastogenicity assays were negative.
- **LiverTox & Interactions:** Not listed in NIH LiverTox (no DILI signal). CYP-mediated drug interactions are undocumented and mechanistically unlikely, though NSAIDs confound periodontal endpoints (PMID 42002984).
- **EFSA / NIH ULs:** No numeric UL exists. *L. pentosus* holds species-level **EFSA QPS status** (absence of acquired AMR genes); EU marketing of novel postbiotic strains falls under Novel Food Regulation (EU) 2015/2283. Heat-killing removes live-bacteremia risk; exercise theoretical caution in severe immunosuppression.

## 5. Verdict Justification
- **Not Tier 1:** All 4 DB-RCTs have investigators or funding linked to Otsuka Pharmaceutical and were conducted solely in Japan; zero independent replication, zero meta-analyses, a 2016 corrigendum (PMID 27470085), an ITT-null 2026 gingivitis trial, and no systemic longevity endpoints.
- **Tier 2 (above Tier 3):** Three consistent elderly DB-RCTs replicate salivary SIgA gains and show a dose-response clinical reduction in common cold incidence (n = 300, 20 weeks), backed by clean 91-day toxicology.

```json
{
  "id": "heat_killed_lactiplantibacillus_pentosus_b240",
  "tier": 2,
  "category": "inflammation",
  "name_fr": "Lactiplantibacillus pentosus b240 (inactivé à la chaleur)",
  "name_en": "Lactiplantibacillus pentosus b240 (heat-killed)",
  "subtitle_fr": "Postbiotique issu de feuilles de thé fermentées ciblant l'immunité muqueuse (SIgA) et les rhumes chez le senior.",
  "subtitle_en": "Fermented tea-leaf postbiotic targeting mucosal immunity (salivary SIgA) and common cold incidence in older adults.",
  "verdict_fr": "Preuves humaines modérées mais ciblées (Tier 2). Trois essais randomisés en double aveugle chez le senior montrent une hausse reproductible de l'IgA sécrétoire salivaire (SIgA) et une baisse dose-dépendante du rhume (n=300, 20 semaines). L'essai 2026 sur la gingivite (n=116) est négatif en intention de traiter (ITT) sur son critère principal. Toutes les études cliniques sont liées à Otsuka Pharmaceutical (Japon), sans méta-analyse ni réplication indépendante, et aucun bénéfice de longévité systémique n'est démontré.",
  "verdict_en": "Moderate, narrowly scoped human evidence (Tier 2). Three double-blind RCTs in older adults show reproducible increases in salivary secretory IgA (SIgA) and a dose-dependent reduction in diary-assessed common cold incidence (n=300, 20 weeks). However, the 2026 gingivitis RCT (n=116) was null on its primary endpoint in the ITT analysis. All human RCTs are linked to Otsuka Pharmaceutical in Japan, with no independent replication, no meta-analysis, a 2016 corrigendum on the pivotal 2013 trial, and no systemic longevity endpoints.",
  "profile_fr": "Postbiotique (paraprobiotique) non viable préparé par inactivation thermique de la souche Lactiplantibacillus pentosus b240 (anciennement Lactobacillus pentosus b240, code ONRICb0240), isolée de feuilles de thé fermentées (miang). Développé et commercialisé au Japon par Otsuka Pharmaceutical (ex. boissons BODYMAINTÉ). Contrairement aux probiotiques vivants, les cellules tuées par la chaleur conservent une paroi cellulaire immunostimulante sans colonisation ni risque infectieux lié à la viabilité. Son créneau d'intérêt anti-âge porte sur l'immunosénescence muqueuse (baisse de l'IgA salivaire et vulnérabilité respiratoire avec l'âge), plutôt que sur les voies canoniques de longévité.",
  "profile_en": "Non-viable postbiotic (paraprobiotic) produced by heat-inactivating Lactiplantibacillus pentosus strain b240 (formerly Lactobacillus pentosus b240; ONRICb0240), originally isolated from fermented tea leaves (miang). Developed and marketed in Japan by Otsuka Pharmaceutical (e.g., BODYMAINTÉ beverages). Unlike live probiotics, heat-killed cells retain immunostimulatory cell-wall structures without colonizing the gut or posing viability-linked infection risk. Its aging relevance centers on mucosal immunosenescence—declining salivary IgA and upper respiratory vulnerability—rather than canonical systemic longevity pathways.",
  "dose_form_fr": "Forme standard : cellules inactivées à la chaleur (comprimés, boisson aqueuse 125 mL ou gommes à mâcher). Doses étudiées chez l'humain : 2×10⁹ à 2×10¹⁰ cellules/jour (comprimés, 20 semaines, n=300), 4×10⁹ cellules/jour (boisson, 12 semaines, n=80), 2×10⁹ cellules/jour + exercice (boisson, 12 semaines, n=57), et 2×10⁹ cellules/jour (4 gommes de 5×10⁸ cellules, 6 semaines, n=116). Dans l'essai rhume, l'effet maximal a été observé à 2×10¹⁰ cellules/jour. Aucun apport maximal tolérable (UL) numérique n'est fixé par l'EFSA ni les NIH.",
  "dose_form_en": "Standard form: heat-inactivated (non-viable) whole cells in tablets, 125 mL sterile water beverages, or gummies. Human trial doses range from 2×10⁹ to 2×10¹⁰ cells/day (tablets, 20 weeks, n=300), 4×10⁹ cells/day (beverage, 12 weeks, n=80), 2×10⁹ cells/day with resistance exercise (beverage, 12 weeks, n=57), and 2×10⁹ cells/day as gummies (5×10⁸ × 4/day, 6 weeks, n=116). The strongest common cold reduction occurred at 2×10¹⁰ cells/day. Neither EFSA nor NIH has established a numeric Tolerable Upper Intake Level (UL) for b240 or lactobacillus postbiotics.",
  "safety_fr": "Profil de sécurité très favorable. Chez le rat (PMID 21056609), la DL50 orale aiguë dépasse 2 000 mg/kg (non viable) ; l'étude subchronique de 91 jours (jusqu'à 2 000 mg/kg/jour, ≈3×10¹² équivalents UFC/kg/jour) ne montre aucune toxicité (NOAEL 2 000 mg/kg/jour) et les tests de mutagénicité/clastogénicité sont négatifs. Aucun signal d'effets indésirables excédant le placebo dans les essais humains documentés. L'espèce L. pentosus bénéficie du statut EFSA QPS (sous réserve d'absence de résistance acquise aux antibiotiques) ; dans l'UE, une souche postbiotique nouvelle relève toutefois du cadre Novel Food (UE) 2015/2283. Prudence théorique chez les patients immunodéprimés ou sous immunosuppresseurs.",
  "safety_en": "Favorable safety profile. In rats (PMID 21056609), acute oral LD50 exceeded 2,000 mg/kg (non-viable) and 2,500 mg/kg (viable); a 91-day subchronic study up to 2,000 mg/kg/day (~3.0×10¹² CFU-eq/kg/day) found no treatment-related hematologic, biochemical, or histopathologic toxicity (NOAEL 2,000 mg/kg/day). Ames mutagenicity and rat clastogenicity assays were negative. No excess adverse events versus placebo occurred in trials reporting safety data. L. pentosus holds species-level EFSA QPS status (qualified on absence of acquired AMR genes), though specific non-traditional postbiotic authorizations in the EU fall under Novel Food Regulation (EU) 2015/2283. Exercise theoretical caution with severe immunosuppression.",
  "human_evidence_fr": "Quatre essais DB-RCT (n=553 randomisés) tous financés ou co-signés par Otsuka au Japon, sans méta-analyse :\n- Kotani 2010 (PMID 20796295, n=80 seniors, 12 sem., 4×10⁹/j) : SIgA salivaire +20 % dès S4, maintenue à S12 (p<0,05 vs placebo).\n- Shinkai 2013 (PMID 22947249, n=300 seniors, 280 complétés, 20 sem.) : incidence cumulée du rhume (journal) 47,3 % (placebo), 34,8 % (2×10⁹/j), 29,0 % (2×10¹⁰/j ; P tendance=0,012 ; log-rank P=0,034) ; score santé générale SF-36 amélioré (P<0,025). Corrigendum publié en 2016 (PMID 27470085).\n- Shimizu 2014 (PMID 24426193, n=57 seniors peu actifs, 12 sem., 2×10⁹/j + exercice) : SIgA salivaire accrue (p<0,05 vs placebo).\n- Liu 2026 (PMID 42002984, n=116 adultes, gingivite, 6 sem.) : critère principal BOP non significatif en ITT ; significatif seulement en analyse de sensibilité sans 18 utilisateurs d'AINS (17,6 %→12,3 % vs placebo).",
  "human_evidence_en": "Four double-blind RCTs (n=553 randomized), all Otsuka-affiliated in Japan, with no meta-analysis:\n- Kotani 2010 (PMID 20796295, n=80 healthy elderly, 12 wk, 4×10⁹/d): salivary SIgA secretion rose +20% by week 4 and persisted to week 12 (significantly above placebo).\n- Shinkai 2013 (PMID 22947249, n=300 randomized, 280 completed, 20 wk): diary-assessed common cold incidence fell from 47.3% (placebo) to 34.8% (2×10⁹/d) and 29.0% (2×10¹⁰/d; P trend=0.012; log-rank P=0.034), with higher SF-36 general health perception (P<0.025). Corrigendum issued in 2016 (PMID 27470085).\n- Shimizu 2014 (PMID 24426193, n=57 low-fitness elderly, 12 wk, 2×10⁹/d + exercise): higher salivary SIgA vs placebo (p<0.05).\n- Liu 2026 (PMID 42002984, n=116 adults, gingivitis, 6 wk): primary endpoint BOP was null in ITT analysis; significant only after excluding 18 NSAID users (17.6%→12.3%, p<0.001 vs placebo 18.9%→16.6%, p=0.344).",
  "pk_liver_fr": "Pharmacocinétique non classique : étant des cellules bactériennes mortes et macromoléculaires, b240 ne subit ni absorption portale systémique ni métabolisme de premier passage hépatique (CYP450/UGT). Son action est locale au niveau du tissu lymphoïde intestinal (GALT). En modèle murin (PMID 24632732), b240 co-localise avec les cellules dendritiques du dôme sous-épithélial des plaques de Peyer, active la voie TLR2 (indépendamment de TLR4/TLR9) et induit la sécrétion d'IL-6, stimulant la production d'IgA par les lymphocytes B et la migration vers les muqueuses (salive). b240 n'est pas répertorié dans NIH LiverTox (aucun signal de DILI) ; aucune interaction médicamenteuse pharmacocinétique n'est documentée.",
  "pk_liver_en": "Non-classical pharmacokinetics: as intact, non-viable macromolecular bacterial particles, heat-killed b240 undergoes minimal systemic portal absorption and no hepatic first-pass CYP450/UGT metabolism. Action is localized to gut-associated lymphoid tissue (GALT). In mice (PMID 24632732), orally administered b240 co-localizes with dendritic cells in the subepithelial dome of Peyer's patches, engaging TLR2 (not TLR4 or TLR9) to stimulate IL-6, which drives B-cell IgA production and downstream mucosal effector migration (salivary SIgA). b240 is not listed in NIH LiverTox (no DILI reports), and no hepatic enzyme markers worsened in the 91-day rat study (PMID 21056609). Clinical pharmacokinetic drug interactions are undocumented and mechanistically unlikely, though concurrent NSAIDs can mask periodontal inflammation endpoints (PMID 42002984).",
  "pmids": [
    "22947249",
    "27470085",
    "20796295",
    "24426193",
    "42002984",
    "21056609",
    "24632732"
  ],
  "refs": [
    {
      "label": "Shinkai et al. (2013) — Br J Nutr RCT (n=300, PMID 22947249)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22947249/"
    },
    {
      "label": "Shinkai et al. (2016) — Br J Nutr Corrigendum (PMID 27470085)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27470085/"
    },
    {
      "label": "Kotani et al. (2010) — Immun Ageing RCT (n=80, PMID 20796295)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20796295/"
    },
    {
      "label": "Liu et al. (2026) — J Periodontol RCT (n=116, PMID 42002984)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42002984/"
    },
    {
      "label": "Szabo et al. (2011) — Food Chem Toxicol Safety (PMID 21056609)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21056609/"
    },
    {
      "label": "NIH LiverTox — Drug-Induced Liver Injury Database",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```