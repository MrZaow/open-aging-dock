<!-- task_key=interaction_evidence_audit:vitamin_c_plus_iron | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Summary — Vitamin C + Iron (SYNERGY, Severity 2/4)

**Bottom line:** Ascorbic acid (vitamin C) produces a well-documented **luminal pharmacokinetic synergy** with non-heme iron, increasing acute fractional iron absorption in humans. However, randomized trial data and a 2024 meta-analysis show that **routinely adding high-dose vitamin C tablets to oral ferrous iron therapy yields only a marginal, likely clinically trivial hemoglobin advantage** in adults with iron deficiency anemia (IDA). International guidelines published between 2020 and 2026 still conflict on whether to recommend routine co-supplementation (Elmakki et al., 2026, PMID 43174977).

### 1. Mechanism of Interaction
- **Luminal reduction & chelation:** Ascorbic acid reduces poorly soluble ferric iron (Fe³⁺) to bioavailable ferrous iron (Fe²⁺) and forms soluble chelates that resist precipitation and counteract dietary inhibitors such as phytates and polyphenols (Teucher et al., 2004, PMID 15743017). Effective molar ratios are approximately **2:1 (AA:Fe)** for low-to-medium inhibitor meals (e.g., 20 mg AA : 3 mg Fe) and **>4:1** when inhibitors are high.
- **No hepatic/transporter DDI:** This interaction does not involve CYP450 enzymes, P-glycoprotein (P-gp), or UGT glucuronidation.
- **Counter-regulation by hepcidin:** Oral iron doses ≥60 mg in iron-deficient women (≥100 mg in IDA) trigger an acute rise in plasma hepcidin lasting ~24 h (subsiding by 48 h), which limits absorption of afternoon or consecutive-day doses (Stoffel et al., 2020, PMID 32650997).
- **Redox / pro-oxidant duality:** Beyond nutritional oral doses, supraphysiologic or intravenous ascorbate can act as a **pro-oxidant** in the presence of free "catalytic" iron ions released during tissue injury, raising oxidative stress concerns in critically ill patients (Halliwell, 2026, PMID 43240726).

### 2. Human Clinical Evidence
| Study | Design & Population | Key Finding |
| :--- | :--- | :--- |
| **Hallberg et al., 1989** (PMID 2911999) | Radioisotope wheat-roll meals (55Fe/59Fe) | Sodium phytate (2, 25, 250 mg phosphorus) cut iron absorption by 18%, 64%, and 82% (*p* < 0.001); ascorbic acid significantly counteracted inhibition. |
| **Li et al., 2020** (PMID 33136134) | Open-label equivalence RCT, n = 440 adults with IDA (96.8% women), 100 mg iron ± 200 mg vit C q8h for 3 mo | 2-week Hb change: +2.00 vs +1.84 g/dL (diff +0.16 g/dL, 95% CI −0.03 to 0.35), meeting 1 g/dL equivalence margin. 8-week ferritin diff +1.27 ng/mL (*p* = 0.21). AEs: 20.9% vs 20.5% (*p* = 0.82). |
| **von Siebenthal et al., 2023** (PMID 37357807) | Stable-isotope crossover (54Fe/57Fe/58Fe), n = 34 iron-depleted women (204 doses of 100 mg iron) | **80 mg AA** raised fractional iron absorption (FIA) by **+30%** (*p* < 0.001); **500 mg AA** added no extra benefit (*p* = 0.226). Coffee cut FIA by **−54%** (*p* = 0.004); breakfast + coffee cut FIA by **−66%** (*p* < 0.001) despite ~90 mg AA in orange juice. |
| **Deng et al., 2024** (PMID 40765927) | Systematic review & meta-analysis, 10 RCTs + 1 cohort (n = 1,930 patients with IDA) | Serum Hb MD **+0.14 g/dL** (95% CI 0.08–0.20, *p* < 0.01; 10 studies, n = 1,490); ferritin MD **+3.23 µg/L** (95% CI 1.63–4.84, *p* < 0.01; 9 studies, n = 1,682). Authors conclude routine vit C co-supplementation is unsupported. |

### 3. Practical Interpretation & Safety Framing
- **Timing beats megadosing:** In fasting, iron-depleted women, ~80 mg ascorbic acid (or an orange-juice/fruit serving alone) in the morning captures the full absorption enhancement, whereas taking iron with coffee or a full meal blunts uptake sharply (~4-fold difference vs orange juice alone; ~20 mg more absorbed iron per 100 mg dose, PMID 37357807).
- **Tolerability & dosing regimen:** Adding vitamin C did not worsen gastrointestinal adverse events in Li et al. (2020). Alternate-day morning ferrous iron (60–120 mg elemental iron under clinician supervision) may improve fractional absorption and adherence compared with split daily dosing (Stoffel et al., 2020, PMID 32650997).
- **Populations requiring medical avoidance/caution:** Per NIH Office of Dietary Supplements guidance, healthy adult Tolerable Upper Intake Levels (ULs) are **45 mg/day for iron** and **2,000 mg/day for vitamin C**, but **these ULs do not protect individuals with hereditary hemochromatosis or iron overload**, who should avoid both iron and vitamin C supplements unless specifically directed by their physician. Avoid unmonitored high-dose/IV ascorbate in states of tissue injury or suspected catalytic iron release (Halliwell, 2026, PMID 43240726).
- **Physician/pharmacist consultation:** Confirmed iron deficiency anemia requires evaluating the underlying cause (e.g., occult blood loss) and reviewing any prescription drugs before starting or combining supplements.

```json
{
  "id": "vitamin_c_plus_iron",
  "pair_a": "Vitamin C",
  "pair_b": "Iron",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Vitamine C + Fer",
  "name_en": "Vitamin C + Iron",
  "subtitle_fr": "Synergie d'absorption intestinale du fer non héminique (+30 % en prise aiguë), gain clinique modeste et précaution en cas de surcharge martiale.",
  "subtitle_en": "Acute non-heme iron absorption synergy (+30% fractional uptake), modest added hemoglobin gain, and caution in iron overload disorders.",
  "verdict_fr": "Synergie pharmacocinétique modérée et bien établie sur l'absorption aiguë du fer non héminique, sans interaction CYP450, P-gp ni UGT. En pratique, l'ajout systématique de vitamine C à une supplémentation orale en fer ne produit toutefois qu'un gain minime sur l'hémoglobine dans l'anémie ferriprive de l'adulte. L'association reste utile lorsque l'apport alimentaire contient des inhibiteurs (phytates, polyphénols), mais doit être évitée en cas d'hémochromatose ou de surcharge en fer.",
  "verdict_en": "Well-established moderate pharmacokinetic synergy enhancing acute non-heme iron absorption, with no CYP450, P-gp, or UGT interaction. However, routinely co-prescribing vitamin C with oral iron supplements yields only a marginal added hemoglobin increase in adults with iron deficiency anemia. It remains most useful alongside inhibitory dietary matrices (phytates, polyphenols), while supplemental co-use should be avoided in hemochromatosis or iron overload.",
  "mechanism_fr": "L'acide ascorbique agit dans la lumière gastro-intestinale par double mécanisme réducteur et chélateur : il réduit le fer ferrique (Fe³⁺), peu soluble, en fer ferreux (Fe²⁺) plus biodisponible et forme des complexes solubles qui limitent la précipitation alcaline et l'antagonisme des phytates ou des polyphénols (rapport molaire conseillé ≥2:1 pour une inhibition modérée, >4:1 si forte). Il n'existe aucune interaction métabolique CYP450, P-gp ou UGT. À l'inverse, le fer stimule l'hepcidine (pic persistant 24 h après ≥60 mg), limitant les prises rapprochées. Sur le plan redox, des doses élevées d'ascorbate (surtout intraveineuses) peuvent devenir pro-oxydantes en présence de fer catalytique libre.",
  "mechanism_en": "Ascorbic acid acts within the gastrointestinal lumen through reducing and chelating properties: it reduces poorly soluble ferric iron (Fe³⁺) to more bioavailable ferrous iron (Fe²⁺) and forms soluble chelates that resist alkaline precipitation and antagonism from phytates or polyphenols (typical molar ratio 2:1 for low-to-moderate inhibitors, >4:1 for high inhibitors). No CYP450, P-gp, or UGT pathway is involved. Downstream, oral iron doses ≥60 mg trigger an acute hepcidin rise lasting ~24 h that blunts subsequent doses. In redox terms, high-dose (especially IV) ascorbate can act as a pro-oxidant when catalytic iron ions are released.",
  "clinical_evidence_fr": "Chez 34 femmes carencées en fer (204 doses isotopiques de 100 mg de fer), 80 mg de vitamine C ont accru l'absorption fractionnelle de 30 % (p<0,001), sans gain additionnel à 500 mg (p=0,226) ; le café (−54 %) et le petit-déjeuner caféiné (−66 %) l'effondrent malgré ~90 mg d'ascorbate. La vitamine C contrecarre aussi l'inhibition des phytates (jusqu'à −82 %). En revanche, l'essai d'équivalence de Li et al. (2020, n=440) montre une équivalence d'hémoglobine à 2 semaines (+0,16 g/dL ; IC 95 % −0,03 à 0,35) et autant d'effets indésirables (20,9 % vs 20,5 %). Une méta-analyse (2024, 11 études, n=1 930) retrouve seulement +0,14 g/dL d'Hb et +3,23 µg/L de ferritine.",
  "clinical_evidence_en": "In a stable-isotope crossover trial in 34 iron-depleted women (204 doses of 100 mg iron), 80 mg ascorbic acid raised fractional iron absorption by 30% (p<0.001), while 500 mg gave no added gain (p=0.226); coffee (−54%) and breakfast with coffee (−66%) strongly blunted uptake despite ~90 mg ascorbate. Earlier radioisotope data showed ascorbic acid counters phytate inhibition (up to −82%). Yet Li et al. (2020 RCT, n=440) met equivalence for 2-week hemoglobin change (+0.16 g/dL; 95% CI −0.03 to 0.35) with similar adverse events (20.9% vs 20.5%). A 2024 meta-analysis (11 studies, n=1,930) found only +0.14 g/dL Hb and +3.23 µg/L ferritin.",
  "guidance_fr": "En l'absence de surcharge martiale, si une supplémentation en fer est décidée avec un médecin ou un pharmacien, une petite dose de vitamine C (ex. ~80 mg ou un aliment riche en vitamine C) le matin, à distance des repas, du café ou du thé, optimise l'absorption aiguë sans qu'il soit utile de monter à 500 mg. Les protocoles récents évaluent la prise matinale un jour sur deux (60–120 mg de sel ferreux selon avis médical). Toute anémie ferriprive ou association à des médicaments sur ordonnance impose un bilan et un suivi avec un médecin ou un pharmacien (pas d'automédication). Éviter tout supplément de fer ou de vitamine C en cas d'hémochromatose ou de surcharge en fer (limites NIH adultes sains : 45 mg/j fer, 2 000 mg/j vitamine C).",
  "guidance_en": "Absent iron overload, if oral iron is advised by a physician or pharmacist, pairing it with a modest vitamin C source (e.g., ~80 mg or vitamin C-rich fruit/juice) in the morning away from meals, coffee, or tea optimizes acute absorption; 500 mg offers no added benefit. Recent stable-isotope studies favor alternate-day morning dosing (60–120 mg ferrous salt under clinical guidance). Because iron deficiency anemia and prescription drugs require individualized evaluation, confirm diagnosis, formulation, and any spacing with a physician or pharmacist. Avoid supplemental iron and vitamin C in hemochromatosis or iron overload (NIH ULs for healthy adults: 45 mg/day iron, 2,000 mg/day vitamin C).",
  "pmids": [
    "40765927",
    "33136134",
    "37357807",
    "32650997",
    "15743017",
    "2911999",
    "43174977",
    "43240726"
  ],
  "refs": [
    {
      "label": "Deng et al. (2024) — Blood Vessel Thromb Hemost (Meta-analysis, PMID 40765927)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40765927/"
    },
    {
      "label": "Li et al. (2020) — JAMA Netw Open (Equivalence RCT, n=440, PMID 33136134)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33136134/"
    },
    {
      "label": "von Siebenthal et al. (2023) — Am J Hematol (Stable-isotope trial, PMID 37357807)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37357807/"
    },
    {
      "label": "Stoffel et al. (2020) — Mol Aspects Med (Hepcidin kinetics review, PMID 32650997)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32650997/"
    },
    {
      "label": "Teucher et al. (2004) — Int J Vitam Nutr Res (Mechanism & molar ratios, PMID 15743017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15743017/"
    },
    {
      "label": "Halliwell (2026) — Free Radic Biol Med (Ascorbate redox & catalytic iron, PMID 43240726)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43240726/"
    }
  ]
}
```