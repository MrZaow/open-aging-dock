<!-- task_key=supplement_evidence_audit:ginger_acmella_lecithin_formulation | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Ginger-Acmella Lecithin Formulation (`TIER_3`)

### 1. Identity & Pre-Fetch Audit
This formulation corresponds primarily to **Mitidol®** (Indena SpA): food-grade sunflower lecithin with standardized *Zingiber officinale* CO2 extract (9.6–11.8%; 2.4–3.9% total gingerols/shogaols) and *Acmella oleracea* extract (1.9–2.4%; 0.30–0.60% spilanthol), typically dosed at **350 mg twice daily** (700 mg/day). Automated pre-fetched PubMed hits matched unrelated lecithin/liposome papers (e.g., semen cryopreservation, ocular liposomes) and were excluded; all PMIDs below were retrieved and verified live via NCBI PubMed `esummary.fcgi`/`efetch.fcgi`.

### 2. Direct Human Clinical Evidence (Insufficient)
No placebo-controlled RCT or meta-analysis exists for the combined formulation:
- **Rondanelli et al., 2020 (*J Pain Res*, 13:761–770; PMID 32368129)**: Unblinded single-arm pre-post pilot (n=50, moderate knee OA, mean age 62.46±8.45 y, 2 tablets/day, 4 wk). Within-group changes favored time on WOMAC (β=−3.27, p<0.0001), Lysholm (β=1.06, p=0.0003), VAS left/right knee (β=−0.08/−0.07, p<0.0001), CRP (β=−0.13, p=0.006), and ESR (β=−3.09, p=0.004), with no reported side effects. Without a placebo arm, expectancy bias and regression to the mean cannot be ruled out.
- **Poli et al., 2022 (*Evid Based Complement Alternat Med*, 2022:7099161; PMID 35733629)**: Open-label single-arm pilot (n=48, chronic pain on medical cannabis, 90 d) testing a multi-ingredient stack (Mitidol + CoQ10 phytosome + vitamins B1/B6/B12). Disclosed COI: three authors (AR, GP, MM) are Indena SpA employees; two are Farmad Lab employees. Reported relief (~70%) and reduced THC/CBD doses cannot be attributed to Ginger-Acmella alone.

### 3. Indirect Single-Ingredient Evidence
- **Ginger alone**: Meta-analysis of 5 placebo-controlled OA RCTs (n=593; Bartels et al., 2015, *Osteoarthritis Cartilage*, 23(1):13–21; PMID 25300574) showed modest pain reduction (SMD=−0.30, 95% CI −0.50 to −0.09, p=0.005, I²=27%) and disability reduction (SMD=−0.22, p=0.01), but higher AE withdrawals (RR=2.33, 95% CI 1.04–5.22, p=0.04). An umbrella review of 24 SRs (Crichton et al., 2022, *Am J Clin Nutr*, 115(6):1511–1527; PMID 35147170) rated OA analgesia as small effect / high GRADE (0.5–3 g/day up to 3 mo). Dose equivalence with 700 mg/day Mitidol (~17–27 mg/day gingerols/shogaols) is unverified.
- ***Acmella oleracea* alone**: No oral placebo-controlled human RCT for joint pain or aging endpoints was found.

### 4. Oral Bioavailability & First-Pass Metabolism
- **Gingerols/shogaols (Zick et al., 2008, *Cancer Epidemiol Biomarkers Prev*, 17(8):1930–1936; PMID 18708382)**: After 100 mg–2.0 g oral ginger (n=27), **no free 6-, 8-, 10-gingerol or 6-shogaol** were detectable in plasma; only Phase II glucuronides (plus 6-gingerol sulfate >1.0 g) appeared (tmax 66–75 min, t1/2 <2 h).
- **Spilanthol (Veryser et al., 2016, *BMC Complement Altern Med*, 16:177; PMID 27296455)**: High Caco-2 permeability, rat gut absorption (ke=0.6 h⁻¹), and mouse BBB influx (K1=796 μL/(g·min)); no human oral PK data.
- **Matrix gap**: Zero human crossover PK trials compare the lecithin matrix vs. plain extracts; potency claims rest solely on a rat pain model (Lobina et al., 2021, *Nat Prod Res*; PMID 31651194).

### 5. Safety, LiverTox, Regulatory & Interactions
- **Hepatotoxicity**: NCBI LiverTox (`NBK548767`) classifies pure ginger as **score E** (unlikely cause of DILI; no ALT/AST elevations across >100 trials). *Acmella oleracea* lacks a LiverTox record; a 60-day rat study (100 mg/kg/d, 97.7% spilanthol; Rodrigues et al., 2023; PMID 37159592) found no histological lesions but moderate AST/ALT elevations (p<0.05).
- **EFSA/NIH & EU Novel Food**: No formal EFSA/NIH UL exists. Lecithins (E 322) are authorized EU additives. Under Regulation (EU) 2015/2283, Commission Implementing Decisions terminated *Acmella oleracea* extract (`NF 2019/1369`, `C(2025) 7937`) and traditional food (`NF 2022/6271`, `C(2026) 7507`) filings without EU Union-list authorization.
- **Interactions**: Ginger platelet evidence is equivocal (Marx et al., 2015, *PLoS One*, 10(10):e0141119; PMID 26488162: 4 reduced, 4 no effect). Recommended-dose ginger did not alter warfarin PK/PD, INR AUC (ratio 1.01, 90% CI 0.93–1.15), or CYP2C9 in 12 healthy males (Jiang et al., 2005, *Br J Clin Pharmacol*, 59(4):425–432; PMID 15801937). Both botanicals inhibit CYP3A4/2C9/2C19/2D6/1A2 *in vitro*; clinical impact at Mitidol doses is untested.

### 6. Verdict
**`TIER_3`** (`tier: 3`, `inflammation`): preliminary open-label signals only, no placebo-controlled RCTs, sponsor-confounded co-interventions, no human formulation PK, no longevity outcomes, and unresolved EU Novel Food status for *Acmella oleracea*.

```json
{
  "id": "ginger_acmella_lecithin_formulation",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Formulation Gingembre-Acmella à la Lécithine",
  "name_en": "Ginger-Acmella Lecithin Formulation",
  "subtitle_fr": "Extraits standardisés de Zingiber officinale et Acmella oleracea sur matrice phospholipidique (Mitidol) — confort articulaire et inflammation",
  "subtitle_en": "Standardized Zingiber officinale and Acmella oleracea extracts in a food-grade lecithin matrix (Mitidol) for joint comfort and inflammation",
  "verdict_fr": "Niveau 3 — Preuves humaines préliminaires et insuffisantes : aucun essai contrôlé par placebo ni pharmacocinétique humaine comparative sur la formule combinée.",
  "verdict_en": "Tier 3 — Preliminary, insufficient human evidence: zero placebo-controlled RCTs and no comparative human PK trial exist for the combined formulation.",
  "profile_fr": "Complexe botanique commercialisé sous le nom Mitidol® (Indena SpA) associant des extraits lipophiles standardisés de gingembre (Zingiber officinale, extrait CO2 à 9,6–11,8 %, titré à 2,4–3,9 % de gingérols et shogaols totaux) et de brède mafane (Acmella oleracea, 1,9–2,4 %, titré à 0,30–0,60 % de spilanthol) dans de la lécithine de tournesol alimentaire. Cette matrice vise à améliorer la dispersion d'actifs lipophiles ciblant la douleur articulaire et l'inflammation (modulation COX-2/LOX et endocannabinoïde en préclinique). Aucune donnée humaine ne porte sur les marqueurs biologiques du vieillissement ou la longévité.",
  "profile_en": "Proprietary botanical formulation commercialized as Mitidol® (Indena SpA), combining standardized lipophilic extracts of ginger (Zingiber officinale, 9.6–11.8% CO2 extract, 2.4–3.9% total gingerols/shogaols) and toothache plant (Acmella oleracea, 1.9–2.4%, 0.30–0.60% spilanthol) in a food-grade sunflower lecithin matrix. The phospholipid carrier aims to aid dispersion and absorption of lipophilic actives targeting joint pain and inflammation (preclinical COX-2/LOX and endocannabinoid modulation). No human trials have assessed aging biomarkers, healthspan, or longevity.",
  "dose_form_fr": "Posologie fabricant (Indena) : 350 mg deux fois par jour (700 mg/j) en comprimés ou gélules formulés avec lécithine alimentaire (environ 17–27 mg/j de gingérols/shogaols totaux et 2,1–4,2 mg/j de spilanthol) ; l'étude pilote gonarthrose utilisait 2 comprimés/j pendant 4 semaines (PMID 32368129). Les revues sur le gingembre seul évaluent surtout 0,5 à 3 g/j (Crichton et al., 2022) : sans PK humaine comparative, aucune équivalence de dose entre la matrice lécithinée et les extraits classiques n'est établie.",
  "dose_form_en": "Manufacturer specification (Indena): 350 mg twice daily (700 mg/day) as lecithin-formulated tablets or capsules (~17–27 mg/day total gingerols/shogaols and 2.1–4.2 mg/day spilanthol); the knee OA pilot administered 2 tablets/day for 4 weeks (PMID 32368129). Ginger-only systematic reviews typically test 0.5–3 g/day (Crichton et al., 2022); without a comparative human PK trial, dose equivalence between the lecithin matrix and standard extracts remains unestablished.",
  "safety_fr": "Gingembre pur sans hépatotoxicité avérée (LiverTox NBK548767, score E : improbable cause de lésion hépatique). L'Acmella oleracea n'a pas de fiche LiverTox ; une étude rat 60 j (100 mg/kg/j, PMID 37159592) note une hausse modérée d'AST/ALT sans lésion histologique. Aucun événement grave dans les pilotes humains (n=48–50), insuffisants pour exclure des effets rares ; le gingembre seul double les arrêts pour intolérance (RR 2,33, Bartels 2015). Aucune limite UL EFSA/NIH. Dans l'UE, deux dossiers Novel Food Acmella oleracea (NF 2019/1369, NF 2022/6271) ont été clôturés sans autorisation sur la liste de l'Union. Prudence théorique : anticoagulants/antiagrégants et substrats CYP (inhibition in vitro).",
  "safety_en": "Pure ginger shows no verified hepatotoxicity (LiverTox NBK548767, score E: unlikely cause of clinically apparent liver injury). Acmella oleracea lacks a LiverTox entry; a 60-day rat study (100 mg/kg/day, PMID 37159592) showed moderate AST/ALT elevations without histological lesions. Human pilots (n=48–50) reported no serious AEs but cannot detect rare harm; oral ginger doubled AE dropouts vs. placebo (RR 2.33, Bartels 2015). No EFSA/NIH UL exists. Two EU Novel Food filings for Acmella oleracea (NF 2019/1369; NF 2022/6271) were terminated without Union-list authorization. Caution with anticoagulants/antiplatelets and CYP-substrate drugs (in vitro inhibition).",
  "human_evidence_fr": "Preuves directes très faibles : aucun RCT contre placebo ni méta-analyse sur l'association. Rondanelli et al. (2020, PMID 32368129) est un pilote mono-bras avant/après sans aveugle (n=50, gonarthrose modérée, 4 sem.) rapportant une baisse intra-groupe de WOMAC (β=−3,27, p<0,0001), VAS, CRP (β=−0,13, p=0,006) et ESR (β=−3,09, p=0,004), vulnérable à l'effet placebo. Poli et al. (2022, PMID 35733629, n=48, 90 j) est une étude ouverte combinant Mitidol, CoQ10 phytosome et vitamines B sous cannabis médical (COI déclaré : 3 auteurs employés d'Indena SpA). En indirect, le gingembre seul réduit modestement la douleur d'arthrose (Bartels 2015, n=593 : SMD −0,30 ; Crichton 2022 : effet faible, GRADE élevé).",
  "human_evidence_en": "Direct evidence is very weak: zero placebo-controlled RCTs or meta-analyses test the combination. Rondanelli et al. (2020, PMID 32368129) was an unblinded single-arm pre-post pilot (n=50, knee OA, 4 wk) showing within-group drops in WOMAC (β=−3.27, p<0.0001), VAS, CRP (β=−0.13, p=0.006), and ESR (β=−3.09, p=0.004)—vulnerable to placebo bias. Poli et al. (2022, PMID 35733629, n=48, 90 d) was an open-label study pairing Mitidol with CoQ10 phytosome and B vitamins in cannabis users (COI: 3 Indena SpA employees). Indirectly, ginger alone gives small-to-modest OA pain relief (Bartels 2015, n=593: SMD −0.30; Crichton 2022: small effect, GRADE high).",
  "pk_liver_fr": "Aucun essai PK croisé humain ne prouve que la lécithine augmente l'AUC/Cmax des gingérols, shogaols ou du spilanthol face aux extraits simples ; le seul comparatif publié est analgésique chez le rat (Lobina et al., 2021, PMID 31651194). Chez l'humain, les gingérols et le 6-shogaol subissent un fort premier passage intestinal/hépatique : après 100 mg–2 g de gingembre oral (Zick et al., 2008, n=27, PMID 18708382), aucune forme libre n'est détectée, seulement des glucuronides (et sulfate de 6-gingérol >1 g), Tmax 66–75 min, demi-vie <2 h. Le spilanthol traverse bien Caco-2, l'intestin du rat et la BHE de la souris (Veryser 2016, PMID 27296455), sans PK orale humaine. Foie : LiverTox E pour le gingembre ; suivi humain long terme absent pour l'Acmella.",
  "pk_liver_en": "No human crossover PK study proves lecithin boosts AUC/Cmax of gingerols, shogaols, or spilanthol over unformulated extracts; comparative potency rests solely on a rat pain model (Lobina et al., 2021, PMID 31651194). In humans, gingerols and 6-shogaol undergo extensive GI/hepatic first-pass metabolism: after 100 mg–2.0 g oral ginger (Zick et al., 2008, n=27, PMID 18708382), no free parent analytes appeared in plasma—only glucuronides (plus 6-gingerol sulfate >1.0 g), tmax 66–75 min, t1/2 <2 h. Spilanthol crosses Caco-2, rat gut, and mouse BBB (Veryser 2016, PMID 27296455), but lacks human oral PK. Liver: ginger LiverTox E; long-term human Acmella data missing.",
  "pmids": [
    "32368129",
    "35733629",
    "31651194",
    "25300574",
    "35147170",
    "18708382",
    "27296455",
    "37159592"
  ],
  "refs": [
    {
      "label": "Rondanelli et al., 2020 — Knee OA pilot study (J Pain Res, PMID 32368129)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32368129/"
    },
    {
      "label": "Poli et al., 2022 — Open-label cannabis adjuvant pilot (PMID 35733629)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35733629/"
    },
    {
      "label": "Bartels et al., 2015 — Ginger OA RCT meta-analysis (PMID 25300574)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25300574/"
    },
    {
      "label": "Crichton et al., 2022 — Oral ginger umbrella review (AJCN, PMID 35147170)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35147170/"
    },
    {
      "label": "Zick et al., 2008 — Human gingerol pharmacokinetics (PMID 18708382)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18708382/"
    },
    {
      "label": "NCBI LiverTox — Ginger (NBK548767, Likelihood score E)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548767/"
    }
  ]
}
```