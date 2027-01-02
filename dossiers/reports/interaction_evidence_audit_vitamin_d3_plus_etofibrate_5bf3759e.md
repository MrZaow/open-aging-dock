<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_etofibrate | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Etofibrate

**Verdict:** `NEUTRAL` | **Severity:** `1 / 4` (mild/benign, no established clinical interaction) | **Pair Type:** OTC × Rx

### 1. Compound Identity & Regulatory Context
- **Vitamin D3 (cholecalciferol):** Fat-soluble prohormone activated sequentially via CYP2R1/CYP27A1 and CYP27B1 to 1,25(OH)2D3, and deactivated by multiple enzymes including CYP24A1 and CYP3A4 (PMID 31867158).
- **Etofibrate:** Legacy prescription hybrid prodrug — the ethylene glycol diester of **clofibric acid** (PPARα agonist/fibrate) and **nicotinic acid** (niacin), PubChem CID 65777 (`C18H18ClNO5`, MW 363.8). Plasma hydrolases gradually release both moieties, lowering LDL-C and Lp(a) more than controlled-release niacin alone in type IIb dyslipidemia (PMID 11175492). Etofibrate is distinct from **etofylline clofibrate** (Duolip forte) and is no longer widely marketed.

### 2. Pharmacokinetic Assessment (CYP / UGT / Absorption)
- **Direct pair data:** Live PubMed search for `etofibrate` + `vitamin D` / `cholecalciferol` returned **0 records**.
- **Metabolic clearance:** Clofibric acid undergoes hepatic acyl **glucuronidation (UGTs)** with large interindividual variability (PMID 3120730) and renal excretion, rather than major CYP3A4 clearance. Active 1,25(OH)2D3 can transcriptionally induce CYP3A4 via VDR/RXRα (PMID 31867158), but no evidence indicates physiological vitamin D3 alters clofibric or nicotinic acid exposure.
- **Absorption / Chelation:** Unlike bile acid sequestrants (cholestyramine), fibrates and niacin do not bind fat-soluble vitamins in the gut or impair vitamin D3 absorption.

### 3. Pharmacodynamic & Class-Level Clinical Evidence
- **Fenofibrate add-on RCT (n=60, 3 mo, PMID 22431864):** Mixed dyslipidemia patients randomized to rosuvastatin 40 mg, rosuvastatin 10 mg + micronized fenofibrate 200 mg, or rosuvastatin 10 mg + omega-3 2 g had comparable 25(OH)D increases (+53%, +64%, +61%), showing no adverse fibrate effect on 25(OH)D.
- **ER-niacin & fenofibrate RCT analysis (n=44, 3 mo, PMID 27418762):** On baseline statins, neither add-on ER-niacin/laropiprant (-14.8%, NS) nor fenofibrate 200 mg (+13.0%, NS) significantly changed serum 25(OH)D.
- **Older fibrate metabolite study (n=29, 6 mo, PMID 8269466):** Non-randomized study of **etofylline clofibrate** (Duolip forte 500 mg/d, n=10; distinct from etofibrate) and **fenofibrate** (300 mg/d, n=19). Both rose 1,25(OH)2D3; only fenofibrate lowered 25(OH)D.
- **Vitamin D status & fibrate pleiotropy (n=61 women, 6 mo, PMID 33098674):** Observational study reporting insulin sensitivity, uric acid, and hsCRP improvements under fenofibrate only in vitamin D-supplemented or replete women (weaker HDL-C/TG changes in untreated insufficiency). Hypothesis-generating only, not proof of synergy with etofibrate.
- **PPARα–FGF23 axis (preclinical, PMID 32189072):** In UMR106 rat osteoblast-like cells, PPARα agonists (fenofibrate, WY-14643) down-regulated FGF23 via AMPK/SOCE, suggesting a plausible mechanism for modest 1,25(OH)2D3 shifts — unconfirmed clinically with etofibrate.

### 4. Safety & Physician/Pharmacist Discussion Framing
- **No proven additive organ toxicity** (bleeding, serotonin, QT, or electrolyte risks) at standard vitamin D3 intakes.
- **Renal & muscle monitoring (Rx safety):** Clofibric acid accumulates in renal impairment (fibrate myopathy risk), and reduced renal function increases hypercalcemia risk with excessive vitamin D3.
- **Hepatic/metabolic background:** Nicotinic acid may occasionally elevate transaminases, glucose, or uric acid, independent of physiological vitamin D3 repletion.
- **Clinical framing:** Discuss any vitamin D3 supplementation, target 25(OH)D testing, and local etofibrate regulatory status strictly with the prescribing physician or pharmacist; avoid unprescribed megadoses. No dose separation is required based on current evidence.

### 5. Verified PubMed References
- `11175492` (Braz J Med Biol Res, 2001) — Etofibrate vs CR-niacin RCT
- `3120730` (Biochem Pharmacol, 1987) — Clofibric acid UGT glucuronidation
- `8269466` (Cas Lek Cesk, 1993) — Fibrates & vitamin D metabolism
- `22431864` (J Cardiovasc Pharmacol Ther, 2012) — Rosuvastatin + fenofibrate & 25(OH)D
- `27418762` (Hippokratia, 2015) — ER-niacin/fenofibrate & 25(OH)D
- `33098674` (Clin Exp Pharmacol Physiol, 2021) — Vitamin D status & fenofibrate
- `32189072` (Pflugers Arch, 2020) — PPARα regulation of FGF23
- `31867158` (Acta Pharm Sin B, 2019) — VDR regulation of CYP3A

```json
{
  "id": "vitamin_d3_plus_etofibrate",
  "pair_a": "Vitamin D3",
  "pair_b": "Etofibrate",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Étofibrate",
  "name_en": "Vitamin D3 + Etofibrate",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; données indirectes rassurantes issues des fibrates et de la niacine.",
  "subtitle_en": "No direct clinical interaction demonstrated; reassuring indirect evidence from fibrates and niacin.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'a été documentée chez l'humain entre la vitamine D3 (cholécalciférol) et l'étofibrate. L'étofibrate est un ancien hypolipémiant hybride (diester d'acide clofibrique et d'acide nicotinique). Les études disponibles sur les fibrates et la niacine ne montrent ni chélation ni malabsorption de la vitamine D3, et les essais randomisés ne révèlent pas de perturbation significative de la 25(OH)D. Classification NEUTRE (sévérité 1/4), sous réserve d'une validation médicale compte tenu du statut sur ordonnance de l'étofibrate et du manque d'essais dédiés à cette paire exacte.",
  "verdict_en": "No clinically significant pharmacokinetic or pharmacodynamic interaction has been documented in humans between vitamin D3 (cholecalciferol) and etofibrate. Etofibrate is a legacy hybrid lipid-lowering prodrug (ethylene glycol diester of clofibric acid and nicotinic acid). Available evidence from fibrates and niacin shows neither chelation nor vitamin D3 malabsorption, and randomized trials show no significant disruption of serum 25(OH)D. Rated NEUTRAL (severity 1/4), pending physician or pharmacist review given etofibrate's prescription status and the absence of trials testing this exact pair.",
  "mechanism_fr": "Après absorption, l'étofibrate est hydrolysé par les estérases plasmatiques en acide clofibrique (agoniste PPARα) et en acide nicotinique (niacine). L'acide clofibrique est surtout éliminé par glucuronoconjugaison hépatique (UGT) et excrétion rénale, sans dépendance majeure au CYP3A4 ni séquestration intestinale des vitamines liposolubles (contrairement à la cholestyramine). La vitamine D3 est activée via CYP2R1/CYP27A1 puis CYP27B1, et catabolisée surtout par CYP24A1 et accessoirement par CYP3A4 ; la forme active 1,25(OH)2D3 peut induire l'expression de CYP3A4 via le récepteur VDR/RXRα (PMID 31867158), un croisement théorique sans impact clinique établi pour l'étofibrate. Des données précliniques montrent par ailleurs que les agonistes PPARα abaissent FGF23 via AMPK/SOCE (PMID 32189072), mécanisme pouvant théoriquement favoriser la synthèse de 1,25(OH)2D3.",
  "mechanism_en": "After administration, etofibrate is hydrolyzed by plasma esterases into clofibric acid (a PPARα agonist) and nicotinic acid (niacin). Clofibric acid is cleared primarily via hepatic UGT glucuronidation and renal excretion rather than major CYP3A4 metabolism, and neither moiety sequesters fat-soluble vitamins in the gut (unlike bile acid sequestrants such as cholestyramine). Vitamin D3 is activated by CYP2R1/CYP27A1 and CYP27B1 and catabolized mainly by CYP24A1 and secondarily by CYP3A4; active 1,25(OH)2D3 can transcriptionally induce CYP3A4 via VDR/RXRα (PMID 31867158), a theoretical crosstalk with no proven clinical effect on etofibrate. Preclinical work also shows PPARα agonists suppress FGF23 via AMPK/SOCE (PMID 32189072), a plausible pathway for slightly higher 1,25(OH)2D3 synthesis.",
  "clinical_evidence_fr": "La recherche PubMed directe « etofibrate + vitamine D / cholécalciférol » retourne 0 étude. Les données proviennent des classes apparentées. Un essai randomisé (n=60, PMID 22431864) a montré des hausses comparables de 25(OH)D sous rosuvastatine seule (+53 %) ou associée au fénofibrate 200 mg (+64 %). Une analyse randomisée (n=44, PMID 27418762) sous statine n'a trouvé aucune variation significative de la 25(OH)D après ajout de niacine à libération prolongée/laropiprant (-14,8 %, NS) ou de fénofibrate (+13 %, NS). Une étude non randomisée ancienne (n=29, PMID 8269466) a rapporté une hausse de 1,25(OH)2D3 sous étofylline clofibrate (molécule distincte de l'étofibrate) et sous fénofibrate, avec baisse de 25(OH)D uniquement sous fénofibrate. Une étude observationnelle (n=61 femmes, PMID 33098674) suggère que les effets cardiométaboliques du fénofibrate seraient plus marqués chez les patientes non carencées en vitamine D.",
  "clinical_evidence_en": "A direct PubMed search for etofibrate plus vitamin D/cholecalciferol returns 0 studies; evidence is extrapolated from related drug classes. In a 3-month randomized trial (n=60, PMID 22431864), adding micronized fenofibrate 200 mg to rosuvastatin yielded a similar 25(OH)D increase (+64%) as rosuvastatin 40 mg alone (+53%). In a prespecified randomized analysis (n=44 on baseline statins, PMID 27418762), neither add-on ER-niacin/laropiprant (-14.8%, NS) nor fenofibrate (+13%, NS) significantly altered 25(OH)D. An older non-randomized study (n=29, PMID 8269466) noted higher 1,25(OH)2D3 with etofylline clofibrate (distinct from etofibrate) and fenofibrate, with lower 25(OH)D only under fenofibrate. An observational study (n=61 women, PMID 33098674) linked adequate or supplemented vitamin D status to stronger pleiotropic cardiometabolic responses to fenofibrate.",
  "guidance_fr": "Discussion préalable recommandée avec le médecin prescripteur ou le pharmacien avant d'associer tout complément de vitamine D3 à un traitement par étofibrate (aucun ajustement posologique personnel ne doit être décidé seul). Aucun espacement de prise spécifique n'est justifié sur la base des données actuelles, la vitamine D3 étant mieux absorbée au cours d'un repas contenant des lipides. En pratique de suivi médical, vérifier si nécessaire le bilan rénal (l'acide clofibrique s'accumule en insuffisance rénale, situation augmentant aussi le risque d'hypercalcémie sous fortes doses de vitamine D3), le bilan hépatique et tout symptôme musculaire inhabituel liés au traitement par étofibrate. Éviter les mégadoses non prescrites de vitamine D3. Vérifier également si l'étofibrate est toujours commercialisé dans votre pays.",
  "guidance_en": "Discuss with the prescribing physician or pharmacist before combining any vitamin D3 supplement with etofibrate (never self-adjust prescription therapy or doses). Based on current evidence, no specific dosing separation is required, and vitamin D3 is best taken with a fat-containing meal for optimal absorption. During routine medical follow-up, clinicians typically monitor renal function (clofibric acid accumulates in renal impairment, which also heightens hypercalcemia risk with excessive vitamin D3), liver enzymes, and any unexplained muscle pain associated with etofibrate itself. Avoid unprescribed megadoses of vitamin D3. Because etofibrate is a legacy agent withdrawn or unavailable in many regions, confirm local regulatory status and current therapy options with your physician.",
  "pmids": [
    "11175492",
    "3120730",
    "8269466",
    "22431864",
    "27418762",
    "33098674",
    "32189072",
    "31867158"
  ],
  "refs": [
    {
      "label": "PMID 11175492 — Etofibrate vs CR-niacin RCT (Braz J Med Biol Res 2001)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11175492/"
    },
    {
      "label": "PMID 33098674 — Vitamin D status & fenofibrate (Clin Exp Pharmacol Physiol 2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33098674/"
    },
    {
      "label": "PMID 27418762 — ER-niacin/fenofibrate & 25(OH)D (Hippokratia 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27418762/"
    },
    {
      "label": "PMID 22431864 — Rosuvastatin + fenofibrate & 25(OH)D RCT (2012)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22431864/"
    },
    {
      "label": "PMID 8269466 — Fibrates & vitamin D metabolism (Cas Lek Cesk 1993)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8269466/"
    },
    {
      "label": "PubChem CID 65777 — Etofibrate compound summary",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/65777"
    }
  ]
}
```