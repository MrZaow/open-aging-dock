<!-- task_key=supplement_evidence_audit:cetylated_fatty_acids_cfa | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Cetylated Fatty Acids (CFA)

**Verdict: `TIER_3` (Preliminary / Limited Human Evidence) — Category: `inflammation`**

### 1. Scope & Corpus Reality
Cetylated fatty acids (CFAs) are waxy monoesters synthesized from cetyl alcohol (hexadecan-1-ol) and long-chain fatty acids—chiefly myristic and oleic acids (derived from refined olive oil in the EU-authorized novel food, or historically from beef tallow in cetyl myristoleate complex [CMC]). Despite wide OTC joint-health marketing, PubMed indexes only **28 publications** mentioning CFAs, cetyl myristoleate, or Celadrin since 1994. There are **zero human trials** measuring aging biomarkers, healthspan, lifespan, sarcopenia, or structural cartilage preservation.

### 2. Human Clinical Trials & Meta-Analysis
Oral evidence relies on **three small, short-duration knee OA RCTs (n=48–64, ≤68 days)**:

- **Hesslink et al., 2002 (`PMID: 12180734`, *J Rheumatol*)**: DB-PC RCT (n=64; 33 Celadrin vs 31 vegetable oil placebo, 68 days). Knee flexion improved +10.1° vs +1.1° (p<0.001) and Lequesne Algofunctional Index improved -5.4 vs -2.1 (p<0.001); knee extension did not improve.
- **Mohebi et al., 2023 (`PMID: 38282946`, *Mediterr J Rheumatol*)**: Parallel-arm RCT (no placebo; n=48). Oral CFA 350 mg TID (1.05 g/d) for 30 d vs meloxicam 15 mg/d for 10 d. Both arms improved vs baseline on OKS, WOMAC, and VAS with no significant between-group differences at 2, 4, or 8 weeks post-treatment; zero AEs in the CFA arm. Unequal durations and absent placebo/non-inferiority powering limit causal inference.
- **Zodeleva et al., 2025 (`PMID: 40855215`, *Eur J Clin Nutr*)**: DB-PC RCT (n=60, grade 3–4 knee OA, 85% female, age 66.0 ± 7.7 y) testing 1.5 g/d oral CFA vs placebo for 60 d. Primary VAS pain fell -1.7 cm vs -0.6 cm (p<0.005); flexion (+3.8°) and external rotation (+2.9°) favored CFA (p≤0.001). **Total WOMAC was non-significant vs placebo** (-19.5 vs -15.8; diff -3.7, 95% CI -8.3 to 0.8, p=0.108). Mild AEs: 4/30 (0 withdrawals). Industry-linked (PharmaNutra S.p.A. sponsorship/employee co-authorship).
- **Tung et al., 2026 (`PMID: 40737055`, *Clin Exp Rheumatol*)**: SR/MA pooling **5 RCTs + 2 pre-post studies (n=357)**. Pooled effects favored CFA for pain (SMD -0.37, 95% CI -0.60 to -0.15, p=0.0009), knee ROM (SMD 7.80, 95% CI 4.15 to 11.45, p<0.0001), and function (SMD -0.32, 95% CI -0.51 to -0.13, p=0.0007); stiffness was NS. Subgroup gains occurred **only with oral capsules, not topical cream**. Mixing pre-post studies with small RCTs keeps certainty low.

### 3. Oral Bioavailability, ADME & First-Pass Metabolism
There are **no published human oral ADME/PK studies** (Cmax, Tmax, intact-ester exposure, or intestinal hydrolysis). Both **EFSA 2010 (`PMID: 42005765`)** and **EFSA 2021 (`PMID: 34306218`)** explicitly confirm this gap. Legacy rat data cited by EFSA (2021) indicate slow wax-ester hydrolysis; ~34% of cetyl alcohol in corn oil was absorbed, transported mostly via thoracic lymph, and oxidized in intestinal mucosa/liver to hexadecanal then palmitic acid entering lipid/TCA pathways. No human CYP450 or hepatic first-pass data exist.

### 4. Regulatory Limits, LiverTox & Drug Interactions
- **EFSA 2010 (`PMID: 42005765`)**: Safety of CMC (~1.65 g/d CFA) **not established** due to absent ADME.
- **EFSA 2021 (`PMID: 34306218`) & EU Reg 2022/187**: Authorized olive-oil-derived CFAs (~83% esters) as adult Novel Food at **≤1.6 g/day**—based on a 90-day rat NOAEL of **4,500 mg/kg/d** (`PMID: 33145810`, Brilli & Tarantino 2021; non-genotoxic), UF=200, 70 kg bw—below the proposed 2.1 g/d. Zero human data in dossier.
- **FDA & NIH**: US FDA issued "no questions" on **GRN 1043** (Oct 2022, PharmaNutra S.p.A.) for select foods. **No NIH ODS monograph or UL** exists.
- **LiverTox**: Absent from NIH/NIDDK LiverTox; no established clinical hepatotoxicity signal.
- **Interactions**: Glucosamine + Celadrin (~1.5 g/d × 2 wk) altered platelet aggregation ≥20% in 5–7/24 healthy adults (ADP 5 µM, collagen, arachidonic acid; P2Y12 unchanged; **Lin & Jones 2010, `PMID: 20218092`**). Confounded by glucosamine, so treat antiplatelet/anticoagulant co-use cautiously. Cetyl alcohol is a known topical contact allergen.

### 5. Tier Justification
Total oral DB-PC sample across 24 years is only n=124, total WOMAC missed significance vs placebo in 2025, trials carry industry ties, human PK/ADME is absent, and longevity endpoints are zero. **`TIER_3`** captures limited short-term knee OA symptomatic evidence with an acceptable adult safety ceiling (≤1.6 g/day).

```json
{
  "id": "cetylated_fatty_acids_cfa",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Acides gras cétylés (CFA)",
  "name_en": "Cetylated Fatty Acids (CFA)",
  "subtitle_fr": "Esters d'acides gras pour l'inconfort articulaire : preuves humaines modestes et courtes, sans PK humaine ni données de longévité",
  "subtitle_en": "Esterified fatty acids for joint discomfort: modest short-term knee OA signal, no human PK/ADME or longevity data",
  "verdict_fr": "TIER 3 — Preuves humaines préliminaires et ciblées. Les acides gras cétylés (CFA) présentent un signal symptomatique modeste dans la gonarthrose à court terme (≤68 jours), mais les essais oraux restent très petits (n=48–64), parfois liés au fabricant, et le score WOMAC total n'a pas atteint la significativité contre placebo dans l'ECR 2025 (p=0,108). Aucune étude humaine ne mesure la pharmacocinétique orale, la modification structurale du cartilage ou des marqueurs de vieillissement/longévité. Le profil de tolérance à court terme paraît favorable, encadré en UE à ≤1,6 g/jour chez l'adulte (EFSA 2021). Intérêt éventuel limité au confort articulaire d'appoint, non validé comme complément anti-âge systémique.",
  "verdict_en": "TIER 3 — Preliminary, indication-specific human evidence. Oral cetylated fatty acids (CFAs) show a modest short-term symptomatic signal in knee osteoarthritis (≤68 days), but oral trials remain small (n=48–64), include industry-linked sponsorship, and the 2025 placebo-controlled RCT missed statistical significance on total WOMAC (p=0.108). There are zero human oral PK/ADME trials, no structural disease-modification data (cartilage/imaging), and no aging, healthspan, or longevity endpoints. Short-term tolerability appears favorable, capped at ≤1.6 g/day for adults under EU Novel Food rules (EFSA 2021). Potential role is restricted to adjunctive joint comfort, not general anti-aging supplementation.",
  "profile_fr": "Les CFA sont des esters cireux formés d'acides gras à longue chaîne (principalement myristique et oléique, issus notamment d'huile d'olive raffinée pour le Novel Food UE ou historiquement de suif pour le complexe cétyl myristoléate) estérifiés avec l'alcool cétylique (hexadécan-1-ol). Ils ne doivent pas être confondus avec les oméga-3 EPA/DHA ni avec le seul cétyl myristoléate isolé. Mécanismes proposés : lubrification/stabilisation des membranes synoviales et modulation anti-inflammatoire locale (hypothèse récente d'inhibition de la MAGL et d'activation indirecte endocannabinoïde, encore préclinique).",
  "profile_en": "CFAs are waxy monoesters combining long-chain fatty acids (chiefly myristic and oleic acids—derived from refined olive oil in the EU-authorized novel food, or historically from beef tallow in cetyl myristoleate complex) with cetyl alcohol (hexadecan-1-ol). They are distinct from omega-3 EPA/DHA and from isolated cetyl myristoleate alone. Proposed mechanisms include synovial and cell-membrane stabilization plus modest anti-inflammatory/analgesic modulation (including preliminary preclinical hypotheses involving local monoacylglycerol lipase inhibition). No human mechanistic biomarker trials confirm systemic aging pathway engagement.",
  "dose_form_fr": "Les essais oraux positifs ou comparatifs utilisent 1,05 g/jour (350 mg × 3/j, 30 j), 1,5 g/jour (60 j) ou les capsules propriétaires Celadrin (68 j), généralement en prises fractionnées. Aucun standard posologique consensuel n'existe hors UE, et les étiquettes varient selon la fraction d'esters (ex. ~83 % de CFA dans la formulation autorisée UE contre 50 % dans l'ancien CMC). L'EFSA (2021) fixe une dose sûre maximale à 1,6 g/jour chez l'adulte uniquement (en deçà des 2,1 g/jour demandés par le déposant). Les crèmes topiques sont mieux étudiées localement mais ressortent non significatives en sous-groupe dans la méta-analyse 2026.",
  "dose_form_en": "Human oral trials tested 1.05 g/day (350 mg TID for 30 days), 1.5 g/day (60 days), or proprietary Celadrin capsules (68 days). Product composition varies sharply across brands (e.g., ~83% CFAs in the EU-authorized olive-oil-derived mixture vs 50% CFAs in older beef-tallow CMC), so verify exact ester content rather than gross complex weight. EFSA (2021) caps safe adult Novel Food intake at 1.6 g/day—below the applicant's proposed 2.1 g/day. Topical creams exist for local use, but pooled subgroup analysis (2026) found statistically significant benefits only for oral capsules.",
  "safety_fr": "Aucune fiche ni signalement d'hépatotoxicité clinique (DILI) dans NIH/NIDDK LiverTox. En préclinique, Lipocet® est non génotoxique in vitro avec une DSENO (NOAEL) de 4 500 mg/kg/j sur 90 jours chez le rat (Brilli & Tarantino, 2021). L'EFSA (2021) a autorisé les CFA comme Novel Food adulte jusqu'à 1,6 g/j (UF=200 sur 70 kg), alors qu'elle avait refusé le CMC en 2010 faute d'ADME ; la FDA a émis un avis sans objection GRN 1043 (2022) pour certains aliments. Aucune limite supérieure (UL) NIH ODS. Événements indésirables humains rares et légers (4/30 à 60 j). Prudence avec anticoagulants/antiagrégants : signal plaquettaire (ADP/collagène/AA) sous glucosamine + Celadrin (Lin & Jones, 2010 ; facteur confondant glucosamine). Allergie de contact connue à l'alcool cétylique (topique).",
  "safety_en": "No monograph or established DILI signal in NIH/NIDDK LiverTox. Nonclinical testing found Lipocet® non-genotoxic in vitro with a 90-day rat NOAEL of 4,500 mg/kg/day (Brilli & Tarantino, 2021). EFSA (2021) authorized olive-oil-derived CFAs as an adult Novel Food up to 1.6 g/day (UF=200, 70 kg bw)—reversing its 2010 refusal of CMC over missing ADME—and US FDA issued a no-questions letter for GRN 1043 (2022, select foods). No NIH ODS Tolerable Upper Intake Level exists. Short-term human AEs are mild (4/30 at 60 d). Caution with anticoagulants/antiplatelets: glucosamine + Celadrin altered platelet aggregation in 5–7/24 adults (Lin & Jones, 2010; confounded by glucosamine). Cetyl alcohol is a known topical contact allergen.",
  "human_evidence_fr": "Corpus PubMed très restreint (28 références au total depuis 1994). Trois petits ECR oraux dans la gonarthrose : Hesslink et al. 2002 (DB-PC, n=64, 68 j, Celadrin : flexion +10,1° vs +1,1°, LAI -5,4 vs -2,1, p<0,001 ; extension NS) ; Mohebi et al. 2023 (n=48, 30 j 1,05 g/j vs méloxicam 10 j, sans placebo : amélioration intra-groupe comparable, pas d'écart inter-groupe) ; Zodeleva et al. 2025 (DB-PC, n=60, 60 j 1,5 g/j, parrainage lié à PharmaNutra : EVA douleur -1,7 vs -0,6 cm, p<0,005 ; flexion +3,8°, p≤0,001 ; WOMAC total NS : -3,7, IC95 % [-8,3 ; 0,8], p=0,108). Méta-analyse Tung et al. 2026 (5 ECR + 2 études pré-post, n=357) : douleur SMD -0,37, fonction -0,32, amplitude SMD 7,80, raideur NS ; bénéfice oral seul en sous-groupe. Zéro donnée de longévité ou de régénération cartilagineuse.",
  "human_evidence_en": "Very small PubMed corpus (28 records since 1994). Three small oral knee OA RCTs: Hesslink et al. 2002 (DB-PC, n=64, 68 d, Celadrin: flexion +10.1° vs +1.1°, LAI -5.4 vs -2.1, p<0.001; extension NS); Mohebi et al. 2023 (n=48, 1.05 g/d × 30 d vs meloxicam × 10 d, no placebo: similar within-group gains, no between-group difference, unequal durations); Zodeleva et al. 2025 (DB-PC, n=60, 1.5 g/d × 60 d, PharmaNutra-linked: VAS pain -1.7 vs -0.6 cm, p<0.005; flexion +3.8°, p≤0.001; total WOMAC NS: -3.7, 95% CI [-8.3, 0.8], p=0.108). Tung et al. 2026 meta-analysis (5 RCTs + 2 pre-post, n=357) found pain SMD -0.37, function -0.32, ROM SMD 7.80, stiffness NS, driven by oral capsules. Zero longevity, lifespan, or structural OA imaging outcomes.",
  "pk_liver_fr": "Lacune majeure : aucune étude ADME ou pharmacocinétique orale humaine (Cmax, Tmax, biodisponibilité, part hydrolysée vs intacte) n'a été publiée ni soumise à l'EFSA (confirmé dans les avis EFSA 2010 et 2021). Les esters d'acides gras à longue chaîne sont présumés hydrolysés lentement dans la lumière intestinale en acides gras libres (myristique, oléique) et alcool cétylique (hexadécan-1-ol). D'après d'anciennes données chez le rat (citées par EFSA 2021), ~34 % d'une dose d'alcool cétylique dans l'huile est absorbée et majoritairement oxydée dès la muqueuse intestinale puis le foie en hexadécanal puis acide palmitique, rejoignant la β-oxydation et les triglycérides. Une faible fraction d'esters intacts pourrait être absorbée par voie lymphatique. Aucune donnée humaine CYP450 ni de métabolisme de premier passage hépatique spécifique n'est disponible.",
  "pk_liver_en": "Major evidence gap: zero human oral ADME or pharmacokinetic studies (Cmax, Tmax, systemic bioavailability, intact vs hydrolyzed fraction) have been published or submitted to EFSA (explicitly noted in both 2010 and 2021 opinions). Long-chain wax esters are expected to undergo slow gastrointestinal hydrolysis into fatty acids (myristic, oleic) and cetyl alcohol (hexadecan-1-ol). Legacy rat data cited by EFSA (2021) indicate ~34% absorption of cetyl alcohol in corn oil (higher in older balance studies), mostly transported via thoracic lymph and oxidized within intestinal mucosa and liver to hexadecanal then palmitic acid, entering standard lipid and TCA pathways. Trace intact ester absorption cannot be ruled out. No human CYP450 or hepatic first-pass interaction data exist.",
  "pmids": [
    "40737055",
    "40855215",
    "38282946",
    "12180734",
    "34306218",
    "42005765",
    "33145810",
    "20218092"
  ],
  "refs": [
    {
      "label": "Tung et al. (2026) — Meta-analysis, Clin Exp Rheumatol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40737055/"
    },
    {
      "label": "Zodeleva et al. (2025) — Oral CFA Knee OA RCT, Eur J Clin Nutr",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40855215/"
    },
    {
      "label": "Mohebi et al. (2023) — Oral CFA vs Meloxicam RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38282946/"
    },
    {
      "label": "Hesslink et al. (2002) — Oral CFA Knee OA RCT, J Rheumatol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12180734/"
    },
    {
      "label": "EFSA NDA Panel (2021) — Novel Food Safety Opinion (1.6 g/d)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34306218/"
    },
    {
      "label": "FDA GRAS Notice Inventory (GRN 1043, no questions, 2022)",
      "url": "https://www.fda.gov/food/food-ingredients-packaging/generally-recognized-safe-gras"
    }
  ]
}
```