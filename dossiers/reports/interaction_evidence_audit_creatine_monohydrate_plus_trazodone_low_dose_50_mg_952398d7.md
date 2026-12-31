<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_trazodone_low_dose_50_mg | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction / Interaction audit : créatine monohydrate + trazodone (50 mg)

**Verdict : NEUTRAL (sévérité 1)** — par défaut, faute de données.

## Recherche / Search
- PubMed « creatine AND trazodone » : 9 résultats, tous lus par titre : aucun n'étudie cette association (cas cliniques de syndrome sérotoninergique, rhabdomyolyse, syndrome malin des neuroleptiques ; études de cardiotoxicité chez le rat). Résumé lu pour 36072169 uniquement.
- Résumés lus : 41558805, 28615996, 36072169.
- Non lu : aucune étude d'interaction pharmacocinétique ; seuls 3 PMID ont été lus en résumé.

## Lecture des sources / What the sources say
- **41558805** (revue systématique, 5 essais randomisés, créatine 2-10 g/jour, 4-8 semaines, en appoint) : bien tolérée ; hypomanie/manie chez 2 sur 17 participants ; une seule étude avec un ISRS (escitalopram). Pas de trazodone.
- **28615996** (position ISSN) : sûre jusqu'à 30 g/jour pendant 5 ans chez des sujets sains et des patients ; pas une étude d'interaction.
- **36072169** (cas) : syndrome sérotoninergique sous trazodone + sertraline après ajout de quétiapine ; sans lien avec la créatine.

## Limites importantes / Key caveat
**FR : L'absence de données n'est pas une preuve de neutralité.** Le classement NEUTRAL signifie « aucun signal trouvé », pas « démontré sans risque ».
**EN: Absence of data is not proof of neutrality.** NEUTRAL here means "no signal found", not "shown to be risk-free".

## Cadre / Framing
La trazodone est un médicament sur ordonnance : toute association est à discuter avec le médecin ou le pharmacien. Aucun conseil de dose personnel. / Trazodone is prescription-only: discuss any combination with a doctor or pharmacist. No personal dosing advice.

```json
{
 "id": "creatine_monohydrate_plus_trazodone_low_dose_50_mg",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Trazodone (Low-Dose 50 mg)",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Créatine monohydrate + Trazodone (faible dose, 50 mg)",
 "name_en": "Creatine Monohydrate + Trazodone (Low-Dose 50 mg)",
 "subtitle_fr": "Aucune interaction documentée ; absence de données ≠ preuve d'innocuité",
 "subtitle_en": "No documented interaction; absence of data is not proof of safety",
 "verdict_fr": "NEUTRE (sévérité 1) par défaut : aucune étude ni rapport d'interaction directe trouvé sur PubMed. L'absence de données n'est pas une preuve de neutralité.",
 "verdict_en": "NEUTRAL (severity 1) by default: no study or report of a direct interaction found on PubMed. Absence of data is not proof of neutrality.",
 "mechanism_fr": "Aucun mécanisme d'interaction n'est établi dans les sources lues. La créatine est un substrat énergétique musculaire/cérébral ; la trazodone est un antidépresseur à action sérotoninergique. Aucune voie commune démontrée n'a été retrouvée dans les sources lues.",
 "mechanism_en": "No interaction mechanism is established in the sources read. Creatine is a muscle/brain energy substrate; trazodone is a serotonergic antidepressant. No shared pathway was shown in the sources read.",
 "clinical_evidence_fr": "La recherche PubMed « creatine AND trazodone » (9 résultats) ne montre aucun essai ni étude d'interaction : ce sont des cas cliniques ou des études animales sur la trazodone seule ou avec d'autres médicaments. Une revue systématique d'essais randomisés (PMID 41558805 ; 5 essais, créatine 2 à 10 g/jour pendant 4 à 8 semaines en appoint) rapporte la créatine plutôt bien tolérée en association à des antidépresseurs ISRS ; 2 participants sur 17 ont présenté une hypomanie/manie. Aucun essai avec la trazodone. La position de l'ISSN (PMID 28615996) juge la créatine sûre chez des sujets sains et des populations de patients, jusqu'à 30 g/jour pendant 5 ans ; ce n'est pas une étude d'interaction. Le cas PMID 36072169 (syndrome sérotoninergique sous trazodone, sertraline et quétiapine) ne concerne pas la créatine et ne sert qu'à rappeler les risques propres à la trazodone en association avec d'autres agents sérotoninergiques.",
 "clinical_evidence_en": "The PubMed search 'creatine AND trazodone' (9 results) shows no interaction trial or study: they are case reports or animal studies on trazodone alone or with other drugs. A systematic review of randomized trials (PMID 41558805; 5 trials, creatine 2 to 10 g/day for 4 to 8 weeks as add-on) reports creatine as generally well tolerated alongside SSRI antidepressants; 2 of 17 participants had hypomania/mania. No trial used trazodone. The ISSN position stand (PMID 28615996) considers creatine safe in healthy people and patient populations up to 30 g/day for 5 years; it is not an interaction study. The case in PMID 36072169 (serotonin syndrome on trazodone, sertraline and quetiapine) does not involve creatine and only recalls the risks specific to trazodone combined with other serotonergic agents.",
 "guidance_fr": "Trazodone : médicament sur ordonnance. Si vous prenez ou envisagez la créatine avec la trazodone, à discuter avec votre médecin ou votre pharmacien, surtout en cas de maladie rénale, de trouble bipolaire ou d'autres médicaments sérotoninergiques. Ne modifiez ni n'arrêtez un traitement sans avis médical. Les données ne permettent aucune recommandation de dose personnelle.",
 "guidance_en": "Trazodone is a prescription drug. If you take or are considering creatine with trazodone, discuss it with your doctor or pharmacist, especially with kidney disease, bipolar disorder or other serotonergic drugs. Do not change or stop a treatment without medical advice. The data do not allow any personal dose recommendation.",
 "pmids": [
  "41558805",
  "28615996",
  "36072169"
 ],
 "refs": [
  {
   "label": "PubMed 41558805 – Creatine monohydrate in mental disorders, systematic review of RCTs (Can J Psychiatry)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41558805/"
  },
  {
   "label": "PubMed 28615996 – ISSN position stand: safety and efficacy of creatine",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28615996/"
  },
  {
   "label": "PubMed 36072169 – Serotonin syndrome on trazodone and sertraline (case report)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36072169/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.