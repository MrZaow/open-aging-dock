<!-- task_key=evidence_refresh:otc:probiotics_lactobacillus_bifidobacterium:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Revue evidence_refresh — Probiotiques (Lactobacillus / Bifidobacterium), OTC (rx:false)

**Verdict : UPDATED** (tier 2 maintenu ; texte à nuancer).

## Méthode
Recherches PubMed (esearch/esummary/efetch) pour 2025-2026 : essais randomisés, méta-analyses et revues systématiques sur probiotiques Lactobacillus/Bifidobacterium (344 résultats), plus alertes de sécurité (sepsis, bactériémie, prématurés, immunodéprimés). Les 8 PMID actuels existent et leurs sujets correspondent (esummary) ; les abstracts de 36001877, 34385227, 18279948 et 43213933 ont été relus.

## Nouveaux PMID retenus (résumés lus)
- **43010964** (Front Nutr 2026) : revue parapluie de 21 revues/170 ECR uniques sur la diarrhée liée aux antibiotiques ; RR 0,54 (0,48–0,61), mais certitude faible (1 revue sur 21 de haute qualité, 13 critiquement basses), pas de bénéfice net chez les personnes âgées (RR 0,96 ; 0,85–1,08), comparaison de dose exploratoire et confondue, aucun excès d'événements indésirables détecté (2 revues seulement). Ne doit pas servir à des allégations de classe ou de produit.
- **42520140** (Gut Microbes 2026) : ECR, 592 adultes de 65–89 ans, L. rhamnosus Rosell-11 + L. paracasei Rosell-215 autour d'un rappel COVID-19 ; critère principal neutre (indétectables 1,2 % vs 1,6 %) ; anti-N plus bas à 6 mois (OR 0,6 ; 0,4–0,9), infections auto-déclarées non significatives (13,9 % vs 19,1 % ; p = 0,134).

## Lu mais non ajouté
- 43171024 (Eur J Nutr 2026) : ECR, 114 enfants avec IVRS ; critère principal non significatif (différence ajustée −0,06 ; −1,80 à 1,67), financé/rédigé en partie par l'industrie ; exploratoire.
- Les autres résultats 2026 (MASLD 42712386, SII, prématurés 43255512/42963493, etc.) n'ont été vus que par titre/type : non utilisés. Aucun nouveau signal de sécurité spécifique aux probiotiques Lactobacillus/Bifidobacterium chez l'adulte sain n'a été repéré dans les titres ; la lecture n'est pas exhaustive.

## Contrôle des affirmations de la fiche (atlas.json)
- Conformes aux résumés : Cochrane (RR 0,59 ; 0,38–0,91 ; RR 0,58 ; 0,42–0,81 ; EI RR 1,02 — il s'agit du résultat Cochrane IVRS, certitude faible) ; BMJ Open (RR 0,63 ; 42 ECR, 11 305 ; dose élevée vs faible RR 0,54 ; risque basal faible sans effet) ; PROPATRIA (24 [16 %] vs 9 [6 %], RR 2,53 ; 1,22–5,25 ; ischémie intestinale 9 vs 0) ; MASLD 14 ECR/851 participants.
- Écart corrigé : « certitude modérée » généralisée alors que le Cochrane la qualifie de faible pour plusieurs critères et que l'umbrella 2026 conclut à une certitude faible pour la DLA ; l'association efficace en MASLD inclut Streptococcus (pas seulement Lactobacillus/Bifidobacterium).
- Conseil de posologie/timing (« espacer d'au moins 2 h ») retiré : remplacé par renvoi au pharmacien/médecin (aucun conseil personnel, produit OTC).
- Texte de la fiche : atlas.json fourni et comparé ; la fiche d'origine ne listait que 6 refs pour 8 PMID (18279948 et 43213933 sans lien) : corrigé.

## Non vérifié
- Alerte FDA 2023 (sepsis mortels chez le prématuré), statuts EFSA QPS/NIH ODS, détails Cell 2018 (30193112/30193113) et chiffres hs-CRP/cytokines (30854594, 28054937) : conservés de la fiche, non relus ici (mémoire, non vérifié). Les PMID 30193112/30193113 n'ont été contrôlés que par titre (esummary).
- Aucun essai de longévité ni de mortalité identifié.

## Entrée complète (bilingue)
```json
{
 "id": "probiotics_lactobacillus_bifidobacterium",
 "tier": 2,
 "category": "inflammation",
 "name_fr": "Probiotiques (Lactobacillus / Bifidobacterium)",
 "name_en": "Probiotics (Lactobacillus / Bifidobacterium)",
 "subtitle_fr": "Modulateurs intestin-immunité souche-dépendants (DLA, IRH, CRP) à preuves ciblées",
 "subtitle_en": "Strain-specific gut–immune modulators with moderate clinical backing for AAD, URTIs & CRP",
 "verdict_fr": "TIER 2 — Efficacité clinique ciblée (DLA, IRH, baisse modeste hs-CRP/cytokines) mais certitude faible à modérée selon les synthèses, forte variabilité souche/hôte, sans preuve de longévité ; risque grave chez patients critiques ou prématurés.",
 "verdict_en": "TIER 2 — Targeted human efficacy (AAD, URTI, mild hs-CRP/cytokine reduction) with low-to-moderate certainty in syntheses, high strain/host variability, no longevity proof, serious risk in critically ill/preterm hosts.",
 "profile_fr": "Souches vivantes lactiques et bifidobactéries agissant sur la barrière intestinale, l'immunité muqueuse et l'inflammation de bas grade plutôt que comme un agent de longévité universel. Les effets cliniques dépendent strictement de la souche, de l'indication et du microbiote de l'hôte.",
 "profile_en": "Live lactic-acid and bifidobacterial strains target the gut barrier, mucosal immunity, and low-grade systemic inflammation rather than acting as a single-pathway longevity drug. Clinical benefits are strictly strain- and indication-specific, with substantial host-to-host microbiome variability.",
 "dose_form_fr": "Les essais ont étudié des apports de l'ordre de 1 à 100 milliards d'UFC/jour (10^9–10^11 UFC). Une méta-analyse de 2021 a observé une meilleure protection contre la diarrhée liée aux antibiotiques avec une dose élevée qu'avec une dose faible de la même souche (RR 0,54), mais une revue parapluie de 2026 juge cette comparaison confondue par l'âge et le produit et non transposable à un produit donné. Il n'y a donc pas de dose personnelle à tirer de ces données : parlez-en à un pharmacien ou un médecin. Privilégier des produits indiquant genre, espèce et code de souche, garantissant les UFC viables à péremption, avec contrôle qualité tiers.",
 "dose_form_en": "Trials studied intakes of roughly 1–100 billion CFU/day (10^9–10^11 CFU). A 2021 meta-analysis saw stronger protection against antibiotic-associated diarrhea with a higher versus lower dose of the same probiotic (RR 0.54), but a 2026 umbrella review judged that comparison confounded by age and product and not applicable to any individual product. These data therefore support no personal dose: discuss with a pharmacist or physician. Prefer products listing full genus, species and strain code, guaranteeing viable CFU at expiry, with third-party quality verification.",
 "safety_fr": "Aucune limite supérieure (UL) fixée par le NIH ODS ou l'EFSA. L'EFSA accorde le statut QPS à des espèces documentées mais n'autorise aucune allégation générale « probiotique » dans l'UE. Bonne tolérance chez l'adulte sain (ballonnements/gaz transitoires ; EI RR 1,02 vs placebo). Contre-indiqué ou sous strict suivi médical en soins intensifs, immunodépression sévère, cathéter central ou chez le grand prématuré : PROPATRIA (Lancet 2008) a montré une surmortalité (16 % vs 6 %, RR 2,53) et des ischémies intestinales dans la pancréatite aiguë sévère, et la FDA (2023) alerte sur des sepsis mortels chez le prématuré. Le moment de prise par rapport à un traitement antibiotique est à voir avec un pharmacien ou un médecin ; pas d'interaction CYP/P-gp majeure connue, mais risque de sous-dosage ou d'étiquetage imprécis dans les compléments non vérifiés. Pour la diarrhée liée aux antibiotiques, la revue parapluie de 2026 (21 revues) n'a détecté aucune hausse d'événements indésirables mais seules 2 revues rapportaient ce critère, et aucun bénéfice net n'apparaît chez les personnes âgées (RR 0,96 ; 0,85–1,08).",
 "safety_en": "No UL established by NIH ODS or EFSA. EFSA grants QPS safety status to vetted species, yet authorizes no general EU \"probiotic\" health claim. Well tolerated in healthy adults (mostly transient gas/bloating; adverse events RR 1.02 vs placebo). Contraindicated or requiring strict clinical oversight in critically ill, severely immunocompromised, central-catheter, or hospitalized preterm patients: PROPATRIA (Lancet 2008) showed higher mortality (16% vs 6%, RR 2.53) and bowel ischemia in severe acute pancreatitis, and FDA (2023) warned of fatal sepsis in preterm infants. Timing relative to any antibiotic course is a question for a pharmacist or physician; no major direct CYP/P-gp interactions known, though viability loss/mislabeling occurs in unregulated products. For antibiotic-associated diarrhea, the 2026 umbrella review (21 reviews) detected no increase in adverse events, but only 2 reviews reported this outcome, and no clear benefit appeared in older adults (RR 0.96, 0.85–1.08).",
 "human_evidence_fr": "Preuves humaines ciblées, de certitude variable. Cochrane 2022 (23 ECR, 6 950 participants) : prévention d'au moins 3 infections respiratoires hautes (RR 0,59 ; IC 95 % 0,38–0,91 ; certitude modérée) et moins de prescriptions d'antibiotiques (RR 0,58 ; 0,42–0,81 ; certitude modérée) ; pour au moins 1 épisode, RR 0,76 (certitude faible). Diarrhée liée aux antibiotiques chez l'adulte : −37 % (RR 0,63 ; 0,54–0,73 ; 42 ECR, n = 11 305 ; GRADE modéré), sans effet à faible risque basal (BMJ Open 2021). Une revue parapluie de 2026 (21 revues, 170 ECR uniques ; RR 0,54 ; 0,48–0,61) conclut toutefois à une certitude faible (une seule revue sur 21 de haute qualité, forts chevauchements), sans bénéfice net chez les personnes âgées (RR 0,96) ni preuve qu'un produit précis soit efficace. Baisse modeste de l'inflammation (hs-CRP DMS −0,46, TNF-α −0,21, IL-6 −0,37, IL-10 +0,21 ; CRP −1,35 mg/L ; 20 ECR) ; dans la MASLD, une méta-analyse en réseau 2026 (14 ECR, n = 851) trouve des baisses d'ALT/AST et de rigidité hépatique surtout avec l'association Bifidobacterium + Lactobacillus + Streptococcus, à valider. Un ECR 2026 chez 592 adultes de 65–89 ans (probiotiques autour de la vaccination COVID-19) n'a pas modifié le critère principal (séronégativité anti-S1-RBD à 6 mois). Aucun ECR humain ne démontre de gain de longévité ou de mortalité.",
 "human_evidence_en": "Targeted human evidence of varying certainty. Cochrane 2022 (23 RCTs, 6,950 participants): fewer participants with ≥3 acute URTIs (RR 0.59, 95% CI 0.38–0.91; moderate certainty) and fewer antibiotic prescriptions (RR 0.58, 0.42–0.81; moderate certainty); for ≥1 episode RR 0.76 (low certainty). Adult antibiotic-associated diarrhea: 37% lower (RR 0.63, 0.54–0.73; 42 RCTs, n = 11,305; GRADE moderate), no effect at low baseline risk (BMJ Open 2021). A 2026 umbrella review (21 reviews, 170 unique RCTs; RR 0.54, 0.48–0.61) nevertheless rates the evidence low-certainty (only 1 of 21 reviews high quality, heavy overlap), with no clear benefit in older adults (RR 0.96) and no proof that any specific product works. Modest anti-inflammatory shifts (hs-CRP SMD −0.46, TNF-α −0.21, IL-6 −0.37, IL-10 +0.21; CRP WMD −1.35 mg/L; 20 RCTs); in MASLD a 2026 network meta-analysis (14 RCTs, n = 851) found lower ALT/AST and liver stiffness mainly with a Bifidobacterium + Lactobacillus + Streptococcus combination, needing validation. A 2026 RCT in 592 adults aged 65–89 (probiotics around COVID-19 vaccination) did not change its primary outcome (anti-S1-RBD seronegativity at 6 months). No replicated human longevity or mortality RCTs exist.",
 "pk_liver_fr": "Les bactéries vivantes intactes ne suivent ni biodisponibilité orale classique (% F) ni métabolisme hépatique de premier passage (CYP450, glucuronidation, sulfatation). Leur « exposition » dépend de la survie acide/biliaire, de l'adhésion muqueuse et des métabolites luminaux (AGCC, lactate) atteignant la veine porte (axe intestin-foie). Des biopsies humaines (Cell 2018) ont montré une résistance à la colonisation muqueuse propre à chaque individu/souche malgré un transit viable, et un retard de reconstitution du microbiote natif après antibiotiques. Aucune hépatotoxicité directe (DILI/LiverTox) n'est reconnue pour les souches standards.",
 "pk_liver_en": "Intact live bacteria do not exhibit classical oral bioavailability (% F) or hepatic CYP450/glucuronidation/sulfation first-pass metabolism. Functional exposure depends on acid/bile survival, mucosal adhesion, and luminal metabolites (SCFAs, lactate) entering the portal vein (gut–liver axis). Human endoscopic sampling (Cell 2018) revealed marked person-, region-, and strain-specific mucosal colonization resistance despite viable passage, and showed that empiric post-antibiotic probiotics delayed indigenous microbiome reconstitution compared with spontaneous recovery. No direct LiverTox/DILI hepatotoxicity liability is recognized for standard strains.",
 "pmids": [
  "36001877",
  "34385227",
  "30854594",
  "28054937",
  "30193113",
  "30193112",
  "18279948",
  "43213933",
  "43010964",
  "42520140"
 ],
 "refs": [
  {
   "label": "PubMed 36001877 — Cochrane URTI Review (2022)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36001877/"
  },
  {
   "label": "PubMed 34385227 — Adult AAD Meta-Analysis (BMJ Open 2021)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34385227/"
  },
  {
   "label": "PubMed 30854594 — Inflammatory Biomarkers Meta-Analysis (Eur J Nutr 2020)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30854594/"
  },
  {
   "label": "PubMed 28054937 — Serum CRP Meta-Analysis (Nutrients 2017)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28054937/"
  },
  {
   "label": "PubMed 30193113 — Post-Antibiotic Mucosal Reconstitution (Cell 2018)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30193113/"
  },
  {
   "label": "PubMed 30193112 — Personalized Colonization Resistance (Cell 2018)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30193112/"
  },
  {
   "label": "PubMed 18279948 — PROPATRIA RCT, severe acute pancreatitis (Lancet 2008)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/18279948/"
  },
  {
   "label": "PubMed 43213933 — Probiotic formulations in MASLD, network meta-analysis (Front Nutr 2026)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43213933/"
  },
  {
   "label": "PubMed 43010964 — AAD umbrella review, low certainty (Front Nutr 2026)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43010964/"
  },
  {
   "label": "PubMed 42520140 — PIRATES-COV RCT in older adults (Gut Microbes 2026)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42520140/"
  }
 ],
 "rx": false
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.