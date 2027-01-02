<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_tolperisone_post_stroke_spasticity | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Tolperisone (Post-Stroke Spasticity)

**Classification:** `NEUTRAL` (severity **1/4**) | **Scope:** OTC × Rx

### 1. Direct Evidence Screen
A live NCBI PubMed query combining `tolperisone` with `vitamin D`, `cholecalciferol`, `calcitriol`, or `ergocalciferol` returned **0 direct hits**. This assessment therefore synthesizes verified pharmacokinetic pathways, regulatory safety records, and separate post-stroke clinical evidence.

### 2. Pharmacokinetic Evaluation
- **Tolperisone metabolism:** Human liver microsome and recombinant studies show roughly equal P450-dependent and P450-independent clearance, led by **CYP2D6** (minor **CYP2C19, CYP1A2, CYP2B6**) plus a presumptive microsomal reductase forming carbonyl-reduced metabolites (Dalmadi et al., 2003, PMID 12695352). Tolperisone competitively inhibited CYP2D6 in vitro (dextromethorphan Ki = 17 µM; bufuralol Ki = 30 µM). **CYP3A4 is not a major pathway.**
- **Interindividual variability:** Oral tolperisone (150 mg) varies widely by genotype and smoking. In Caucasian volunteers (n=28), AUCinf rose 2.1-fold (`*1/*4`), 3.4-fold (`*1/*5`), and 8.5-fold (one `*4/*4` poor metabolizer) vs CYP2D6 `*1/*1`; CYP2C19 `*1/*2` reduced CL/F by 65.7% without significant AUC shift (Pawlowska et al., 2015, PMID 25953735). In Korean subjects (n=184), AUC0-∞ rose 3.14-fold (`CYP2D6*10/*10`) and 3.59-fold (CYP2C19 PM), fell 38.5% in smokers, and differed 25.9-fold across combined extremes (Byeon et al., 2023, PMID 37728834).
- **Vitamin D3 pathway:** Cholecalciferol undergoes hepatic 25-hydroxylation (CYP2R1/CYP27A1), renal activation (CYP27B1), and catabolism (CYP24A1). Although VDR signaling can modulate CYP3A4 in experimental models, it is not an established clinical inducer or inhibitor of CYP2D6, CYP2C19, or microsomal reductases.
- **Absorption / chelation:** No cation chelation or binding conflict occurs between cholecalciferol and tolperisone hydrochloride.

### 3. Pharmacodynamic & Safety Profile
- **No overlapping toxicity:** Vitamin D3 does not potentiate tolperisone's central effects, hypotension, or hypersensitivity reactions; tolperisone has no documented impact on calcium homeostasis, renal activation, or hypercalcemia risk.
- **Independent tolperisone risk:** Following its 2012 review (confirmed 18 October 2012), **EMA** restricted oral tolperisone to **adult post-stroke spasticity** and revoked injectable formulations due to hypersensitivity reports, matching oral Mydocalm anaphylaxis cases occurring within 1 hour (Ribi et al., 2003, PMID 12947534).

### 4. Post-Stroke Clinical Evidence (Monotherapy Only)
- **Tolperisone:** In a 12-week double-blind RCT (n=120, 300–900 mg/day), Ashworth scores fell 1.03 ± 0.71 vs 0.47 ± 0.54 placebo (P<0.0001; ≥1-point response 78.3% vs 45%), with 19 vs 26 adverse events and no active-arm withdrawals (Stamenova et al., 2005, PMID 15885050). However, a Cochrane review (7 RCTs, n=403; high bias risk in 6/7) found no significant pooled effect for systemic agents vs placebo (n=160; OR 1.66, 95% CI 0.21–13.07; I²=85%), higher adverse-event risk (RR 1.65, 95% CI 1.12–2.42), and insufficient evidence on function (Lindsay et al., 2016, PMID 27711973).
- **Vitamin D3:** A multicenter RCT of cholecalciferol 2,000 IU/day vs placebo for 8 weeks in acute post-stroke rehabilitation (n=100; 97 completed) showed **no Barthel Index gain** (19.0 ± 14.8 vs 19.5 ± 13.1, p=0.88) or secondary-outcome difference (Momosaki et al., 2019, PMID 31181657). Conversely, a 2025 meta-analysis of 6 studies (n=42–123) reported modest improvements in lower-extremity BRS (MD 0.59, 95% CI 0.27–0.91), NIHSS (MD −1.47, 95% CI −2.03 to −0.90), and mRS (MD −0.91, 95% CI −1.25 to −0.56) (Murbawani et al., 2025, PMID 40951470). Without co-administration trials and given mixed monotherapy data, **synergy is unproven**.

### 5. Clinical Framing (Physician / Pharmacist Discussion Only)
No specific interaction restriction or dose separation is needed between vitamin D3 and tolperisone. Decisions regarding post-stroke supplementation or prescriptions belong strictly to the physician or pharmacist, covering serum 25(OH)D testing before supplementing, vigilance for tolperisone hypersensitivity symptoms, and review of concomitant CYP2D6 substrates or inhibitors.

```json
{
  "id": "vitamin_d3_plus_tolperisone_post_stroke_spasticity",
  "pair_a": "Vitamin D3",
  "pair_b": "Tolperisone (Post-Stroke Spasticity)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Tolpérisone (spasticité post-AVC)",
  "name_en": "Vitamin D3 + Tolperisone (Post-Stroke Spasticity)",
  "subtitle_fr": "Aucune interaction PK/PD directe établie ; les effets post-AVC de la vitamine D3 restent indépendants de la tolpérisone.",
  "subtitle_en": "No direct PK/PD interaction identified; vitamin D3 post-stroke outcomes remain independent of tolperisone.",
  "verdict_fr": "NEUTRE (sévérité 1/4) : aucune étude humaine n'a évalué l'association directe vitamine D3 + tolpérisone, et aucune interaction pharmacocinétique ou pharmacodynamique cliniquement pertinente n'est documentée entre ces deux molécules. Elles n'exercent ni synergie antispastique démontrée ni majoration mutuelle de toxicité. La tolpérisone étant un médicament sur ordonnance (restreint par l'EMA en 2012 à la spasticité post-AVC chez l'adulte), toute prise conjointe ou adaptation relève d'une discussion avec le médecin ou le pharmacien, notamment au regard des risques propres de la tolpérisone (hypersensibilité) et du statut vitaminique D du patient.",
  "verdict_en": "NEUTRAL (severity 1/4): no human study has evaluated direct co-administration of vitamin D3 and tolperisone, and no clinically relevant pharmacokinetic or pharmacodynamic interaction is documented between the two agents. There is neither proven synergistic antispastic benefit nor mutual potentiation of toxicity. Because tolperisone is a prescription drug (restricted by EMA in 2012 to adult post-stroke spasticity), concurrent use or any change should be discussed strictly with a physician or pharmacist, accounting for tolperisone's independent hypersensitivity risk and the patient's vitamin D status.",
  "mechanism_fr": "Leurs voies métaboliques divergent nettement. La tolpérisone est transformée environ pour moitié via les cytochromes P450 — surtout CYP2D6 (et secondairement CYP2C19, CYP1A2, CYP2B6) — et pour moitié par une réductase microsomale indépendante des P450 (PMID 12695352), sans rôle majeur de CYP3A4. Son exposition varie fortement selon les polymorphismes CYP2D6/CYP2C19 et le tabagisme (PMID 25953735 ; 37728834). La vitamine D3 (cholécalciférol) est activée par CYP2R1/CYP27A1 puis CYP27B1 et dégradée par CYP24A1. Bien que la signalisation VDR puisse moduler CYP3A4 dans des modèles expérimentaux, elle n'est pas reconnue comme inductrice ou inhibitrice clinique de CYP2D6/CYP2C19. Aucune chélation digestive ni interférence sur la calcémie, le système nerveux central ou l'hypersensibilité n'est attendue.",
  "mechanism_en": "Their metabolic pathways are largely distinct. Tolperisone undergoes roughly equal P450-dependent and P450-independent microsomal biotransformation—principally via CYP2D6 (with minor CYP2C19, CYP1A2, and CYP2B6 contributions) and a presumptive microsomal reductase (PMID 12695352)—rather than CYP3A4. Its systemic exposure varies widely with CYP2D6/CYP2C19 genotypes and smoking status (PMID 25953735; 37728834). Vitamin D3 (cholecalciferol) is hydroxylated by CYP2R1/CYP27A1 and CYP27B1 and cleared via CYP24A1. Although vitamin D receptor signaling can modulate CYP3A4 experimentally, it is not an established clinical modulator of CYP2D6 or CYP2C19. No gastrointestinal chelation, calcium-homeostasis clash, or overlapping CNS or hypersensitivity mechanism is expected.",
  "clinical_evidence_fr": "Recherche PubMed directe (tolpérisone + vitamine D) : 0 résultat. Les données proviennent donc d'études distinctes. Pour la tolpérisone dans la spasticité post-AVC, un ECR de 12 semaines (n=120, 300–900 mg/j) a réduit le score d'Ashworth (−1,03 vs −0,47 placebo, P<0,0001) (PMID 15885050), mais une revue Cochrane (7 ECR, n=403) juge les preuves insuffisantes sur la fonction (PMID 27711973) et des cas d'anaphylaxie orale sont décrits (PMID 12947534). Pour la vitamine D3 post-AVC, un ECR multicentrique (n=100, 2 000 UI/j sur 8 semaines) n'a pas amélioré le gain d'indice de Barthel (19,0 vs 19,5, p=0,88) (PMID 31181657), tandis qu'une méta-analyse 2025 (6 études, n=42–123) rapporte de modestes améliorations sur BRS, NIHSS et mRS (PMID 40951470). Aucun essai combiné ne confirme une synergie.",
  "clinical_evidence_en": "Direct PubMed search (tolperisone + vitamin D) yielded 0 hits; evidence rests on separate agent studies. For tolperisone in post-stroke spasticity, a 12-week double-blind RCT (n=120, 300–900 mg/day) reduced Ashworth scores (−1.03 vs −0.47 placebo, P<0.0001) (PMID 15885050), whereas a Cochrane review (7 RCTs, n=403) found insufficient evidence for functional gain and higher adverse-event risk across systemic drugs (PMID 27711973); oral anaphylaxis cases are also documented (PMID 12947534). For vitamin D3 after stroke, a multicenter RCT (n=100, 2,000 IU/day for 8 weeks) showed no Barthel Index gain (19.0 vs 19.5, p=0.88) (PMID 31181657), while a 2025 meta-analysis (6 studies, n=42–123) reported modest improvements in BRS, NIHSS, and mRS (PMID 40951470). No combined trial supports synergy.",
  "guidance_fr": "Approche réservée à une discussion avec le médecin traitant, le neurologue ou le pharmacien (aucune recommandation posologique personnelle). Aucune séparation de prise ni contre-indication spécifique entre vitamine D3 et tolpérisone n'est justifiée par les données actuelles. En pratique clinique post-AVC, discuter avec le prescripteur : (1) la pertinence de vérifier la 25(OH)D sérique avant toute supplémentation, (2) les antécédents d'allergie ou signes d'hypersensibilité sous tolpérisone (éruption, gêne respiratoire, hypotension — motif de la restriction EMA 2012), et (3) les autres traitements associés métabolisés par CYP2D6 ou inhibiteurs de CYP2D6, la tolpérisone présentant aussi une inhibition compétitive de CYP2D6 in vitro (PMID 12695352).",
  "guidance_en": "Strictly for discussion with the prescribing physician, neurologist, or pharmacist (no personal dosing advice). Current evidence requires no dose separation and identifies no specific contraindication between vitamin D3 and tolperisone. During post-stroke care review, topics to discuss with a clinician include: (1) checking serum 25(OH)D before supplementing rather than assuming benefit or taking unmonitored high doses, (2) prior allergy history and prompt recognition of tolperisone hypersensitivity symptoms (rash, dyspnea, hypotension—basis of the 2012 EMA restriction), and (3) any concomitant Rx CYP2D6 substrates or inhibitors, as tolperisone exhibits wide CYP2D6-driven exposure variability and competitive CYP2D6 inhibition in vitro (PMID 12695352).",
  "pmids": [
    "12695352",
    "25953735",
    "37728834",
    "15885050",
    "27711973",
    "12947534",
    "31181657",
    "40951470"
  ],
  "refs": [
    {
      "label": "EMA Tolperisone Referral (2012)",
      "url": "https://www.ema.europa.eu/en/medicines/human/referrals/tolperisone"
    },
    {
      "label": "Dalmadi et al. 2003 (PMID 12695352) - Tolperisone Metabolism",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12695352/"
    },
    {
      "label": "Byeon et al. 2023 (PMID 37728834) - CYP2D6/CYP2C19 & Smoking",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37728834/"
    },
    {
      "label": "Stamenova et al. 2005 (PMID 15885050) - Post-Stroke RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15885050/"
    },
    {
      "label": "Lindsay et al. 2016 (PMID 27711973) - Cochrane Review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27711973/"
    },
    {
      "label": "Murbawani et al. 2025 (PMID 40951470) - Vitamin D Post-Stroke Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40951470/"
    }
  ]
}
```