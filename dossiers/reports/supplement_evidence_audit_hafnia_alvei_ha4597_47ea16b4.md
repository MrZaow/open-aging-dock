<!-- task_key=supplement_evidence_audit:hafnia_alvei_ha4597 | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Evidence Audit — *Hafnia alvei* HA4597

**Verdict:** `TIER_3` (Preliminary Human Evidence — Cardiometabolic / Weight Management)
**Candidate ID:** `hafnia_alvei_ha4597` | **Category:** `cardio`

## 1. Executive Synthesis
*Hafnia alvei* HA4597 is a food-grade, Gram-negative commensal bacterium isolated from raw-milk cheese and marketed in Europe (EnteroSatys®, Satylia®) as a precision probiotic for appetite and weight management. Its mechanism is plausible: the strain produces **ClpB**, a conformational mimetic of **α-MSH** engaging melanocortin (**MC4R**) satiety signaling along the gut-brain axis (PMID 31911661, 42589617).

Human evidence remains **preliminary (`TIER_3`)**: only **one** manufacturer-sponsored 12-week RCT has published results (PMID 34205871), with **zero** independent replications, meta-analyses, or human aging, lifespan, frailty, or cognition trials.

## 2. Human Clinical Evidence
- **Pivotal RCT — Déchelotte et al., *Nutrients* 2021 (PMID 34205871; NCT03657186):** Multicenter, double-blind, placebo-controlled trial (*n* = 236 overweight adults, BMI 25–29.9 kg/m², 18–65 y, −20% hypocaloric diet, 12 weeks). Intervention: 2 capsules/day of ProbioSatys™ (**100 billion total bacteria/day**; no zinc/chromium reported in PMC8227740).
  - *Primary endpoint (ITT):* ≥3% weight loss in **54.9% vs 41.4%** (+33% relative, **p = 0.048**).
  - *Secondary endpoints:* Higher fullness (**p = 0.009**), greater hip circumference loss (**p < 0.001**), and lower fasting glycemia at 12 weeks (**p < 0.05**). Global benefit rated "good/very good" by 67.9% vs 53.1% of subjects (p = 0.019) and 64.2% vs 51.3% of investigators (p = 0.035).
  - *Limitations & COI:* Borderline *p*-value (0.048), 12-week duration, raw data confidential, no fecal sequencing or ClpB/satiety-hormone assays, and **major TargEDys SA COI** (founders, shareholders, employees, and patent inventors co-authored).
- **Post-Bariatric Protocol — Ismael et al., *Trials* 2023 (PMID 37248499; NCT05170867):** Triple-blinded RCT post Roux-en-Y gastric bypass (*n* = 49, Lisbon). Two capsules/day for 90 days provide **5 × 10⁷ live CFU** HA4597 **+ 5 mg zinc + 20 µg chromium**, 12-month follow-up (excess weight loss, HbA1c). ClinicalTrials.gov records completion on **2025-05-31** (updated 2026-05-08), but **no results are posted or published**. Added zinc/chromium confounds attribution to HA4597 alone.
- **Meta-analyses / Aging Trials:** None identified on PubMed.

## 3. Mechanism, Oral Bioavailability & First-Pass PK
- **Preclinical data:** In *ob/ob* and HFD-fed mice, HA4597 lowered food intake, fat mass, glycemia, total cholesterol, and ALT (PMID 31911661, 31878078). Enterobacterial *clpB* richness is lower in obese vs non-obese humans (MetaHIT, *n* = 569, p < 0.0001; PMID 31911661). A 2026 mouse study confirmed MC4R involvement via in vitro β-arrestin recruitment (PMID 42589617).
- **PK & first-pass metabolism:** Delivered in **gastro-resistant capsules** to survive gastric acid and act **luminally** in the lower gut (colonic microvilli localization and higher intestinal alkaline phosphatase after 16 days in mice; PMID 42795310). As a non-systemic live bacterium, HA4597 undergoes **no classical oral absorption or hepatic CYP450 first-pass metabolism**. Human PK data on fecal persistence, systemic ClpB entry, and anti-ClpB/α-MSH antibodies are absent.

## 4. EFSA/UL, LiverTox, Safety & Interactions
- **EFSA / ULs:** *Hafnia alvei* is **not** on EFSA's QPS list. No UL exists for probiotics or trivalent chromium (EFSA). Commercial products often add **5 mg zinc** (EFSA adult total UL: **25 mg/day**) and **20 µg chromium** for authorized EU nutrient claims.
- **LiverTox & tolerability:** **No LiverTox entry** (NBK547852) and no hepatotoxicity signal. ALT, AST, GGT, AP, and bilirubin were monitored over 12 weeks in PMID 34205871 with good tolerance and **0 serious AEs** (33 mild AEs: 22 HA vs 11 placebo; *p* = 0.312). Mouse ALT decreased (PMID 31878078).
- **Opportunistic caveat:** Wild-type *H. alvei* (non-HA4597) rarely causes AmpC-expressing prosthetic joint infection (PMID 43190062) or sepsis/HLH in cirrhosis/XIAP deficiency (PMID 43254720). Avoid in severely immunocompromised, critically ill, or central-line patients.
- **Interactions:** No CYP450 interactions known. Broad-spectrum antibiotics reduce viability. Co-formulated zinc/chromium require spacing from tetracyclines, fluoroquinolones, and levothyroxine, and glycemic monitoring with antidiabetics.

## 5. Upgrade Criteria
Independent, non-manufacturer RCTs (≥6–12 months) testing pure HA4597 — reporting absolute weight loss (kg), body composition, HbA1c, and microbiome/ClpB PK — plus published NCT05170867 results are needed before reconsidering `TIER_2`.

```json
{
  "id": "hafnia_alvei_ha4597",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Hafnia alvei HA4597",
  "name_en": "Hafnia alvei HA4597",
  "subtitle_fr": "Probiotique de précision (mimétique α-MSH via ClpB) — 1 seul ECR sponsorisé de 12 semaines, sans réplication ni preuve longévité",
  "subtitle_en": "Precision probiotic (ClpB α-MSH mimetic) — single industry-funded 12-week RCT, no independent replication or longevity data",
  "verdict_fr": "Niveau 3 — Preuve humaine préliminaire. Une seule étude randomisée contrôlée publiée (PMID 34205871, n = 236 adultes en surpoids, 12 semaines, régime −20 %) rapporte davantage de répondeurs ≥3 % de perte de poids (54,9 % vs 41,4 %, p = 0,048), plus de satiété et une glycémie à jeun abaissée. Cependant, l'essai est financé et co-signé par le fabricant (TargEDys), sans réplication indépendante, sans méta-analyse et sans données de longévité ou de vieillissement. L'essai post-chirurgie bariatrique (NCT05170867, n = 49, terminé en mai 2025) n'a toujours aucun résultat publié.",
  "verdict_en": "Tier 3 — Preliminary human evidence. A single published RCT (PMID 34205871, n = 236 overweight adults, 12 weeks, −20 % calorie deficit) found more participants achieving ≥3 % weight loss (54.9 % vs 41.4 %, p = 0.048), higher fullness, and lower fasting glycemia. However, the trial is funded and co-authored by the manufacturer (TargEDys), with no independent replication, no meta-analysis, and no aging or longevity endpoints. A completed post-bariatric RCT (NCT05170867, n = 49, completed May 2025) still has no published results.",
  "profile_fr": "Souche bactérienne commensale à Gram négatif (famille des Enterobacteriaceae / Hafniaceae) isolée de fromage au lait cru, commercialisée en Europe sous les noms EnteroSatys® ou Satylia®. Elle produit la protéine chaperonne ClpB, mimétique conformationnel de l'hormone anorexigène α-MSH activant la signalisation mélanocortine (MC4R) le long de l'axe intestin-cerveau (PMID 31911661, 42589617). Chez la souris obèse, elle réduit l'appétit, la masse grasse, la glycémie et l'ALT (PMID 31878078) et stimule la phosphatase alcaline intestinale (PMID 42795310). L'abondance du gène bactérien clpB est plus faible chez l'humain obèse.",
  "profile_en": "Gram-negative commensal bacterium (Enterobacteriaceae / Hafniaceae) isolated from raw-milk cheese and marketed in Europe as EnteroSatys® or Satylia®. It synthesizes the chaperone protein ClpB, a conformational mimetic of the anorexigenic hormone α-MSH that engages melanocortin (MC4R) satiety signaling along the gut-brain axis (PMID 31911661, 42589617). In obese mouse models it reduces food intake, fat mass, glycemia, and ALT (PMID 31878078) and raises intestinal alkaline phosphatase activity (PMID 42795310). Enterobacterial clpB gene richness is reduced in human obesity.",
  "dose_form_fr": "Gélules gastro-résistantes : 2 gélules/jour (au petit-déjeuner et au déjeuner, ~5 min après le début du repas). Dans l'ECR pivot (NCT03657186, PMID 34205871), ProbioSatys™ apportait 100 milliards de bactéries totales/jour (sans mention de zinc/chrome). Les formules commerciales et l'essai bariatrique (NCT05170867, PMID 37248499) associent 5 × 10⁷ UFC viables/jour à 5 mg de zinc (bisglycinate) et 20 µg de chrome (picolinate), deux micronutriments permettant les allégations européennes métaboliques/glycémiques. Durée étudiée : 90 jours (12 semaines). Aucune dose maximale tolérable (UL) n'est fixée pour les probiotiques ni pour le chrome trivalent ; l'UL EFSA totale pour le zinc adulte est de 25 mg/jour.",
  "dose_form_en": "Gastro-resistant capsules: 2 capsules/day (at breakfast and lunch, ~5 min into each meal). In the pivotal RCT (NCT03657186, PMID 34205871), ProbioSatys™ delivered 100 billion total bacterial cells/day (no zinc/chromium listed). Commercial European formulas and the bariatric trial (NCT05170867, PMID 37248499) combine 5 × 10⁷ live CFU/day with 5 mg zinc (bisglycinate) and 20 µg chromium (picolinate), which support authorized EU macronutrient and blood-glucose claims. Studied duration: 90 days (12 weeks). No tolerable upper intake level (UL) exists for probiotics or trivalent chromium; EFSA's adult total zinc UL is 25 mg/day.",
  "safety_fr": "Bonne tolérance clinique et biologique sur 12 semaines (PMID 34205871) : aucun événement indésirable grave (EIG) ; 33 EI légers (22 HA vs 11 placebo ; p = 0,312 global), bilan hépatique et rénal rassurant. Aucune entrée LiverTox (NBK547852) ni signal d'hépatotoxicité. Non inscrite sur la liste QPS de l'EFSA. Prudence clinique : l'espèce Hafnia alvei sauvage (hors HA4597) est un pathogène opportuniste rare (bactériémie, infection prothétique PMID 43190062, sepsis/HLH sur terrain XIAP/cirrhose PMID 43254720) — à éviter chez les patients immunodéprimés, en soins critiques ou porteurs de cathéter central. Interactions : antibiotiques à large spectre (inactivation de la souche), et si zinc/chrome associés, espacer des tétracyclines/fluoroquinolones/lévothyroxine et surveiller la glycémie sous antidiabétiques.",
  "safety_en": "Good 12-week clinical and lab tolerability (PMID 34205871): zero serious adverse events; 33 mild AEs (22 HA vs 11 placebo; overall p = 0.312) with reassuring hepatic and renal panels. No LiverTox monograph (NBK547852) and no hepatotoxicity signal. Not on EFSA's QPS list. Clinical caution: wild-type Hafnia alvei species (not HA4597) can rarely cause opportunistic infections (prosthetic joint infection PMID 43190062, fulminant sepsis/HLH in cirrhosis/XIAP deficiency PMID 43254720), so avoid in severely immunocompromised, critically ill, or central-line patients. Interactions: broad-spectrum antibiotics reduce viability; formulations containing zinc/chromium require spacing from tetracyclines, fluoroquinolones, and levothyroxine, and glucose monitoring with antidiabetic drugs.",
  "human_evidence_fr": "Un seul ECR humain publié (PMID 34205871, NCT03657186) : étude multicentrique double aveugle (n = 236, IMC 25–29,9 kg/m², 12 semaines, régime −20 %). Critère principal (ITT) : 54,9 % vs 41,4 % atteignent ≥3 % de perte de poids (+33 % en relatif, p = 0,048). Secondaires : satiété améliorée (p = 0,009), réduction du tour de hanches (p < 0,001) et glycémie à jeun inférieure à 12 semaines (p < 0,05). Limites majeures : résultat principal limite (p = 0,048), financement/conflits d'intérêts TargEDys, pas de données brutes publiques, pas de séquençage du microbiote ni dosage de ClpB/hormones de satiété. Second ECR (bariatrique, NCT05170867, n = 49, protocole PMID 37248499) : terminé en mai 2025 mais sans résultats publiés. Aucune méta-analyse ni donnée vieillissement.",
  "human_evidence_en": "Only one published human RCT (PMID 34205871, NCT03657186): multicenter double-blind trial (n = 236, BMI 25–29.9 kg/m², 12 weeks, −20 % hypocaloric diet). Primary endpoint (ITT): 54.9 % vs 41.4 % achieved ≥3 % weight loss (+33 % relative, p = 0.048). Secondaries: greater fullness (p = 0.009), hip circumference loss (p < 0.001), and lower fasting glycemia at 12 weeks (p < 0.05). Major limitations: borderline primary p-value (0.048), TargEDys funding and author equity/patent COIs, no publicly available raw data, and no fecal microbiota or ClpB/satiety hormone readouts. A second RCT (post-bariatric NCT05170867, n = 49, protocol PMID 37248499) completed May 2025 with no published results. Zero meta-analyses or aging trials.",
  "pk_liver_fr": "Action luminale non systémique : bactérie orale encapsulée en gélules gastro-résistantes pour survivre à l'acidité gastrique et atteindre l'intestin distal. Elle ne subit pas d'absorption orale classique ni d'effet de premier passage hépatique via les cytochromes P450 (faible risque d'interaction pharmacocinétique CYP). Chez la souris, des bactéries vivantes sont observées au contact des microvillosités coliques après 16 jours (PMID 42795310). Aucune donnée pharmacocinétique humaine publiée sur la persistance fécale de HA4597, le passage systémique de ClpB ou l'induction d'anticorps anti-ClpB/α-MSH. Profil hépatique : pas d'élévation des transaminases (ALT, AST, GGT, PAL, bilirubine surveillées sur 12 semaines dans PMID 34205871) et baisse de l'ALT chez la souris obèse (PMID 31878078).",
  "pk_liver_en": "Non-systemic luminal action: orally delivered in gastro-resistant capsules to survive gastric acid and reach the lower gut. It does not undergo classical systemic absorption or hepatic first-pass CYP450 metabolism, implying low CYP-mediated drug interaction risk. In mice, live bacteria appear along colonic microvilli after 16 days (PMID 42795310). No human PK data exist on HA4597 fecal colonization persistence, systemic ClpB absorption, or anti-ClpB/α-MSH antibody responses. Hepatic profile: ALT, AST, GGT, alkaline phosphatase, and bilirubin were monitored over 12 weeks with good tolerance (PMID 34205871), and ALT declined in obese mice (PMID 31878078). Not listed in LiverTox.",
  "pmids": [
    "34205871",
    "37248499",
    "31911661",
    "31878078",
    "42589617",
    "42795310",
    "43190062",
    "43254720"
  ],
  "refs": [
    {
      "label": "PubMed 34205871 — Déchelotte et al., Nutrients (2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34205871/"
    },
    {
      "label": "PubMed 37248499 — Ismael et al., Trials Protocol (2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37248499/"
    },
    {
      "label": "ClinicalTrials.gov NCT03657186 (ProbioSatys)",
      "url": "https://clinicaltrials.gov/study/NCT03657186"
    },
    {
      "label": "ClinicalTrials.gov NCT05170867 (Bariatric Surgery)",
      "url": "https://clinicaltrials.gov/study/NCT05170867"
    },
    {
      "label": "PubMed 31911661 — Legrand et al., Int J Obes (2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31911661/"
    },
    {
      "label": "PubMed 42589617 — Zolotarev et al., Int J Mol Sci (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42589617/"
    }
  ]
}
```