<!-- task_key=evidence_refresh:otc:saw_palmetto:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Revue evidence_refresh : Saw Palmetto (Serenoa repens), complément OTC, tier 3

**Verdict : UPDATED (tier 3 maintenu, rx:false).** L'entrée de atlas.json existe et a été comparée. Le tier reste exact, mais la section sécurité est incomplète au regard de signaux publiés en 2026, et la phrase « moins d'effets sexuels que les médicaments de l'HBP » mérite d'être nuancée.

## Recherche
PubMed (esearch serenoa OR saw palmetto, 2025-06 à 2026-12 : 48 résultats ; titres lus par esummary ; résumés lus par efetch pour les 8 PMID ci-dessous). Aucun nouvel ECR contre placebo sur l'HBP ni nouvelle méta-analyse Cochrane n'a été trouvé qui change le tier.

## Nouveaux PMID lus (résumé)
- **42480876** (J Ethnopharmacol 2027;372, epub juil. 2026) : analyse FAERS, 634 notifications ; signaux hépatobiliaires et hématologiques ; âge ≥ 75 ans et aspirine associés à des odds plus élevés de notification d'hémorragie (OR 3,89 ; 2,28) et d'issue fatale (OR 2,87 ; 7,26). Disproportionnalité et réseau in silico : pas de causalité.
- **42812739** (Cureus 2026) : cas d'hépatite cholestatique chez un homme de 70 ans (warfarine, INR 3,8, TMP-SMX récent) ; biopsie compatible DILI ; palmier nain jugé cause la plus probable, causalité non établie.
- **41507085** (Br J Clin Pharmacol 2026) : série de cas issue d'un forum post-finastéride, effets sexuels/psychiatriques persistants (durée moyenne 4,7 ans) ; Naranjo « probable » dans 54 % ; doses déclarées 120–900 mg/j. Pas de témoin, biais de sélection.
- **42751554** (Sex Med 2026) : méta-analyse de 6 ECR vs placebo, fonction sexuelle : g −0,08 (−0,93 à 0,77), I² 96 % ; sous-groupe IIEF −0,206 (−0,540 à 0,128) ; certitude très faible. Conforme au tier (pas de bénéfice démontré).
- **41098072** (Prostate 2026, erratum publié mai 2026, PMID 41664556 vu seulement par son titre) : ECR de phase III multicentrique, n = 300, extrait hexanique + alfuzosine vs alfuzosine seule 12 mois ; IPSS plus bas sous association. Pas de placebo ; l'erratum n'a pas été lu en détail.
- Lus aussi, non ajoutés : 42280395 (pilote n = 30 Salvia vs palmier nain, sans placebo) ; 41319217 (Ablon 2025, résultats à 90 jours, apparemment du même ECR (n = 60) que l'article à 180 jours cité sous 41652806 (non vérifié) ; promoteur/extrait propriétaire).

## Non vérifié / limites
- 41652806, 41561175, 42157952 et autres PMID déjà présents n'ont pas été relus ici : leurs chiffres (Ablon 180 jours, NMA, revue Drugs Context) restent repris de l'atlas, non revérifiés.
- Non lus : 43197375 (ECR d'un supplément multi-ingrédients dans l'alopécie, déc. 2026), 43249105 (revue de portée), 41271371 (recommandations françaises 2025 HBP), 40928144 (revue critique 2026) : titres seulement. Ils ne changent pas le tier d'après leur titre, mais je n'ai pas lu leur contenu.
- 43176197 (Expression of Concern, étude préclinique sur un pigment de palmier nain, Int J Mol Sci) : sans rapport avec les PMID cités ; aucun PMID rétracté parmi ceux cités n'a été repéré, sans vérification systématique du statut de rétractation.
- Le texte de l'entrée atlas.json existe ; il n'a pas été modifié sauf la sécurité, les preuves humaines, pmids et refs. Aucun conseil de dose personnel ; la dose citée est celle des essais.

## Entrée proposée (JSON bilingue)
```json
{
 "id": "saw_palmetto",
 "tier": 3,
 "category": "inflammation",
 "name_fr": "Palmier nain (Saw Palmetto)",
 "name_en": "Saw Palmetto (Serenoa repens)",
 "subtitle_fr": "Nul contre placebo sur l'HBP (Cochrane 2023) ; petits signaux préliminaires sur la chute des cheveux.",
 "subtitle_en": "Null vs placebo for BPH/LUTS (Cochrane 2023); small preliminary trials for thinning hair.",
 "verdict_fr": "Non recommandé comme complément anti-âge général ni en monothérapie de l'hyperplasie bénigne de la prostate (HBP). Les essais de référence (STEP, CAMUS) et la méta-analyse Cochrane 2023 (certitude élevée) montrent peu ou pas de bénéfice clinique face au placebo sur les symptômes urinaires. Le niveau Tier 3 reflète uniquement des signaux préliminaires dans la chute des cheveux (petits essais randomisés) et des pistes hétérogènes avec certains extraits hexaniques, sans preuve sur la longévité.",
 "verdict_en": "Not recommended as a general anti-aging supplement or as monotherapy for benign prostatic hyperplasia (BPH). Landmark RCTs (STEP, CAMUS) and the 2023 Cochrane review (high-certainty evidence) show little to no clinically meaningful benefit over placebo for lower urinary tract symptoms. Tier 3 reflects only preliminary signals from small trials in thinning hair/alopecia and heterogeneous findings with select hexanic extracts, with zero evidence for systemic longevity or healthspan endpoints.",
 "profile_fr": "Extrait lipido-stérolique des baies de Serenoa repens (palmier nain de Floride), riche en acides gras libres (laurique, oléique, myristique, palmitique) et en phytostérols (bêta-sitostérol). Les mécanismes avancés in vitro et chez l'animal incluent une inhibition modeste de la 5-alpha-réductase, des effets anti-androgéniques locaux et une modulation de voies inflammatoires (COX/LOX). Toutefois, aucune preuve clinique humaine ne soutient un effet anti-âge systémique (cardiovasculaire, cognitif ou musculaire).",
 "profile_en": "Lipidosterolic extract of Serenoa repens berries (American dwarf palm), composed mainly of free fatty acids (lauric, oleic, myristic, palmitic) and phytosterols (beta-sitosterol). Proposed preclinical mechanisms include mild 5-alpha-reductase inhibition, local anti-androgenic signaling, and anti-inflammatory modulation (COX/LOX pathways). However, no human clinical evidence supports systemic anti-aging, cardiovascular, cognitive, or musculoskeletal benefits.",
 "dose_form_fr": "La dose clinique de référence est de 320 mg/j (1 × 320 mg ou 2 × 160 mg), de préférence au cours d'un repas lipidique pour optimiser l'absorption micellaire. L'extrait hexanique standardisé (DER 7–11:1, 70–95 % d'acides gras et stérols) dispose de la monographie européenne HMPC (EMA), devant les extraits CO₂ supercritiques. Les poudres de baies brutes sont mal standardisées. Risque élevé d'adultération (huiles de palme, colza ou coco) : exiger un contrôle tiers avancé (GC-MS des stérols/alcools gras, HPTLC, USP).",
 "dose_form_en": "Standard clinical dosing is 320 mg/day (320 mg once daily or 160 mg twice daily), ideally taken with a fat-containing meal to aid micellar uptake. Hexane-extracted lipidosterolic extract (DER 7–11:1, typically 70–95% fatty acids and sterols) is the benchmark preparation in the EU HMPC monograph, alongside supercritical CO₂ extracts. Whole-berry powders are poorly standardized. OTC adulteration with cheap palm, canola, or coconut oils is common; look for USP/third-party GC-MS sterol profiling or HPTLC.",
 "safety_fr": "Tolérance globale comparable au placebo dans les essais (Cochrane 2023 : RR 1,01 ; IC 95 % 0,77–1,31 ; n = 2 399), dominée par des troubles digestifs bénins. Aucune limite supérieure officielle (UL) fixée par l'EFSA ou le NIH ODS ; les allégations EFSA article 13 restent « en attente ». Des doses allant jusqu'à 960 mg/j sur 72 semaines n'ont pas révélé de toxicité nette (CAMUS). Signaux de sécurité récents, de faible niveau de preuve (non causaux) : (1) une analyse de pharmacovigilance FAERS (634 notifications, 2004-2025) relève des signaux hépatobiliaires et hématologiques, et des notifications d'hémorragie et d'issue fatale plus fréquentes chez les ≥ 75 ans et chez les utilisateurs d'aspirine (étude de disproportionnalité, sans lien de causalité démontré) ; (2) un cas rapporté d'hépatite cholestatique attribuée au palmier nain chez un homme de 70 ans sous warfarine (cause probable mais non établie, autres médicaments en cause possibles) ; (3) une série de cas italienne décrit des effets indésirables sexuels et neuropsychiatriques persistants, évoquant un possible « syndrome post-Serenoa » (notifications spontanées issues d'un forum, sans groupe témoin, fréquence inconnue). Prudence chez les personnes sous anticoagulants/antiagrégants (warfarine, aspirine, clopidogrel), âgées, ayant une atteinte hépatique, ou avant chirurgie : en parler au médecin ou au pharmacien. Signaler tout ictère, prurit ou saignement inhabituel.",
 "safety_en": "Overall adverse-event rate matched placebo in trials (Cochrane 2023: RR 1.01, 95% CI 0.77–1.31; n = 2,399), mostly mild GI upset. Neither EFSA nor NIH ODS sets a Tolerable Upper Intake Level; EU Article 13 botanical claims remain on hold. Doses up to 960 mg/day for 72 weeks showed no clearly attributable toxicity (CAMUS). Recent safety signals, low-level evidence (not causal): (1) a FAERS pharmacovigilance analysis (634 reports, 2004-2025) found hepatobiliary and hematologic signals, and more frequent reporting of haemorrhage and fatal outcomes in people aged ≥ 75 and in aspirin users (disproportionality study, causality not shown); (2) a case report of cholestatic hepatitis attributed to saw palmetto in a 70-year-old man on warfarin (most likely cause but not proven; other drugs possibly involved); (3) an Italian case series describes persistent sexual and neuropsychiatric adverse effects suggesting a possible 'post-Serenoa syndrome' (spontaneous reports from a forum, no control group, frequency unknown). Use caution with anticoagulants/antiplatelets (warfarin, aspirin, clopidogrel), in older adults, with liver disease, or before surgery: discuss with a doctor or pharmacist. Report jaundice, itching or unusual bleeding.",
 "human_evidence_fr": "Sur l'HBP/LUTS, la revue Cochrane 2023 (27 ECR, n = 4 656 ; sensibilité faible risque de biais) conclut à peu ou pas de différence vs placebo (IPSS à 3–6 mois : DM −0,90 [−1,74 ; −0,07], n = 1 681, certitude élevée ; à 12–17 mois : DM +0,07 [−0,75 ; 0,88], n = 898). Les essais STEP (2006, n = 225, 320 mg/j) et CAMUS (2011, n = 369, jusqu'à 960 mg/j) sont négatifs. Une revue de 2026 (Drugs Context, 16 études hétérogènes) note des signaux favorables avec des extraits hexaniques ou en association. En alopécie/cheveux clairsemés, de petits essais positifs existent (Evron 2020 ; Ablon 2026, n = 60, +18,6 cheveux terminaux vs −10,1 placebo à J180, p < 0,001 ; NMA 2025), mais restent limités et souvent financés par l'industrie. Ajouts 2025-2026 : une méta-analyse de 6 ECR vs placebo (Sex Med 2026) ne trouve aucun effet significatif sur la fonction sexuelle chez l'HBP (g de Hedges −0,08 ; IC 95 % −0,93 à 0,77 ; I² = 96 % ; certitude très faible) ; un ECR multicentrique de phase III en conditions réelles (n = 300, Prostate 2026) rapporte un meilleur IPSS avec extrait hexanique + alfuzosine qu'avec l'alfuzosine seule sur 12 mois, sans placebo ni aveugle indiqués dans le résumé (une erratum a été publié) ; un petit essai pilote (n = 30, Nutrients 2026) comparant un extrait de Salvia au palmier nain n'est pas un essai contre placebo.",
 "human_evidence_en": "For BPH/LUTS, Cochrane 2023 (27 RCTs, n = 4,656; low-RoB sensitivity) found little to no difference vs placebo: short-term IPSS (3–6 mo) MD −0.90 (95% CI −1.74 to −0.07; n = 1,681; high certainty) and long-term (12–17 mo) MD 0.07 (−0.75 to 0.88; n = 898). STEP (2006, n = 225, 320 mg/d) and CAMUS (2011, n = 369, up to 960 mg/d) were null. A 2026 review (Drugs Context, 16 heterogeneous studies) notes signals mainly with hexanic extracts or add-on therapy. In hair thinning/alopecia, small trials show positive changes (Evron 2020; Ablon 2026, n = 60, proprietary extract: +18.6 vs −10.1 terminal hairs at Day 180, p < 0.001; Zhou 2025 NMA), though modest, short, and often industry-linked. 2025-2026 additions: a meta-analysis of 6 placebo-controlled RCTs (Sex Med 2026) found no significant effect on sexual function in BPH (Hedges' g −0.08, 95% CI −0.93 to 0.77; I² = 96%; very low certainty); a multicenter phase III real-world RCT (n = 300, Prostate 2026) reported a lower IPSS with hexanic extract plus alfuzosin than alfuzosin alone over 12 months, with no placebo or blinding stated in the abstract (an erratum was published); a small pilot trial (n = 30, Nutrients 2026) comparing a Salvia extract to saw palmetto is not placebo-controlled.",
 "pk_liver_fr": "Absorption orale lipophile dépendante des sels biliaires et des lipides alimentaires ; la biodisponibilité systémique absolue de l'extrait total n'est pas établie, les acides gras marqués se distribuant vers les tissus adipeux et prostatiques (préclinique). Chez 12 volontaires sains (Markowitz 2003, 320 mg/j × 14 j), aucun effet significatif sur CYP2D6 (p = 0,704) ni CYP3A4 (p = 0,770). Inhibition faible des UGT (glucuronidation) in vitro (IC₅₀ > 100 µg/mL), peu probable au niveau systémique à 320 mg/j. LiverTox : score D (cause rare et possible d'atteinte hépatique aiguë idiosyncrasique, résolutive à l'arrêt).",
 "pk_liver_en": "Lipophilic oral uptake depends on bile-salt micelles and dietary fat; absolute systemic bioavailability for the whole extract is unestablished, while radiolabeled fractions distribute toward adipose and prostate tissues preclinically. In 12 healthy adults (Markowitz 2003, 320 mg/d × 14 d), no significant inhibition of CYP2D6 (p = 0.704) or CYP3A4 (p = 0.770) occurred. Weak in vitro UGT inhibition (IC₅₀ > 100 µg/mL) appears unlikely to affect systemic glucuronidation at 320 mg/d. LiverTox score D: possible rare cause of self-limiting idiosyncratic liver injury (resolving after withdrawal).",
 "pmids": [
  "37345871",
  "16467543",
  "21954478",
  "42157952",
  "41652806",
  "41561175",
  "33313047",
  "14663456",
  "42480876",
  "42812739",
  "41507085",
  "42751554",
  "41098072"
 ],
 "refs": [
  {
   "label": "Cochrane 2023 — Serenoa repens for BPH/LUTS (PMID 37345871)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/37345871/"
  },
  {
   "label": "STEP Trial — Bent et al., NEJM 2006 (PMID 16467543)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/16467543/"
  },
  {
   "label": "CAMUS Trial — Barry et al., JAMA 2011 (PMID 21954478)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21954478/"
  },
  {
   "label": "NCCIH (NIH) — Saw Palmetto: Usefulness and Safety",
   "url": "https://www.nccih.nih.gov/health/saw-palmetto"
  },
  {
   "label": "Drugs Context 2026 — S. repens systematic review (PMID 42157952)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42157952/"
  },
  {
   "label": "Ablon 2026 — Thinning hair 180-day RCT (PMID 41652806)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41652806/"
  },
  {
   "label": "FAERS pharmacovigilance and aspirin interaction — Guo 2026, J Ethnopharmacol (PMID 42480876)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42480876/"
  },
  {
   "label": "Case report of cholestatic DILI — Cureus 2026 (PMID 42812739)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42812739/"
  },
  {
   "label": "Post-Serenoa syndrome case series — Firenzuoli 2026, Br J Clin Pharmacol (PMID 41507085)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41507085/"
  },
  {
   "label": "Meta-analysis on sexual function in BPH — Dong 2026, Sex Med (PMID 42751554)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42751554/"
  },
  {
   "label": "Serenoa repens plus alfuzosin RCT — Bevilacqua 2026, Prostate (PMID 41098072)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41098072/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.