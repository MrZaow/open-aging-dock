<!-- task_key=generics_evidence_audit:anastrozole | type=generics_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Anastrozole : audit des preuves cliniques humaines (générique Rx)

Résumé destiné à une discussion avec un médecin. Ce n'est pas un conseil posologique ni une incitation à l'automédication.

## Preuves principales (résumés PubMed lus)
- **ATAC, analyse à 10 ans (PMID 21087898)** : anastrozole vs tamoxifène (1 mg vs 20 mg/j pendant 5 ans) chez des femmes ménopausées avec cancer du sein précoce. Survie sans maladie HR 0,91 (0,83-0,99) ; mortalité globale HR 0,95 (0,84-1,06). Fractures pendant le traitement 451 vs 351 ; événements indésirables graves liés au traitement moins fréquents (223 vs 369).
- **IBIS-II, résultats à long terme (PMID 31839281)** : prévention chez 3864 femmes ménopausées à risque, anastrozole 1 mg/j pendant 5 ans vs placebo. Cancer du sein HR 0,51 (0,39-0,66), 85 vs 165 cas ; décès 69 vs 70 ; pas d'excès de fractures ni de maladie cardiovasculaire observé. Moins de cancers non mammaires (147 vs 200), surtout cutanés non mélanomes.
- **Essai pilote chez l'homme obèse hypogonade (PMID 32499757)** : 23 hommes, 1 mg/j + perte de poids vs placebo + perte de poids, 6 mois. Testostérone plus haute et estradiol plus bas ; pas de différence de force musculaire ni de symptômes ; masse grasse perdue davantage ; cholestérol total et LDL ont moins baissé sous anastrozole.
- **Hommes hypofertiles (PMID 36217397)** : étude rétrospective, 105 patients, 1 mg/j pendant 3 mois ; amélioration des paramètres spermatiques et hormonaux, sans groupe témoin ; les auteurs demandent des essais randomisés.

## Statut hors AMM et surveillance
L'indication établie est le cancer du sein hormonodépendant chez la femme ménopausée. L'usage chez l'homme ou à visée de longévité est hors AMM. Les points de surveillance discutés en essai : densité osseuse, lipides, hormones (testostérone, estradiol). eGFR, HbA1c et K+ ne sont pas des paramètres documentés dans les résumés lus.

## Tier 3 : justification
Preuves de bon niveau mais dans une autre indication (oncologie), sans bénéfice démontré sur la survie globale ni sur des critères de vieillissement ; chez l'homme, un seul petit essai pilote sans bénéfice fonctionnel. Pas de preuve de longévité.

## Non vérifié
Contre-indications détaillées, pharmacocinétique et fonction hépatique/rénale : non lues dans les sources (mémoire, non vérifié). Texte intégral des essais non lu.

```json
{
 "id": "anastrozole",
 "tier": 3,
 "category": "cells",
 "rx": true,
 "name_fr": "Anastrozole",
 "name_en": "Anastrozole",
 "subtitle_fr": "Inhibiteur de l'aromatase : preuves solides en oncologie, aucune preuve de longévité chez l'humain",
 "subtitle_en": "Aromatase inhibitor: solid oncology evidence, no human longevity evidence",
 "verdict_fr": "Médicament sur ordonnance validé dans le cancer du sein postménopausique ; son usage « longévité » ou pour contrôler l'estradiol chez l'homme est hors AMM et repose sur de petits essais. À discuter uniquement avec un médecin.",
 "verdict_en": "Prescription drug established in postmenopausal breast cancer; use for 'longevity' or to control estradiol in men is off-label and rests on small trials. Discuss with a physician only.",
 "profile_fr": "Inhibiteur non stéroïdien de l'aromatase, il réduit la production d'estrogènes. Indication établie : cancer du sein hormonodépendant chez la femme ménopausée. Chez l'homme (hypogonadisme lié à l'obésité, hypofertilité), l'usage est hors AMM.",
 "profile_en": "Non-steroidal aromatase inhibitor that lowers estrogen production. Established indication: hormone-sensitive breast cancer in postmenopausal women. In men (obesity-related hypogonadism, subfertility) use is off-label.",
 "dose_form_fr": "Comprimé oral. Les essais cités ont étudié 1 mg par jour (ATAC et IBIS-II pendant 5 ans ; essai pilote chez l'homme obèse pendant 6 mois). Régimes observés dans les essais, pas une recommandation : la décision revient au médecin.",
 "dose_form_en": "Oral tablet. The cited trials studied 1 mg daily (ATAC and IBIS-II for 5 years; pilot trial in obese men for 6 months). Observed trial regimens, not a recommendation: the decision belongs to a physician.",
 "safety_fr": "Dans ATAC, les fractures étaient plus fréquentes sous anastrozole que sous tamoxifène pendant le traitement (451 vs 351), puis similaires après. Un suivi médical comprend typiquement la densité osseuse, les lipides et l'estradiol. Contre-indiqué avant la ménopause, pendant la grossesse et l'allaitement (mémoire, non vérifié). L'abaissement de l'estradiol chez l'homme peut avoir des effets osseux et lipidiques : dans l'essai pilote, le cholestérol total et LDL a moins baissé sous anastrozole, sans effet jugé cliniquement significatif par les auteurs.",
 "safety_en": "In ATAC, fractures were more frequent on anastrozole than tamoxifen during treatment (451 vs 351), then similar afterwards. Medical follow-up typically involves bone density, lipids and estradiol. Contraindicated before menopause, in pregnancy and breastfeeding (memory, not verified). Lowering estradiol in men may affect bone and lipids: in the pilot trial, total and LDL cholesterol fell less on anastrozole, with a minimal increase the authors judged unlikely to be clinically meaningful.",
 "human_evidence_fr": "ATAC (suivi médian 120 mois) : survie sans maladie améliorée vs tamoxifène (HR 0,91 ; IC95 % 0,83-0,99), sans différence de mortalité globale (HR 0,95). IBIS-II (3864 femmes à risque) : cancer du sein réduit de 49 % (HR 0,51 ; 85 vs 165 cas), sans différence de décès (69 vs 70). Chez l'homme : essai pilote randomisé (23 hommes obèses) avec testostérone plus haute et estradiol plus bas à 6 mois, sans gain de force musculaire ni de symptômes ; étude rétrospective de 105 hommes hypofertiles avec amélioration des paramètres spermatiques (sans témoin). Aucun essai de longévité ou de mortalité chez l'adulte en bonne santé.",
 "human_evidence_en": "ATAC (median follow-up 120 months): disease-free survival improved vs tamoxifen (HR 0.91; 95% CI 0.83-0.99), with no difference in overall mortality (HR 0.95). IBIS-II (3864 at-risk women): breast cancer reduced by 49% (HR 0.51; 85 vs 165 cases), no difference in deaths (69 vs 70). In men: randomized pilot trial (23 obese men) with higher testosterone and lower estradiol at 6 months but no gain in muscle strength or symptoms; retrospective study of 105 subfertile men with improved semen parameters (no control group). No longevity or mortality trial in healthy adults.",
 "pk_liver_fr": "Aucune donnée pharmacocinétique ou hépatique vérifiée dans les résumés lus ; à consulter dans le RCP (mémoire, non vérifié : métabolisme hépatique, demi-vie d'environ 2 jours).",
 "pk_liver_en": "No pharmacokinetic or hepatic data verified in the abstracts read; see the product label (memory, not verified: hepatic metabolism, half-life about 2 days).",
 "pmids": [
  "21087898",
  "31839281",
  "32499757",
  "36217397"
 ],
 "refs": [
  {
   "label": "ATAC 10-year analysis, Lancet Oncol 2010",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21087898/"
  },
  {
   "label": "IBIS-II long-term results, Lancet 2020",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31839281/"
  },
  {
   "label": "Anastrozole + weight loss in obese hypogonadal men, Front Endocrinol 2020",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32499757/"
  },
  {
   "label": "Anastrozole in subfertile men (retrospective), Transl Androl Urol 2022",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36217397/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.