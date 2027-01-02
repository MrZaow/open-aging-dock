<!-- task_key=supplement_evidence_audit:rosehip_extract_rosa_canina_tiliroside | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Rosehip Extract (*Rosa canina*, Tiliroside)

**Verdict: `TIER_3` (Limited / Mixed Human Evidence — No Longevity Trials)**
**Domain:** `inflammation` (secondary: cardiometabolic / visceral fat)

## 1. Formulation Heterogeneity (Matrix Mismatch)
Clinical trials evaluate three non-interchangeable preparations:
1. **Whole fruit/seed powder** (Hyben-Vital/Litozin, 5 g/day) rich in galactolipids (GOPO) and triterpenes, tested in osteoarthritis (OA).
2. **Drink powder** (40 g/day), tested for cardiometabolic markers (`22166897`).
3. **Standardized *trans*-tiliroside extract** (100 mg/day, ≥0.1% *trans*-tiliroside), tested for visceral fat (`25834460`, `28920463`).

Outcomes from 5 g/day whole powder or 40 g/day drinks cannot be extrapolated to 100 mg/day tiliroside extracts.

## 2. Human Clinical Evidence
- **OA Pain (Whole Powder):** Christensen 2008 (*Osteoarthritis Cartilage*, PMID `18407528`) pooled 3 small Hyben-Vital-funded RCTs (N=287, median 3 mo): ES=0.37 (95% CI 0.13–0.60, p=0.002, I²=0%; OR=2.19, NNT=6, 95% CI 4–13). Yet multicenter NCT01459939 (N=120) showed no between-group difference vs placebo (>50% improvement in both arms), with only a post-hoc weight-normalized correlation (`41599942`). An independent 2019 GRADE panel (*Pain Med*, `30986309`) gave **no recommendation** due to weak evidence and capsule burden.
- **Active-Adult Knee Pain (Combo):** Noah 2026 (*Front Sports Act Living*, PMID `42997329`, N=138, 8 wk; 1,200 mg cartilage hydrolysate + 380 mg *R. canina* peel extract) missed its primary SLSD endpoint (−2.2 vs −2.4; delta −0.2, 95% CI −1.1 to 0.7, p>0.05).
- **Visceral Fat (Tiliroside Extract):** Nagatomo 2015 (*Diabetes Metab Syndr Obes*, PMID `25834460`, N=32 preobese, 12 wk) reported 100 mg/day reduced abdominal total/visceral fat area, weight, and BMI vs baseline (p<0.01) and placebo, plus subcutaneous fat vs placebo (p<0.05). Small, single-center, manufacturer-linked; un-replicated.
- **Cardiometabolic / Autonomic:** Andersson 2012 (*Eur J Clin Nutr*, PMID `22166897`, N=31 obese, 6-wk crossover, 40 g/day) lowered SBP (−3.4%, p=0.021), total cholesterol (−4.9%, p=0.0018), LDL-C (−6.0%, p=0.012), and Reynolds score (−17%, p=0.007), with no change in weight, DBP, glucose tolerance, HDL, TG, or inflammatory markers. Belkhelladi 2023 (*Cureus*, PMID `38283449`) systematically reviewed LDL-C/glucose RCTs and rated findings **mixed**. Ghelmani 2026 (*Daru*, PMID `42831964`, N=60/57 completed, 4 wk, 1,000 mg/day) reduced T2DM orthostatic symptoms (OIQ p=0.001) and OH prevalence (PR=2.57, 95% CI 1.18–5.62)—preliminary data.
- **Longevity:** Zero human mortality, frailty, epigenetic-clock, or healthspan RCTs.

## 3. Bioavailability, First-Pass & PK
Human PK of intact *trans*-tiliroside is uncharacterized. In Caco-2 monolayers (Luo 2015, *Xenobiotica*, PMID `25761590`), *trans*-tiliroside has low permeability (Papp = 0.62×10⁻⁶ cm/s vs 3.1×10⁻⁶ cm/s for kaempferol and 22.8×10⁻⁶ cm/s for *p*-coumaric acid) and active **MRP2 efflux** (MK571, rifampicin, or 10 µM kaempferol raised transfer 3–5×). Bioactivity likely relies on gut-microbial cleavage plus Phase II glucuronidation/sulfation.

## 4. Regulatory Limits, LiverTox & Interactions
- **Regulatory / ULs:** FDA GRAS covers food flavoring extractives only (21 CFR §182.20). No authorized EFSA health claim (Art. 13.1 botanical claims on-hold) and no EMA HMPC monograph for *Rosa canina* fruit. No UL exists for rosehip/tiliroside; vitamin C–rich forms follow the NIH ODS adult vitamin C UL of **2,000 mg/day** (GI distress, oxalate/stone risk, iron overload caution; extracts often hold minimal vitamin C).
- **LiverTox / Toxicology:** Not listed as a cause of clinically apparent liver injury in NIH LiverTox (NBK547852). OECD-GLP studies of tiliroside-standardized extract (Nagatomo 2018, *Hum Exp Toxicol*, PMID `28920463`) were negative for genotoxicity with a 90-day rat oral **NOAEL >1,000 mg/kg/day**.
- **Interactions:** Whole OA powder showed no platelet/coagulation inhibition in reviewed trials (Cohen 2012, *Aust Fam Physician*, `22762068`). Apply theoretical caution with **warfarin** (INR monitoring) and MRP2/UGT substrates.

## 5. Bottom Line
Well-tolerated OTC botanical with preliminary joint and cardiometabolic signals, graded **TIER_3** due to small/industry-funded RCTs, null OA/combination primary outcomes, matrix mismatch across doses, low tiliroside permeability, and absent longevity data.

```json
{
  "id": "rosehip_extract_rosa_canina_tiliroside",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Extrait de Cynorrhodon (Rosa canina, Tiliroside)",
  "name_en": "Rosehip Extract (Rosa canina, Tiliroside)",
  "subtitle_fr": "Signaux modestes sur la douleur arthrosique (poudre entière) et la graisse viscérale (N=32) ; faible biodisponibilité du tiliroside et aucune donnée longévité.",
  "subtitle_en": "Modest OA pain signals (whole powder) and small visceral-fat RCT (N=32); low tiliroside permeability, mixed cardiometabolic data, and no longevity trials.",
  "verdict_fr": "Preuves humaines limitées et hétérogènes (TIER_3). Les méta-analyses sur la poudre entière (5 g/j) montrent un effet modeste sur la douleur arthrosique (ES 0,37 ; N=287, financé fabricant), mais un essai multicentrique ultérieur (NCT01459939) est neutre face au placebo et un panel GRADE indépendant ne formule aucune recommandation. L'extrait titré en tiliroside (100 mg/j) repose sur un seul petit ECR (N=32) sur la graisse viscérale, sans réplication indépendante. Les données cardiométaboliques sont mixtes et aucun essai humain ne mesure la longévité, la mortalité ou le vieillissement biologique.",
  "verdict_en": "Limited, mixed human evidence (TIER_3). A meta-analysis of whole powder (5 g/day) reports modest OA pain relief (ES 0.37; N=287, all manufacturer-funded), yet a later multicenter trial (NCT01459939) showed no significant between-group difference vs placebo and an independent GRADE panel issued no recommendation. Tiliroside-standardized extract (100 mg/day) relies on a single small RCT (N=32) for visceral fat without independent replication. Cardiometabolic reviews are mixed, and zero human trials evaluate longevity, mortality, or biological aging endpoints.",
  "profile_fr": "Le cynorrhodon (fruit de Rosa canina) regroupe deux matrices non interchangeables : la poudre entière séchée riche en galactolipides (GOPO) et acides triterpéniques (étudiée dans l'arthrose), et les extraits concentrés standardisés en trans-tiliroside (glycoside de kaempférol, étudié sur l'adiposité viscérale). Mécaniquement, les composés phénoliques et lipidiques modulent NF-κB, COX/5-LOX, IL-6 et PPAR (α/γ) in vitro et chez le rongeur. La transposition clinique vers des marqueurs de vieillissement humain reste néanmoins non démontrée.",
  "profile_en": "Rosehip (Rosa canina fruit) spans non-interchangeable matrices: dried whole fruit/seed powder containing galactolipids (GOPO) and triterpene acids (studied for osteoarthritis), and concentrated extracts standardized to trans-tiliroside (a kaempferol glycoside ester studied for visceral fat). Preclinically, polyphenols, triterpenes, and galactolipids modulate NF-κB, COX/5-LOX, IL-6, and PPAR pathways. Clinical translation into systemic anti-inflammaging or hard healthspan benefits in humans remains unproven.",
  "dose_form_fr": "Ne pas confondre les formes étudiées : (1) extrait hydro-éthanolique standardisé à ≥0,1 % de trans-tiliroside : 100 mg/j (1 comprimé, 12 semaines) dans l'essai adiposité viscérale ; (2) poudre entière standardisée (graines/coques) : 5 g/j dans l'arthrose (charge en gélules élevée) ; (3) boisson à 40 g/j dans l'essai cardiométabolique ; (4) 1 000 mg/j (2×500 mg) sur l'hypotension orthostatique diabétique. Aucune posologie « longévité » ni aucune allégation santé EFSA autorisée (allégations botaniques art. 13.1 en attente).",
  "dose_form_en": "Do not conflate distinct clinical forms: (1) hydro-ethanolic extract standardized to ≥0.1% trans-tiliroside: 100 mg/day (12 weeks) in the visceral-fat trial; (2) standardized whole seed/shell powder: 5 g/day in OA trials (high capsule burden); (3) 40 g/day drink powder in the cardiometabolic crossover trial; (4) 1,000 mg/day (2×500 mg) for diabetic orthostatic hypotension. No validated longevity dose or authorized EFSA health claim exists (EU Art. 13.1 botanical claims remain on-hold).",
  "safety_fr": "Tolérance globalement favorable en essais courts (4 à 12 semaines). Pas de limite supérieure officielle (UL) pour le cynorrhodon ni le tiliroside ; les préparations riches en vitamine C relèvent de l'UL adulte NIH ODS de 2 000 mg/j (diarrhée osmotique, risque d'oxalate/lithiase rénale chez les sujets prédisposés, absorption accrue du fer si hémochromatose). Statut FDA GRAS uniquement comme arôme/extrait alimentaire (21 CFR §182.20). Absence de signal hépatotoxique dans LiverTox (NBK547852) ; NOAEL >1 000 mg/kg/j sur 90 jours chez le rat (BPL-OCDE). Prudence théorique avec la warfarine (suivi INR) et les substrats MRP2/UGT.",
  "safety_en": "Generally well tolerated in short trials (4–12 weeks). No official UL exists for rosehip or tiliroside; vitamin C–rich preparations fall under the NIH ODS adult vitamin C UL of 2,000 mg/day (GI osmotic diarrhea, oxalate/kidney-stone risk in susceptible people, higher iron absorption in hemochromatosis; concentrated extracts often hold minimal vitamin C). FDA GRAS covers food flavoring use only (21 CFR §182.20). No clinically apparent liver injury signal in NIH LiverTox (NBK547852); OECD-GLP 90-day rat oral NOAEL >1,000 mg/kg/day. Use theoretical caution with warfarin (INR monitoring) and MRP2/UGT substrates.",
  "human_evidence_fr": "Arthrose (poudre entière 5 g/j) : méta-analyse Christensen 2008 (3 ECR, N=287, 3 mois, sponsorisés Hyben-Vital) : ES 0,37 (IC 95 % 0,13–0,60 ; p=0,002), OR 2,19, NNT=6 ; cependant NCT01459939 (N=120) est nul face au placebo et l'essai Noah 2026 (N=138, collagène + 380 mg R. canina) échoue sur son critère principal SLSD (−2,2 vs −2,4 ; p>0,05). Graisse viscérale : Nagatomo 2015 (N=32, 100 mg/j, 12 sem.) observe une baisse significative du gras viscéral et de l'IMC (p<0,01 vs base, supérieure au placebo). Cardiométabolique : Andersson 2012 (N=31, 40 g/j, 6 sem.) baisse TAS −3,4 %, LDL −6,0 %, score Reynolds −17 % ; revue Belkhelladi 2023 jugée mixte. Ghelmani 2026 (N=60 DT2, 1 g/j, 4 sem.) réduit les symptômes orthostatiques (p=0,001 ; PR=2,57).",
  "human_evidence_en": "Osteoarthritis (whole powder 5 g/day): Christensen 2008 meta-analysis (3 Hyben-Vital-funded RCTs, N=287, median 3 months) reported ES 0.37 (95% CI 0.13–0.60, p=0.002), OR 2.19, NNT=6; however, NCT01459939 (N=120) was null vs placebo and Noah 2026 (N=138, cartilage hydrolysate + 380 mg R. canina) missed its primary SLSD pain endpoint (−2.2 vs −2.4, p>0.05). Visceral fat: Nagatomo 2015 (N=32, 100 mg/day, 12 weeks) reported lower visceral fat area, weight, and BMI (p<0.01 vs baseline, significantly > placebo). Cardiometabolic: Andersson 2012 (N=31, 40 g/day, 6 weeks) reduced SBP −3.4%, LDL −6.0%, and Reynolds score −17%; Belkhelladi 2023 review rated results mixed. Ghelmani 2026 (N=60 T2DM, 1 g/day, 4 weeks) improved orthostatic symptoms (p=0.001, PR 2.57).",
  "pk_liver_fr": "La pharmacocinétique humaine du trans-tiliroside intact reste peu documentée. Sur modèle intestinal Caco-2 (Luo 2015), le trans-tiliroside présente une faible perméabilité apparente (Papp = 0,62×10⁻⁶ cm/s, contre 3,1×10⁻⁶ cm/s pour le kaempférol et 22,8×10⁻⁶ cm/s pour l'acide p-coumarique) et subit un efflux actif par MRP2 : les inhibiteurs MK571/rifampicine ou le kaempférol (10 µM) multiplient son transfert par 3 à 5. L'action biologique dépend probablement du clivage microbien intestinal et de la conjugaison phase II (glucuronoconjugaison/sulfatation). Côté hépatique : aucun cas clinique d'hépatotoxicité listé dans NIH LiverTox, génotoxicité négative et NOAEL oral >1 000 mg/kg/j sur 90 jours chez le rat (Nagatomo 2018).",
  "pk_liver_en": "Human pharmacokinetics of intact trans-tiliroside remain poorly characterized. In Caco-2 intestinal monolayers (Luo 2015), trans-tiliroside shows low apparent permeability (Papp = 0.62×10⁻⁶ cm/s vs 3.1×10⁻⁶ cm/s for kaempferol and 22.8×10⁻⁶ cm/s for p-coumaric acid) and active apical efflux via MRP2: inhibitors (MK571, rifampicin) or 10 µM kaempferol increase transport 3- to 5-fold. Systemic exposure likely relies on gut-microbial deglycosylation/cleavage plus Phase II glucuronidation and sulfation. Hepatic safety is reassuring: no LiverTox DILI signal, negative GLP genotoxicity battery, and 90-day rat oral NOAEL >1,000 mg/kg/day (Nagatomo 2018).",
  "pmids": [
    "18407528",
    "25834460",
    "22166897",
    "38283449",
    "42831964",
    "42997329",
    "25761590",
    "28920463"
  ],
  "refs": [
    {
      "label": "Christensen et al. 2008 — Osteoarthritis Meta-Analysis (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18407528/"
    },
    {
      "label": "Nagatomo et al. 2015 — Tiliroside Rosehip Visceral Fat RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25834460/"
    },
    {
      "label": "Andersson et al. 2012 — Cardiometabolic Crossover RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22166897/"
    },
    {
      "label": "Luo et al. 2015 — trans-Tiliroside Caco-2 / MRP2 Transport (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25761590/"
    },
    {
      "label": "Nagatomo et al. 2018 — 90-Day GLP Toxicity & Genotoxicity (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28920463/"
    },
    {
      "label": "NIH LiverTox — Drug- and Herb-Induced Liver Injury Database",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```