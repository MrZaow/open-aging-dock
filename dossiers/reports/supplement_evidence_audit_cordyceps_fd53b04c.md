<!-- task_key=supplement_evidence_audit:cordyceps | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Cordyceps — OTC Evidence & Safety Audit

**Verdict: `TIER_3` (tier 3 — Preliminary/Pilot Human Evidence)**  
**Category:** `muscle` (aerobic endurance, ventilatory threshold, fatigue)

## 1. Taxonomy & Bioactives
Commercial "Cordyceps" covers three distinct fungi, confounding cross-study comparisons:
- ***Ophiocordyceps sinensis*** (formerly *C. sinensis*): rare wild Tibetan caterpillar fungus; expensive and prone to arsenic accumulation.
- ***Samsoniella hepiali* (Cs-4)**: fermented mycelium sold commercially as "Cordyceps Cs-4."
- ***Cordyceps militaris***: cultivated species richer in **cordycepin (3'-deoxyadenosine)**, alongside polysaccharides (beta-glucans), adenosine, and cordycepic acid (D-mannitol).

## 2. Human Clinical Evidence vs. Preclinical Hype
In vitro and rodent studies suggest antioxidant, mitochondrial, neuroprotective, and immunomodulatory pathways, yet human evidence remains limited and mixed:
- **Older adults (pilot RCT):** Chen et al. 2010 (PMID 20804368; n=20, 50–75 yrs, Cs-4 1 g/day, 12 wks) raised metabolic threshold (+10.5%, p<0.02) and ventilatory threshold (+8.5%), with **no VO₂max change**.
- **Trained cyclists (null RCTs):** Parcell et al. 2004 (PMID 15118196; n=22, CordyMax Cs-4 3 g/day, 5 wks) showed **no effect** on VO₂peak, VT, or time trial (62.1 vs. 61.4 min). Combination trials with *Rhodiola* (PMID 15076794, n=17; PMID 15903375, n=8) were also null.
- **Acute *C. militaris* crossover RCT (2026):** In 12 young men (PMID 42455764; 1 g extract 30 min pre-exercise), post-exercise Stroop reaction time improved (963.92 vs. 1034.33 ms, p=0.042, d=0.88) and resting VO₂ rose (0.37 vs. 0.24 L/min, p=0.022), with **no peak VO₂ effect** (p=0.490) or Condition×Time interaction (p=0.337).
- **Multi-ingredient blend caveat:** Hirsch et al. 2017 (PMID 27408987; n=28, 4 g/day blend with *C. militaris*; n=10 at 3 wks) noted +4.8 mL/kg/min VO₂max at 3 wks (p=0.042), confounded by multi-ingredient design and small subgroup.
- **Meta-analysis & 2026 reviews:** A 2025 *Front Nutr* meta-analysis (PMID 41280379; 14 RCTs, n=528; 8 pooled, n=288) reported borderline *C. sinensis* gains in endurance (p=0.05), VT (p=0.03), and VO₂peak (p=0.04). A 2026 *Nutrients* review of *C. militaris* (PMID 41829950; 5 studies, n=321) judged findings inconsistent (unstandardized extracts, small samples, lack of registration). A 2026 *Int J Mol Sci* review of *O. sinensis* (PMID 43176365) concluded clinical efficacy is unconfirmed, and a 2026 MetS review (PMID 43030273) found no benefit in the sole diagnosed MetS RCT (n=84).
- **CKD (adjuvant):** Cochrane 2014 (PMID 25519252; 22 trials, n=1,746) found lower serum creatinine (MD −60.76 µmol/L), higher creatinine clearance (+9.22 mL/min), and lower 24h proteinuria (−0.15 g/24h), **but rated certainty low** (4 high bias, 18 unclear).

## 3. Oral Bioavailability & First-Pass Metabolism
Unlike polyphenols governed by glucuronidation/sulfation, **cordycepin (3'-deoxyadenosine)** undergoes rapid presystemic **deamination by adenosine deaminase (ADA)** in gut, blood, and liver into **3'-deoxyinosine**. In rats (Lee et al. 2019, PMID 31673018), **intact cordycepin was not absorbed orally**; 3'-deoxyinosine entered circulation and may undergo partial intracellular salvage to cordycepin 5'-triphosphate. Quantitative human PK for cordycepin and polysaccharides remains lacking.

## 4. Safety, Regulation, Adulteration & Interactions
- **Upper Limits (EFSA / NIH ODS):** None established.
- **EU Novel Food Status:** *Samsoniella hepiali* (Cs-4) and wild *O. sinensis* are **not novel** for EU food supplements (pre-1997 history). ***Cordyceps militaris*** (fruiting body and mycelium) remains an **unauthorized Novel Food** under Regulation (EU) 2015/2283.
- **LiverTox (NBK615916):** **Likelihood score E** — unlikely cause of clinically apparent acute liver injury; trials (0.5–4 g/day) report no aminotransferase elevations and only mild GI/skin effects.
- **Heavy Metals:** Wild *O. sinensis* accumulates arsenic (PMID 33680057: 5.77–13.20 µg/g total As, mean 8.85 ± 2.5 µg/g; PMID 31866869 notes potential conversion to inorganic As). Contaminated powder caused severe lead poisoning up to 20,000 ppm Pb (blood Pb 130 and 46 µg/dL; Wu 1996, PMID 8854946).
- **Drug Interactions (MSKCC):** Caution with anticoagulants/antiplatelets (bleeding risk), antidiabetics/insulin (hypoglycemia), autoimmune disorders, immunosuppression, surgery, and active oncology therapy.

## 5. Verdict Rationale
Strong LiverTox E tolerability and preliminary threshold/CKD signals are outweighed by small, unstandardized, conflicting trials, null results in trained cyclists and metabolic syndrome, rapid ADA-mediated cordycepin degradation, and heavy-metal/EU Novel Food issues — warranting **`TIER_3`**.

```json
{
  "id": "cordyceps",
  "tier": 3,
  "category": "muscle",
  "name_fr": "Cordyceps",
  "name_en": "Cordyceps",
  "subtitle_fr": "Champignon adaptogène (Cs-4 / O. sinensis / C. militaris) : signaux préliminaires sur l'endurance et le rein, preuves cliniques limitées",
  "subtitle_en": "Adaptogenic fungus (Cs-4 / O. sinensis / C. militaris): preliminary endurance and renal signals, limited clinical evidence",
  "verdict_fr": "Tier 3 — Preuves cliniques préliminaires et hétérogènes. Chez les adultes de 50 à 75 ans, un petit essai (Cs-4, n=20) suggère un gain des seuils métabolique (+10,5 %) et ventilatoire (+8,5 %) sans hausse du VO2max, et une méta-analyse de 2025 évoque des effets modestes sur l'endurance (p=0,03–0,05). Toutefois, les essais chez des cyclistes entraînés sont négatifs, les résultats sur le syndrome métabolique sont nuls, et la revue Cochrane sur la maladie rénale chronique juge les preuves de faible qualité. La dégradation orale rapide de la cordycépine par l'adénosine désaminase (ADA) limite la transposition des données précliniques.",
  "verdict_en": "Tier 3 — Preliminary and heterogeneous human evidence. In older adults (50–75 yrs), a small pilot (Cs-4, n=20) reported improved metabolic (+10.5%) and ventilatory (+8.5%) thresholds with no VO2max change, and a 2025 meta-analysis noted modest pooled endurance signals (p=0.03–0.05). However, trials in trained cyclists are null, metabolic syndrome data show no benefit, and the Cochrane CKD review rates certainty as low. Rapid oral deamination of cordycepin by adenosine deaminase (ADA) further limits translation of preclinical claims.",
  "profile_fr": "Le terme « Cordyceps » regroupe des espèces distinctes : Ophiocordyceps sinensis (sauvage, très rare et cher), son mycélium fermenté commercial Cs-4 (taxonomie actuelle : Samsoniella hepiali), et Cordyceps militaris (plus riche en cordycépine). Ces champignons contiennent des polysaccharides (bêta-glucanes), de l'adénosine, de l'acide cordycépique (D-mannitol) et, surtout chez C. militaris, de la cordycépine (3'-désoxyadénosine). Les études précliniques décrivent des effets antioxydants, mitochondriaux et immunomodulateurs, mais l'absence fréquente de standardisation chimique entre espèces rend les extrapolations cliniques hasardeuses.",
  "profile_en": "Commercial 'Cordyceps' spans distinct species: wild Ophiocordyceps sinensis (scarce and costly), fermented Cs-4 mycelium (classified as Samsoniella hepiali), and Cordyceps militaris (richer in cordycepin). Key constituents include polysaccharides (beta-glucans), adenosine, cordycepic acid (D-mannitol), and cordycepin (3'-deoxyadenosine, mainly in C. militaris). Preclinical studies report antioxidant, mitochondrial, and immunomodulatory activity, yet poor chemical standardization across species and substrates makes extrapolation to human OTC supplements unreliable.",
  "dose_form_fr": "Les essais cliniques utilisent généralement 1 à 4 g/j d'extrait ou de mycélium (ex. Cs-4 à 1 g/j pendant 12 semaines ou 3 g/j pendant 5 semaines ; gamme LiverTox courante : 0,5 à 4 g/j). Privilégier un mycélium fermenté Cs-4 (Samsoniella hepiali) standardisé et testé par un laboratoire indépendant pour les métaux lourds (plomb, arsenic) et les marqueurs actifs. Attention au statut réglementaire européen : dans l'UE, Samsoniella hepiali et O. sinensis sauvage sont « non novel » en compléments alimentaires, alors que Cordyceps militaris (fructification et mycélium) reste un Novel Food non autorisé.",
  "dose_form_en": "Clinical trials typically use 1–4 g/day of mycelium or extract (e.g., Cs-4 at 1 g/day for 12 weeks or 3 g/day for 5 weeks; typical LiverTox range: 0.5–4 g/day). Favor fermented Cs-4 (Samsoniella hepiali) products with third-party heavy-metal testing (lead, arsenic) and defined marker assays rather than unverified wild powders. EU regulatory distinction matters: Samsoniella hepiali and wild O. sinensis are classified as not novel for EU food supplements, whereas Cordyceps militaris (fruiting body and mycelium) remains an unauthorized Novel Food under Regulation (EU) 2015/2283.",
  "safety_fr": "Aucune limite supérieure officielle (UL) n'est fixée par l'EFSA ni par les NIH ODS. Selon LiverTox (NBK615916), le Cordyceps est classé en score E (cause improbable d'atteinte hépatique aiguë cliniquement apparente ; aucune élévation des transaminases dans les essais), avec des effets indésirables rares et bénins (gêne abdominale, diarrhée, nausées, bouche sèche, éruption). Risques majeurs liés à la qualité : accumulation naturelle d'arsenic dans O. sinensis sauvage et cas rapportés de saturnisme sévère (poudre contaminée jusqu'à 20 000 ppm de plomb). Prudence (MSKCC) en cas d'anticoagulants/antiplaquettaires, d'antidiabétiques, de maladies auto-immunes, de chirurgie ou de traitement oncologique.",
  "safety_en": "No official upper intake level (UL) exists from EFSA or NIH ODS. NIH LiverTox (NBK615916) assigns likelihood score E (unlikely cause of clinically apparent acute liver injury; no serum aminotransferase elevations in clinical trials). Adverse effects are generally mild (GI upset, diarrhea, nausea, dry mouth, rash). Major safety hazards are quality-related: wild O. sinensis accumulates arsenic, and contaminated powder caused severe lead poisoning (up to 20,000 ppm Pb; blood Pb 130 and 46 µg/dL). MSKCC flags potential interactions with anticoagulants/antiplatelets, antidiabetics, autoimmune conditions, surgery, and oncology therapies.",
  "human_evidence_fr": "Preuves humaines limitées et discordantes. Chez 20 seniors sains (50–75 ans), Cs-4 (1 g/j, 12 sem.) a élevé les seuils métabolique (+10,5 %, p<0,02) et ventilatoire (+8,5 %) sans changer le VO2max (PMID 20804368). À l'inverse, chez 22 cyclistes entraînés, Cs-4 (3 g/j, 5 sem.) n'a amélioré ni le VO2pic ni le contre-la-montre (PMID 15118196). Un essai croisé aigu de C. militaris (1 g, n=12) a réduit le temps de réaction post-effort (p=0,042) sans modifier le VO2pic (PMID 42455764). Une méta-analyse 2025 (14 ECR, n=528) suggère un effet global sur l'endurance (p=0,03–0,05), tandis qu'une revue 2026 sur C. militaris (n=321) juge les résultats inconsistants. En néphrologie, la revue Cochrane 2014 (22 essais, n=1 746) relève une baisse de la créatinine mais un niveau de preuve faible.",
  "human_evidence_en": "Human evidence is small and conflicting. In 20 healthy older adults (50–75 yrs), Cs-4 (1 g/day, 12 wks) raised metabolic (+10.5%, p<0.02) and ventilatory (+8.5%) thresholds without changing VO2max (PMID 20804368). Conversely, in 22 trained cyclists, Cs-4 (3 g/day, 5 wks) showed no benefit on VO2peak, VT, or time trial (PMID 15118196). An acute C. militaris crossover trial (1 g, n=12) improved post-exercise Stroop reaction time (p=0.042) without altering peak VO2 (PMID 42455764). A 2025 meta-analysis (14 RCTs, n=528) found borderline endurance gains (p=0.03–0.05), but a 2026 C. militaris review (n=321) found inconsistent results. In CKD, Cochrane 2014 (22 trials, n=1,746) noted lower creatinine but low-quality evidence (high/unclear bias).",
  "pk_liver_fr": "La pharmacocinétique orale humaine reste peu caractérisée. Le principal frein concerne la cordycépine (3'-désoxyadénosine) : analogue de l'adénosine, elle subit une désamination présystémique rapide par l'adénosine désaminase (ADA) intestinale, sanguine et hépatique en 3'-désoxyinosine, distincte de la glucuronoconjugaison/sulfatation classique des polyphénols. Chez le rat (PMID 31673018), aucune cordycépine intacte n'atteint la circulation après prise orale ; la 3'-désoxyinosine absorbée pourrait être partiellement recyclée en nucléotides actifs via une voie de sauvetage cellulaire. Les fractions polysaccharidiques sont faiblement absorbées intactes. Score LiverTox E ; quelques cas isolés de toxicité hépatique sont liés à des mélanges pluri-ingrédients sans causalité établie.",
  "pk_liver_en": "Human oral pharmacokinetics remain poorly characterized. The main barrier affects cordycepin (3'-deoxyadenosine): unlike polyphenols driven by phase II glucuronidation/sulfation, this adenosine analogue undergoes rapid presystemic deamination by intestinal, blood, and hepatic adenosine deaminase (ADA) into 3'-deoxyinosine. In rats (PMID 31673018), intact cordycepin was not absorbed orally; absorbed 3'-deoxyinosine may undergo partial intracellular salvage back to active nucleotides, though human confirmation is lacking. High-molecular-weight polysaccharides show minimal direct absorption. LiverTox score is E; rare isolated hepatic reports involve multi-ingredient products without proven causality.",
  "pmids": [
    "25519252",
    "41280379",
    "41829950",
    "20804368",
    "15118196",
    "42455764",
    "31673018",
    "8854946"
  ],
  "refs": [
    {
      "label": "Cochrane 2014 — Cordyceps sinensis in CKD (PMID 25519252)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25519252/"
    },
    {
      "label": "Meta-analysis 2025 — Fungal supplements & endurance (PMID 41280379)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41280379/"
    },
    {
      "label": "Chen et al. 2010 — Cs-4 in older adults RCT (PMID 20804368)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20804368/"
    },
    {
      "label": "Lee et al. 2019 — Cordycepin oral PK & ADA (PMID 31673018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31673018/"
    },
    {
      "label": "NIH LiverTox — Cordyceps (NBK615916)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK615916/"
    },
    {
      "label": "MSKCC About Herbs — Cordyceps",
      "url": "https://www.mskcc.org/cancer-care/integrative-medicine/herbs/cordyceps"
    }
  ]
}
```