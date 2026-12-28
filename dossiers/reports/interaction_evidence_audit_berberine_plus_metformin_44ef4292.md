<!-- task_key=interaction_evidence_audit:berberine_plus_metformin | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Berberine + Metformin

**Verdict:** `CAUTION` (**Severity 2/4 — Moderate**) | **Type:** OTC alkaloid (`Berberine`) × Rx antidiabetic (`Metformin`)

### 1. Executive Summary
Berberine and metformin converge on insulin sensitivity and glycemic control, but human and mechanistic evidence supports **moderate caution** rather than an unqualified `SYNERGY` rating. Key factors include: (1) dose-dependent reductions in metformin absorption in human PK studies using berberine-standardized goldenseal; (2) human inhibition of CYP2D6, CYP2C9, and CYP3A4 by pure berberine affecting co-medications; (3) overlapping gastrointestinal intolerance; and (4) low methodological quality plus integrity concerns in several clinical trials.

### 2. Pharmacokinetic Interaction Mechanisms
- **Cation transporters (OCT1/OCT2/MATE1):** Metformin bypasses CYP metabolism and relies on saturable organic cation transporters for intestinal absorption and renal secretion. In transfected MDCK cells and rats (`PMID 30428337`), pure berberine inhibited rOCT1 (IC50 18.8 µM), rOCT2 (1.02 µM), and rMATE1 (10.7 µM), lowering metformin `Cmax`, `AUC0-4h`, and urinary/biliary excretion while raising renal tissue levels. Reciprocally, metformin reduced berberine transport via rOCT1/rOCT2/rMATE1 (not MDR1/P-gp) and raised liver/kidney concentrations.
- **Human PK studies (botanical-matrix caveat):** Both human metformin PK trials tested **goldenseal extract standardized to berberine** (not pure berberine, so other alkaloids may contribute):
  - Healthy adults (`n = 16`, `PMID 33174626`): metformin `AUC0-inf` fell 23% (GMR 0.77, 90% CI 0.71–0.83), with unchanged renal clearance and half-life.
  - Adults with T2DM on metformin 500–2,550 mg/day (`NCT05081583`, `PMID 39943692`): aggregate AUC GMR was 0.93 (90% CI 0.86–1.01), within the 0.80–1.25 no-effect range, yet AUC dropped **dose-dependently**: ~20% (500–750 mg), ~14% (1,000–1,500 mg), and ~0% (2,000–2,550 mg), with unchanged renal clearance and half-life—pointing to saturable intestinal absorption competition. Exploratory HbA1c fell from 6.8% to 6.5%.
- **Human CYP450 inhibition (polypharmacy risk):** In a randomized crossover study (`PMID 21870106`), repeated oral berberine (300 mg t.i.d. × 2 weeks) inhibited **CYP2D6** (9-fold urinary dextromethorphan/dextrorphan rise), **CYP2C9** (2-fold losartan/E-3174 rise), and **CYP3A4** (midazolam `AUC0-∞` +40%, clearance −27%), with no significant effect on CYP2C19 or CYP1A2. Although metformin is unaffected, co-prescribed metabolic/cardiovascular drugs may be impacted.

### 3. Human Clinical Efficacy & Evidence Integrity
- **T2DM trials & meta-analyses:** In a 3-month pilot (`PMID 18442638`), berberine matched metformin (0.5 g t.i.d., `n = 36` newly diagnosed) and reduced HbA1c (8.1% → 7.3%, `P < 0.001`) and HOMA-IR (−44.7%) when added in 48 poorly controlled adults; 34.5% (`n = 20`) had transient GI adverse effects, with no hepatic or renal injury reported. A 14-RCT meta-analysis (`n = 1,068`, `PMID 23118793`) noted better glycemic control in combination arms but generally low trial quality. A 2026 model-based meta-analysis (28 trials, `n = 2,669`, `PMID 43068098`) estimated berberine's 90-day FBG reduction at 77.76% of metformin's (0.793 vs 1.02 mmol/L; baseline FBG 7 mmol/L, BMI 26 kg/m²). Multi-ingredient add-ons (berberine + hesperidin + chromium picolinate; `PMID 34371883`) cannot isolate berberine's contribution.
- **PCOS/PMOS integrity alerts:** A 2026 PRISMA integrity reappraisal (`PMID 42836929`) rated all 4 eligible RCTs (`n = 452`) at high risk of compromised integrity and excluded them from synthesis. A Cureus berberine/myo-inositol/metformin RCT was retracted in Nov 2026 (`PMID 42974326`), and a 6-month cohort (`n = 148`, `PMID 42941281`) showed no significant baseline-adjusted between-group differences on principal metabolic outcomes.

### 4. Clinical Safety & Discussion Points
Any consideration of berberine alongside prescription metformin belongs strictly with a **physician or pharmacist** (never self-directed dosing changes):
- Weigh unstandardized OTC berberine products against guideline-backed adjunctive therapies.
- Monitor for altered metformin exposure (low/moderate doses) versus additive glucose lowering with other hypoglycemics.
- Review cumulative GI tolerance, routine monitoring (HbA1c, renal function, long-term vitamin B12 status), and co-medications metabolized by CYP2D6, CYP2C9, or CYP3A4.

```json
{
  "id": "berberine_plus_metformin",
  "pair_a": "Berberine",
  "pair_b": "Metformin",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Berbérine + Metformine",
  "name_en": "Berberine + Metformin",
  "subtitle_fr": "Effets glycémiques additifs mais interaction de transport intestinal, inhibition CYP et qualité de preuve inégale",
  "subtitle_en": "Additive glycemic effects offset by intestinal transport PK interaction, CYP inhibition, and uneven trial quality",
  "verdict_fr": "Prudence modérée (niveau 2/4). Bien que la berbérine et la metformine partagent des effets hypoglycémiants additifs dans de petites études cliniques, leur association non encadrée comporte une interaction pharmacocinétique dose-dépendante sur l'absorption de la metformine (observée avec des extraits d'hydraste standardisés en berbérine), une inhibition humaine marquée des CYP2D6, CYP2C9 et CYP3A4 pouvant affecter les co-médications, ainsi qu'un chevauchement d'effets gastro-intestinaux. Le niveau de preuve reste globalement limité et entaché d'alertes d'intégrité en SOPK/PMOS. À réserver exclusivement à une discussion préalable avec un médecin ou un pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4). Although berberine and metformin show overlapping glucose-lowering effects in small clinical studies, unsupervised co-use carries a dose-dependent pharmacokinetic reduction in metformin absorption (observed with berberine-standardized goldenseal extracts), clinically relevant inhibition of human CYP2D6, CYP2C9, and CYP3A4 affecting co-medications, and additive gastrointestinal intolerance. Overall clinical evidence remains limited, with notable research integrity concerns in PCOS/PMOS trials. Any consideration alongside prescription metformin belongs strictly in a discussion with a physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, la metformine n'est pas métabolisée par les CYP mais dépend de transporteurs saturables (OCT1, OCT2, MATE1/2-K) pour son absorption intestinale et son élimination rénale. En modèles cellulaires et chez le rat (PMID 30428337), la berbérine inhibe OCT1, OCT2 et MATE1 (IC50 : 18,8 ; 1,02 et 10,7 µM), réduit la Cmax/AUC et l'excrétion de la metformine et augmente sa concentration rénale. Chez l'humain, l'absence de modification de demi-vie ou de clairance rénale avec un extrait standardisé en berbérine (PMID 33174626, 39943692) pointe surtout vers une compétition sur l'absorption intestinale. Par ailleurs, la berbérine inhibe CYP2D6, CYP2C9 et CYP3A4 chez l'humain (PMID 21870106), sans impact direct sur la clairance de la metformine mais à risque pour les traitements associés. En pharmacodynamie, les deux molécules exercent des effets insulino-sensibilisateurs et digestifs convergents.",
  "mechanism_en": "Pharmacokinetically, metformin bypasses CYP metabolism and relies on saturable cation transporters (OCT1, OCT2, MATE1/2-K) for intestinal uptake and renal clearance. In transfected MDCK cells and rats (PMID 30428337), pure berberine inhibits OCT1, OCT2, and MATE1 (IC50: 18.8, 1.02, and 10.7 µM), lowering metformin Cmax, AUC, and excretion while raising renal tissue levels. In humans, unchanged metformin half-life and renal clearance with berberine-standardized goldenseal (PMID 33174626, 39943692) indicate a predominantly saturable intestinal absorption interaction. Separately, repeated oral berberine inhibits human CYP2D6, CYP2C9, and CYP3A4 (PMID 21870106)—irrelevant to metformin clearance itself, yet clinically important for co-administered drugs. Pharmacodynamically, both agents converge on insulin sensitivity, glucose lowering, and gastrointestinal motility/tolerance.",
  "clinical_evidence_fr": "Dans un essai pilote DT2 (PMID 18442638), la berbérine a réduit l'HbA1c comme la metformine et, en ajout chez 48 patients mal équilibrés, l'a abaissée de 8,1 % à 7,3 % (34,5 % d'effets digestifs transitoires). Une méta-analyse de 14 ECR (n = 1 068 ; PMID 23118793) note un gain glycémique en co-intervention mais une faible qualité méthodologique ; une méta-analyse modélisée (28 essais, n = 2 669 ; PMID 43068098) situe la berbérine à 77,8 % de l'effet de la metformine à 90 jours. En PK humaine (hydraste standardisé en berbérine), l'AUC de la metformine a chuté de 23 % chez 16 volontaires sains (GMR 0,77 ; PMID 33174626) ; chez des DT2 (NCT05081583 ; PMID 39943692), la GMR globale valait 0,93 (IC90 % 0,86–1,01), avec −20 % (500–750 mg) et −14 % (1 000–1 500 mg). En SOPK/PMOS, les 4 ECR éligibles (n = 452) présentent un haut risque d'intégrité (PMID 42836929).",
  "clinical_evidence_en": "In a pilot T2DM trial (PMID 18442638), berberine lowered HbA1c comparably to metformin, and adding berberine in 48 poorly controlled patients lowered HbA1c (8.1% to 7.3%) alongside 34.5% transient GI adverse effects. A meta-analysis of 14 RCTs (n = 1,068; PMID 23118793) noted better glycemic control with add-on use but generally low methodological quality; a 28-trial model-based meta-analysis (n = 2,669; PMID 43068098) estimated berberine's 90-day efficacy at 77.8% of metformin. In human PK studies using berberine-standardized goldenseal extract, metformin AUC0-inf fell 23% in 16 healthy adults (GMR 0.77; PMID 33174626); in T2DM adults (NCT05081583; PMID 39943692), aggregate GMR was 0.93 (90% CI 0.86–1.01), yet AUC fell ~20% (500–750 mg) and ~14% (1,000–1,500 mg). In PMOS/PCOS, an integrity appraisal (PMID 42836929) excluded all 4 RCTs (n = 452) due to high integrity risk.",
  "guidance_fr": "La metformine étant un médicament sur prescription, ne commencez, n'arrêtez ni ne modifiez jamais un traitement ou un complément à base de berbérine sans en discuter au préalable avec votre médecin ou votre pharmacien. En consultation, il est pertinent d'aborder l'intérêt clinique réel par rapport aux options validées, le risque de baisse imprévue d'absorption de la metformine aux doses faibles à modérées, la tolérance digestive cumulative, la surveillance biologique habituelle (HbA1c, fonction rénale, vitamine B12 sous metformine au long cours) ainsi que l'ensemble des autres traitements pris (risque d'inhibition CYP2D6/CYP2C9/CYP3A4 par la berbérine). Une vigilance particulière s'applique en cas de thérapies hypoglycémiantes associées ou de produits botaniques non standardisés.",
  "guidance_en": "Because metformin is a prescription medication, do not start, stop, or adjust either metformin or berberine supplements without first consulting a physician or pharmacist. A clinical review should address whether any adjunctive supplement is appropriate compared with guideline-backed options, the possibility of altered metformin exposure (especially at low-to-moderate doses), overlapping gastrointestinal side effects, routine monitoring (HbA1c, renal function, and long-term metformin-associated vitamin B12 status), and the full medication list given berberine's human CYP2D6, CYP2C9, and CYP3A4 inhibition. Extra caution is warranted alongside other glucose-lowering prescriptions and unstandardized botanical products.",
  "pmids": [
    "39943692",
    "33174626",
    "21870106",
    "30428337",
    "18442638",
    "23118793",
    "43068098",
    "42836929"
  ],
  "refs": [
    {
      "label": "Nguyen et al., Clin Transl Sci 2025 (NCT05081583) — Goldenseal–metformin PK in T2DM",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39943692/"
    },
    {
      "label": "Nguyen et al., Clin Pharmacol Ther 2021 — Transporter & CYP3A probe cocktail study",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33174626/"
    },
    {
      "label": "Eur J Clin Pharmacol 2012 (PMID 21870106) — Repeated berberine inhibits CYP2D6/2C9/3A4",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21870106/"
    },
    {
      "label": "Shi et al., Eur J Pharm Sci 2019 — Preclinical OCT1/OCT2/MATE1 berberine–metformin PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30428337/"
    },
    {
      "label": "Yin et al., Metabolism 2008 — Pilot T2DM trial of berberine (efficacy & GI events)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18442638/"
    },
    {
      "label": "Perera et al., Adv Ther 2026 — Integrity reappraisal of berberine trials in PMOS/PCOS",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42836929/"
    }
  ]
}
```