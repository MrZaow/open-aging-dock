<!-- task_key=supplement_evidence_audit:l_anserine | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: L-Anserine (`l_anserine`) — Verdict: TIER_3

### 1. Executive Summary
L-anserine (β-alanyl-3-methyl-L-histidine) is a methylated histidine dipeptide abundant in poultry and pelagic fish muscle, marketed for cognitive aging and antioxidant support. Human evidence supports **TIER_3 (preliminary)** in `brain`: modest cognitive signals exist in older adults and mild cognitive impairment (MCI), but isolated L-anserine rests on one small completer-only trial, most RCTs used a 3:1 anserine/carnosine blend from a single research group, and human serum carnosinase-1 (CN1) rapidly hydrolyzes it.

### 2. Human Clinical Evidence
- **Meta-analysis (PMID 33806459, Caruso 2021):** PRISMA/PICOS review of 5 trials administering carnosine/anserine (1 g/day, 12 weeks). Showed preliminary improvement in global cognitive function in elderly and MCI cohorts, with no effect on depressive symptoms; larger, longer trials were requested.
- **Pure L-anserine MCI RCT (PMID 33472172, Masuoka 2021):** Only cognitive RCT of isolated L-anserine. Of 58 screened, 36 MCI adults were randomized to 500 mg/day or placebo for 12 weeks; 30 completers were analyzed (n=15/arm; 16.7% dropout). MMSE change: +1.9 ± 2.0 vs 0 ± 2.8 (p=0.036; intake-adjusted p=0.0176). Small sample, completer-only analysis, and no independent replication limit certainty.
- **3:1 Blend RCTs (750 mg anserine + 250 mg carnosine/day):**
  - *Hisatsune 2016 (PMID 26682691):* 3-month RCT (n=39 completers, 60–78 y) preserved WMS-LM delayed recall (p=0.0128; second RCT p=0.0202) and posterior cingulate ASL-MRI perfusion (p=0.0248), reducing CCL-2 and IL-8.
  - *Masuoka 2019 (PMID 31319510):* 12-week MCI RCT (n=54). Overall gloCDR improved (p=0.023), while overall MMSE, WMS, and ADAS were **null**. Benefit appeared in APOE4+ subgroup (MMSE p=0.025; gloCDR p=0.026).
  - *Ding 2018 (PMID 29896423):* 12-month sub-analysis (n=68, ≥65 y) preserved WMS-LM (F[1,65]=4.2003, p=0.0445) and frontal blood flow (FWE p<0.001); APOE4+ carriers showed preserved prefrontal ASL perfusion (p=0.002) and DTI microstructure (p=0.003), unlike APOE4−.
- **Acute Redox RCT (PMID 32325914, Alkhatib 2020):** Crossover in 10 healthy men (15 or 30 mg/kg post-exercise). SOD rose 50% (p<0.001, d=0.8) and CAT stayed preserved, yet GSSG rose (p<0.001) and GSH/GSSG dropped (p<0.01).

### 3. Oral Bioavailability & CN1 Pharmacokinetics
Contrary to "carnosinase-resistant" marketing, human data confirm substantial hydrolysis:
- **Everaert 2019 (PMID 30302566):** Oral pure anserine (4, 10, 20 mg/kg BW) crosses the gut intact via PEPT1 with plasma Cmax of 0.54, 1.10, and 3.12 µM (urinary Cmax: 0.09, 0.41, 0.72 mg/mg creatinine). Inter-individual plasma variance tracks serum CN1 activity (R²=0.75) and content (R²=0.77).
- **de Jager 2023 (PMID 37081019):** Human plasma in vitro t1/2 is 2.14 ± 0.58 min versus 1.20 ± 0.36 min for carnosine (~1.8× longer) and 34.9 ± 14.6 min for balenine (16.3× longer). Rodents lack circulating CN1, inflating preclinical efficacy.

### 4. Safety, Regulatory Limits & Interactions
- **EFSA / NIH / FDA:** No UL established by EFSA or NIH ODS; no standalone FDA GRAS entry (21 CFR). Purified extracts may fall under EU Novel Food Regulation (EU) 2015/2283.
- **LiverTox & Adverse Signals:** Absent from NIDDK LiverTox (NBK547852), with no documented DILI. Cognitive trials (3–12 mo) showed good tolerability. At 30 mg/kg post-exercise (PMID 32325914), mild transient ALT (GPT) and CK-MB elevations (p<0.05) plus higher MCV and lower MCHC (p<0.001) occurred; AST and myoglobin were unchanged.
- **Drug Interactions:** None clinically documented; formal CYP450 interaction studies are absent.

### 5. Evidence Gaps
Independent multi-center RCTs of **isolated L-anserine** with pre-registered primary endpoints, ITT analysis, CN1 phenotyping, and systematic safety labs are required before upgrading above `TIER_3`.

```json
{
  "id": "l_anserine",
  "tier": 3,
  "category": "brain",
  "name_fr": "L-Ansérine",
  "name_en": "L-Anserine",
  "subtitle_fr": "Dipeptide méthylé (β-alanyl-3-méthyl-L-histidine) aux données cognitives préliminaires, dégradé par la CN1",
  "subtitle_en": "Methylated dipeptide (β-alanyl-3-methyl-L-histidine) with preliminary cognitive data and rapid CN1 cleavage",
  "verdict_fr": "TIER 3 — Preuves préliminaires. L’intérêt clinique repose surtout sur des mélanges ansérine/carnosine (3:1, 1 g/j) issus principalement d’un même groupe japonais, avec des effectifs modestes (n=30 à 68) et des critères secondaires parfois nuls. Seul un essai pilote sur la L-ansérine pure (500 mg/j, 12 semaines, n=30 analysés) montre un gain modeste au MMSE dans le trouble cognitif léger (TCL). Contrairement au discours marketing, sa demi-vie plasmatique humaine reste très courte (~2,1 min) sous l’action de la carnosinase sérique CN1. Tolérance à court terme rassurante, mais des essais multicentriques indépendants sur la molécule isolée manquent avant de recommander son usage systématique contre le vieillissement.",
  "verdict_en": "TIER 3 — Preliminary evidence. Clinical support relies mainly on 3:1 anserine/carnosine blends (1 g/day) conducted largely by a single Japanese research consortium, with small samples (n=30–68) and several null secondary endpoints. Only one pilot RCT tested isolated L-anserine for cognition (500 mg/day, 12 weeks, n=30 completers), showing a modest MMSE gain in mild cognitive impairment (MCI). Contrary to supplement claims, human plasma half-life remains very short (~2.1 min) due to serum carnosinase-1 (CN1) hydrolysis. Short-term tolerability appears reassuring, yet larger independent multi-center trials of pure L-anserine are required before endorsing it for routine anti-aging use.",
  "profile_fr": "La L-ansérine (β-alanyl-3-méthyl-L-histidine) est un dipeptide imidazolé naturellement abondant dans le muscle squelettique de la volaille et des poissons pélagiques (thon, bonite), absent à l’état endogène dans le muscle humain. Elle partage avec la carnosine des propriétés biologiques plausibles pour le vieillissement : tampon pH intracellulaire, piégeage d’espèces réactives carbonylées et de l’acide hypochloreux (HClO) produit par la myéloperoxydase, et modulation de chimiokines inflammatoires. Sa principale limite traductionnelle réside dans la divergence inter-espèces : les rongeurs sont dépourvus de CN1 sérique circulante, ce qui amplifie fortement les effets précliniques comparés à l’humain.",
  "profile_en": "L-anserine (β-alanyl-3-methyl-L-histidine) is a methylated histidine-containing dipeptide abundant in poultry and pelagic fish skeletal muscle (tuna, bonito) but absent endogenously from human muscle. Like carnosine, it exhibits aging-relevant mechanisms: intracellular pH buffering, scavenging of hypochlorous acid (HClO) generated by myeloperoxidase, anti-carbonyl/antioxidant activity, and attenuation of inflammatory chemokines. Its main translational limitation is inter-species divergence: rodents lack circulating serum CN1, which exaggerates oral systemic exposure and preclinical efficacy relative to humans.",
  "dose_form_fr": "Dans les essais cognitifs humains, les doses étudiées sont de 500 mg/j pour la L-ansérine pure (12 semaines, TCL) ou de 750 mg d’ansérine + 250 mg de carnosine/j (ratio 3:1, 1 g/j sur 3 à 12 mois). En aigu après exercice, 15 et 30 mg/kg ont été testés chez l’homme jeune (~1 à 2,1 g pour 70 kg). Aucune dose optimale standardisée ni galénique à libération retardée validée cliniquement n’est établie chez l’humain. Les compléments proviennent d’extraits purifiés de volaille ou de poisson (parfois associés à la carnosine) ou de synthèse ; vérifier la teneur réelle en ansérine libre plutôt que le poids brut d’extrait.",
  "dose_form_en": "Human cognitive trials tested 500 mg/day of pure L-anserine (12 weeks, MCI) or 750 mg anserine + 250 mg carnosine/day (3:1 blend, 1 g/day for 3–12 months). Acute post-exercise studies used 15 and 30 mg/kg in healthy men (~1–2.1 g for a 70 kg adult). No standardized optimal anti-aging dose or clinically validated delayed-release formulation exists. Commercial products derive from purified poultry or fish extracts (often blended with carnosine) or synthesis; verify actual free anserine content rather than crude extract mass.",
  "safety_fr": "Aucune limite supérieure de sécurité (UL) n’est établie par l’EFSA ni par le NIH ODS, et la L-ansérine isolée ne dispose pas de statut GRAS dédié aux États-Unis (21 CFR) ; les extraits purifiés peuvent relever du règlement européen Novel Food (UE) 2015/2283. Aucun dossier d’hépatotoxicité médicamenteuse n’est recensé dans la base NIDDK LiverTox. Les essais cognitifs de 3 à 12 mois rapportent une bonne tolérance. À forte dose aiguë post-exercice (30 mg/kg, n=10), de légères hausses transitoires d’ALAT (GPT), de CK-MB et du VGM avec baisse du ratio GSH/GSSG ont été observées. Aucune interaction médicamenteuse clinique documentée, mais aucune étude formelle d’interaction CYP.",
  "safety_en": "Neither EFSA nor the NIH ODS has established a Tolerable Upper Intake Level (UL), and isolated L-anserine has no standalone US FDA GRAS regulation (21 CFR); purified extracts may fall under EU Novel Food Regulation (EU) 2015/2283. It is absent from the NIDDK LiverTox database, with no documented drug-induced liver injury. Cognitive trials lasting 3–12 months report reassuring tolerability. In one acute post-exercise crossover (30 mg/kg, n=10), minor transient ALT (GPT), CK-MB, and MCV rises alongside reduced GSH/GSSG occurred. No clinical drug interactions are documented, though formal CYP interaction studies are lacking.",
  "human_evidence_fr": "Une méta-analyse PRISMA (Caruso 2021, 5 études, PMID 33806459) rapporte une amélioration modeste de la cognition globale avec carnosine/ansérine (1 g/j, 12 semaines), sans effet sur la dépression. Sur la molécule pure, un seul essai randomisé dans le TCL (Masuoka 2021, n=36 inclus, n=30 analysés, 500 mg/j × 12 sem.) montre +1,9 ± 2,0 vs 0 ± 2,8 au MMSE (p=0,036 ; ajusté p=0,0176). Les autres essais (3:1, 750/250 mg/j) incluent Hisatsune 2016 (rappel différé WMS-LM, p=0,0128 ; débit cortical ASL-MRI, p=0,0248, n=39), Masuoka 2019 (n=54 TCL : gloCDR p=0,023 mais MMSE/WMS/ADAS globaux nuls ; signal APOE4+) et Ding 2018 (12 mois, n=68 : débit préfrontal APOE4+ p=0,002). Alkhatib 2020 (n=10) note +50 % de SOD après effort mais baisse du GSH/GSSG.",
  "human_evidence_en": "A PRISMA meta-analysis (Caruso 2021, 5 studies, PMID 33806459) found modest global cognitive improvement with carnosine/anserine (1 g/day, 12 weeks) and no effect on depressive symptoms. For isolated L-anserine, only one MCI RCT exists (Masuoka 2021, n=36 randomized, n=30 completers, 500 mg/day × 12 weeks): MMSE change +1.9 ± 2.0 vs 0 ± 2.8 (p=0.036; adjusted p=0.0176). Blend trials (3:1, 750/250 mg/day) include Hisatsune 2016 (WMS-LM delayed recall p=0.0128; PCC ASL-MRI blood flow p=0.0248, n=39), Masuoka 2019 (n=54 MCI: gloCDR p=0.023, overall MMSE/WMS/ADAS null; APOE4+ subgroup signal), and Ding 2018 (12 mo, n=68: APOE4+ prefrontal perfusion p=0.002). Alkhatib 2020 (n=10) found +50% SOD post-exercise but lower GSH/GSSG.",
  "pk_liver_fr": "Après prise orale pure chez l’humain (4, 10 et 20 mg/kg ; Everaert 2019), la L-ansérine est absorbée intacte via le transporteur intestinal PEPT1, avec une Cmax plasmatique dose-dépendante de 0,54, 1,10 et 3,12 µM (urinaire : 0,09 à 0,72 mg/mg créatinine). Toutefois, 75 à 77 % de la variabilité inter-individuelle plasmatique s’explique par l’activité (R²=0,75) et la concentration (R²=0,77) de la carnosinase sérique CN1. In vitro dans le plasma humain (de Jager 2023), sa demi-vie est de 2,14 ± 0,58 min — à peine ~1,8× plus longue que la carnosine (1,20 ± 0,36 min), loin de la balénine (34,9 ± 14,6 min). Elle est hydrolysée en β-alanine et 3-méthylhistidine sans métabolisme hépatique CYP majeur ni signal LiverTox ; l’ALAT a légèrement monté à 30 mg/kg post-effort (AST stable).",
  "pk_liver_en": "After oral dosing in humans (4, 10, 20 mg/kg; Everaert 2019), pure L-anserine is absorbed intact via intestinal PEPT1, achieving dose-dependent plasma Cmax of 0.54, 1.10, and 3.12 µM (urinary Cmax: 0.09–0.72 mg/mg creatinine). However, 75–77% of inter-individual plasma variance is explained by serum carnosinase-1 (CN1) activity (R²=0.75) and content (R²=0.77). In vitro human plasma half-life (de Jager 2023) is only 2.14 ± 0.58 min—roughly 1.8× longer than carnosine (1.20 ± 0.36 min) and far shorter than balenine (34.9 ± 14.6 min). Hydrolysis yields β-alanine and 3-methylhistidine without major CYP hepatic metabolism or LiverTox signal; transient mild ALT rise occurred at 30 mg/kg post-exercise (AST unchanged).",
  "pmids": [
    "33806459",
    "33472172",
    "31319510",
    "29896423",
    "26682691",
    "32325914",
    "30302566",
    "37081019"
  ],
  "refs": [
    {
      "label": "Caruso et al. 2021 — Carnosine/Anserine Cognition Meta-Analysis (Biomedicines)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33806459/"
    },
    {
      "label": "Masuoka et al. 2021 — Pure Anserine 500 mg/d MCI RCT (Aging)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33472172/"
    },
    {
      "label": "Masuoka et al. 2019 — Anserine/Carnosine MCI APOE4 RCT (Nutrients)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31319510/"
    },
    {
      "label": "Everaert et al. 2019 — Oral Anserine Human PK & CN1 (Amino Acids)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30302566/"
    },
    {
      "label": "de Jager et al. 2023 — Human Plasma Half-Life vs Carnosine/Balenine (Sci Rep)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37081019/"
    },
    {
      "label": "NIDDK LiverTox Database (NBK547852) — No Anserine Record",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```