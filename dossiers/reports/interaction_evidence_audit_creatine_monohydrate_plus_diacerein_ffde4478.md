<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_diacerein | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Classification: CAUTION (Severity 2/4)
No human clinical trial or case report has evaluated the co-administration of **creatine monohydrate** (OTC dietary supplement) and **diacerein** (prescription SYSADOA for osteoarthritis). A targeted NCBI PubMed query (`(creatine) AND (diacerein)`) returned only a single unrelated multi-drug fatal overdose report (PMID 26508377) mentioning *creatine kinase* and diacerein tablets, not supplemental creatine. Consequently, there is **no direct pharmacokinetic interaction** established between these agents, and **no clinical evidence of synergy** for the combination.

### 1. Pharmacokinetic Assessment (Absorption, Metabolism, Transporters, Excretion)
- **Diacerein / Rhein (PMID 9839088):** Orally administered diacerein is completely converted pre-systemically into its active metabolite **rhein**. Rhein is eliminated via hepatic Phase II conjugation to rhein glucuronide (~60%) and rhein sulfate (~20%), plus unchanged renal excretion (~20%). Steady-state is reached by the third administration (mean elimination half-life ~7–8 h), and a standard meal delays absorption while increasing absorbed amount by ~25%. Rhein is ~99% bound to plasma proteins via non-saturable binding, making displacement interactions unlikely. Mild-to-severe renal insufficiency (creatinine clearance < 2.4 L/h, i.e., < 40 mL/min) leads to rhein accumulation and is associated in pharmacokinetic literature with a 50% dose reduction requirement.
- **CYP450 Profile (PMID 29488228):** *In vitro* and *in silico* studies indicate diacerein (IC50 32.23 µM, Ki 30.80 µM) and rhein (IC50 6.08 µM, Ki 1.16 µM) inhibit CYP2C9, but this pathway does not intersect with creatine clearance.
- **Creatine Monohydrate (PMID 12793840):** Absorbed actively in the GI tract and distributed primarily via creatine transporters (with skeletal muscle acting as a saturable storage compartment). Creatine is **not metabolized by CYP450 or UGT enzymes**; its elimination relies on renal excretion and spontaneous non-enzymatic degradation to **creatinine**. No direct transporter competition or chemical chelation with diacerein or rhein has been demonstrated in humans.

### 2. Pharmacodynamic & Clinical Monitoring Overlaps
Despite lacking a classical enzyme- or protein-binding interaction, three indirect clinical factors justify a **CAUTION (2/4)** rating rather than NEUTRAL:
1. **Gastrointestinal Tolerance, Diarrhea & Dehydration (PMIDs 24515444, 25652235, 40095377):** In the 2014 Cochrane review, diacerein markedly increased diarrhea versus placebo (RR 3.52, 95% CI 2.42–5.11; absolute risk increase 24%, NNTH = 4; 95% CI 3–7). Post-marketing surveillance confirms GI adverse events (along with reddish urine) as diacerein's most common real-world reactions. Following the 2014 European Medicines Agency (EMA) Article 31 referral citing severe diarrhea and hepatotoxicity risks, diacerein use was restricted (contraindication in liver disease, not recommended in adults aged ≥ 65 years, and instruction to stop diacerein if diarrhea occurs; context in PMID 25652235). Although creatine is generally well tolerated in expert consensus (PMID 33557850), GI discomfort or loose stools can occur—particularly with high doses—which may obscure or compound diacerein-related diarrhea and dehydration risk.
2. **Confounding of Renal Function Monitoring (PMIDs 9839088, 12793840):** Because creatine degrades to creatinine, supplementation can elevate serum creatinine independently of true glomerular injury. This may complicate interpretation of routine renal blood panels used during diacerein therapy—both to screen for rhein accumulation risk (CrCl < 40 mL/min) and to assess potential pre-renal stress if diarrhea-induced dehydration develops.
3. **No Evidence of Combined Osteoarthritis Synergy (PMIDs 21311365, 24515444):** Diacerein provides minimal symptomatic pain relief in OA with low-to-moderate certainty, while a single 12-week RCT in postmenopausal women with knee OA found creatine plus resistance training improved physical function, lower-limb lean mass, and quality of life. These separate lines of evidence do **not** prove additive or synergistic efficacy when taken together.

### 3. Clinical Safety Framing
Because diacerein is a prescription medicine carrying EMA-mandated gastrointestinal and hepatic restrictions, decisions about adding, continuing, or pausing creatine monohydrate should be discussed solely with the **prescribing physician or pharmacist**. Clinicians reviewing laboratory results should be informed of creatine use so serum creatinine trends are interpreted accurately alongside hydration status and any GI symptoms.

```json
{
  "id": "creatine_monohydrate_plus_diacerein",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Diacerein",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Diacéréine",
  "name_en": "Creatine Monohydrate + Diacerein",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe établie, mais vigilance digestive et biologique (créatinine/rein)",
  "subtitle_en": "No direct pharmacokinetic interaction established; caution for GI/diarrhea overlap and creatinine monitoring",
  "verdict_fr": "Prudence (sévérité 2/4) : aucun essai clinique humain n'a évalué l'association créatine monohydrate et diacéréine, et aucune interaction pharmacocinétique directe n'est documentée. La vigilance repose sur le risque digestif (diarrhées fréquentes sous diacéréine, déshydratation) et sur l'élévation bénigne possible de la créatinine sérique liée à la créatine, susceptible de brouiller le suivi rénal requis avec ce médicament sur ordonnance. Discussion indispensable avec le médecin ou le pharmacien.",
  "verdict_en": "Caution (severity 2/4): no human clinical trial has assessed co-administration of creatine monohydrate and diacerein, and no direct pharmacokinetic interaction is established. Precaution centers on diacerein's high diarrhea/dehydration risk (which may be aggravated or masked by creatine-related GI upset) and creatine's potential to elevate serum creatinine, confounding renal monitoring relevant to diacerein safety. Discuss strictly with the prescribing physician or pharmacist.",
  "mechanism_fr": "Aucune voie métabolique commune majeure n'est identifiée. La diacéréine est un promédicament intégralement converti en rhéine avant la circulation systémique ; la rhéine est conjuguée par voie hépatique (glucuronide ~60 %, sulfate ~20 %) et éliminée par le rein (~20 % inchangée), avec une liaison protéique de ~99 % non saturable. Si la diacéréine et la rhéine inhibent le CYP2C9 in vitro, la créatine n'est pas métabolisée par les CYP450 ni les UGT : elle est captée par le muscle via des transporteurs dédiés, excrétée par voie rénale et dégradée de façon non enzymatique en créatinine. Les recoupements sont donc indirects : effets digestifs cumulatifs (selles molles, diarrhée) et biais d'interprétation de la créatininémie / clairance rénale, déterminante car la rhéine s'accumule en cas d'insuffisance rénale (ClCr < 2,4 L/h, soit < 40 mL/min).",
  "mechanism_en": "No major shared metabolic pathway is identified. Diacerein is completely converted pre-systemically to rhein, which undergoes hepatic conjugation (glucuronide ~60%, sulfate ~20%) and renal elimination (~20% unchanged), with non-saturable ~99% plasma protein binding. Although diacerein and rhein inhibit CYP2C9 in vitro, creatine bypasses CYP450 and UGT enzymes; it is distributed by creatine transporters, trapped in skeletal muscle, excreted renally, and spontaneously converted to creatinine. Overlaps are therefore indirect: potential additive GI distress (loose stools/diarrhea and dehydration) plus confounding of serum creatinine–based renal monitoring, which matters clinically because rhein accumulates in renal impairment (CrCl < 2.4 L/h, or < 40 mL/min).",
  "clinical_evidence_fr": "Aucune étude clinique humaine ni pharmacocinétique directe ne porte sur la paire (la seule mention croisée sur PubMed concerne une intoxication polymédicamenteuse citant la créatine kinase, non une supplémentation). Côté diacéréine, la revue Cochrane 2014 confirme un bénéfice symptomatique minimal dans l'arthrose et une nette hausse des diarrhées (RR 3,52 ; IC 95 % 2,42–5,11 ; NNTH = 4), tandis que l'analyse bénéfice-risque post-EMA (2015) souligne les restrictions liées aux diarrhées sévères et aux troubles hépatiques. Une revue de pharmacovigilance 2025 confirme la prédominance des événements digestifs et des urines rougeâtres. Côté créatine, un essai randomisé de 12 semaines dans la gonarthrose montre un bénéfice fonctionnel avec renforcement musculaire, et le consensus 2021 confirme sa bonne tolérance générale ; aucune synergie clinique de l'association n'est prouvée.",
  "clinical_evidence_en": "No direct human clinical or pharmacokinetic study evaluates this pair (the lone PubMed co-mention involves a multi-drug overdose citing creatine kinase rather than supplementation). For diacerein, the 2014 Cochrane review found minimal symptomatic OA benefit alongside substantially higher diarrhea risk (RR 3.52; 95% CI 2.42–5.11; NNTH = 4). A 2015 benefit-risk review documents the 2014 EMA restrictions stemming from severe diarrhea and hepatotoxicity concerns, and a 2025 post-marketing systematic review reaffirms GI events and reddish urine as leading real-world adverse effects. For creatine, one 12-week RCT in postmenopausal women with knee OA reported improved physical function with resistance training, and a 2021 expert consensus supports overall tolerability; however, combined efficacy or synergy remains untested.",
  "guidance_fr": "La diacéréine étant un médicament soumis à prescription et encadré par des restrictions réglementaires strictes (risques de diarrhée sévère et d'atteinte hépatique ; non recommandée chez les 65 ans et plus), toute prise conjointe de créatine monohydrate doit être discutée uniquement avec le médecin prescripteur ou le pharmacien. En consultation, il est recommandé de signaler systématiquement la créatine avant tout bilan rénal afin d'éviter une mauvaise interprétation d'une hausse de créatininémie (éventuelle discussion de marqueurs alternatifs), et de surveiller avec le professionnel de santé toute apparition de selles liquides, diarrhée, signes de déshydratation ou symptômes hépatiques (fatigue inhabituelle, ictère, urines foncées). Ne pas initier ni ajuster la diacéréine sans avis médical.",
  "guidance_en": "Because diacerein is a prescription medication with strict regulatory safety restrictions (severe diarrhea and hepatotoxicity warnings; not recommended for adults aged 65 and older), any concurrent creatine monohydrate use should be discussed strictly with the prescribing physician or pharmacist. Disclose creatine supplementation before routine kidney blood tests so clinicians can interpret serum creatinine accurately (and discuss alternative renal markers if clinically appropriate). Patients and clinicians should watch for loose stools, diarrhea, dehydration cues, or warning signs of liver injury (unexplained fatigue, jaundice, dark urine) and seek prompt medical advice if gastrointestinal or hepatic symptoms arise. Discuss any dose adjustments or stopping rules—including what to do if diarrhea develops—with the prescribing physician.",
  "pmids": [
    "9839088",
    "12793840",
    "21311365",
    "24515444",
    "25652235",
    "29488228",
    "33557850",
    "40095377"
  ],
  "refs": [
    {
      "label": "Nicolas P et al. (1998) Clin Pharmacokinet — Clinical pharmacokinetics of diacerein",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9839088/"
    },
    {
      "label": "Persky AM et al. (2003) Clin Pharmacokinet — Pharmacokinetics of creatine",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12793840/"
    },
    {
      "label": "Fidelix TS et al. (2014) Cochrane Syst Rev — Diacerein for osteoarthritis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24515444/"
    },
    {
      "label": "Panova E & Jones G (2015) Drug Saf — Benefit-risk assessment of diacerein (EMA)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25652235/"
    },
    {
      "label": "Antonio J et al. (2021) JISSN — Common questions on creatine supplementation",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33557850/"
    },
    {
      "label": "Neves M Jr et al. (2011) MSSE — Creatine supplementation in knee osteoarthritis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21311365/"
    }
  ]
}
```