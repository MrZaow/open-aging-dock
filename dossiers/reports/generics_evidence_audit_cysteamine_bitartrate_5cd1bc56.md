<!-- task_key=generics_evidence_audit:cysteamine_bitartrate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Cysteamine Bitartrate — Off-Patent Rx Longevity Audit

> **Scope:** Rx-only (`rx: true`), **doctor-discussion summary ONLY**. Synthesizes published human trials and FDA labeling; **no** personal dosing or self-medication advice.

## Verdict: **TIER_3** (Insufficient evidence outside cystinosis)

Cysteamine bitartrate is life-extending **only in nephropathic cystinosis**, depleting lysosomal cystine via a cysteine–cysteamine mixed disulfide exported independently of cystinosin. Outside cystinosis, there are **zero RCTs in healthy aging or longevity**, landmark off-label RCTs missed primary endpoints, preclinical models show a narrow window without *C. elegans* lifespan extension, and toxicities are notable.

## 1. Human Clinical Trial Evidence

- **Cystinosis (approved — PMID 22554716):** Crossover RCT (n = 43); DR (RP103) q12h was noninferior to IR (Cystagon) q6h for WBC cystine (LS peak 0.62 vs 0.54 nmol ½-cystine/mg protein; 95.8% CI 0–0.16) at 82% of daily IR dose, with 3× more GI adverse events.
- **Pediatric NAFLD/MASLD — CyNCh (NCT01529268, PMID 27569726):** Double-masked RCT (n = 169, 52 wk); observed regimen 300/375/450 mg DR twice daily by weight vs placebo. **Primary negative:** NAS −2 without worsening fibrosis (missing biopsies as nonresponders: 17 DR, 6 placebo) 28% vs 22% (RR 1.3, p = 0.34). Secondary: ALT (−53 vs −8 U/L, p = 0.02), AST (−31 vs −4, p = 0.008), lobular inflammation (36% vs 21%, p = 0.03). Post hoc ≤65 kg: 50% vs 13% (p = 0.005).
- **Pediatric MASLD NMA (PMID 41361375, 2025):** 26 RCTs (n = 1,503); DR cysteamine ranked highest for lowering ALT, AST, and fibrosis score; vitamins D and E gave the most consistent overall benefits.
- **Huntington's Disease (PMID 28436572, 2017):** RCT (n = 96 early-stage, 18 mo); observed regimen 1,200 mg/day DR vs placebo. **Primary negative:** UHDRS Total Motor Score diff −1.5 ± 1.71 (p = 0.385); well tolerated, efficacy unproven.
- **CF Exacerbations (NCT03000348, PMID 33370348, 2020):** Exploratory 14-day RCT (n = 89 randomized, 78 completed; 5 regimens vs placebo + aminoglycoside care). No sputum bacterial load effect; 450 mg twice daily showed exploratory CRISS (+9.85, p = 0.05), leukocyte (−2.46 × 10⁹/L, p = 0.041), and CRP (p = 0.049) signals.

## 2. Preclinical Geroscience & Narrow Window

In mitochondrial RC models (PMID 30668749, 2019), micromolar cysteamine improved membrane potential and oxidative stress in *C. elegans* `gas-1(fc21)` (**no lifespan extension**), protected human FBXL4 fibroblasts (10–100 μM) and zebrafish via aspartate flux rather than total glutathione; millimolar doses caused H2O2 toxicity.

## 3. PK & Off-Patent Status

- **Status & labeling:** IR cysteamine bitartrate (Cystagon reference salt) is off-patent; DR enteric-coated (Procysbi) adds complexity/cost. Approved adult orphan labeling: 2.0 g/day IR q6h (max 1.95 g/m²/day) or DR q12h.
- **PK (DailyMed):** IR t1/2 ~90 min (Tmax ~73 min, Vd/F 198 L, Cl/F 1.4 L/min) vs DR t1/2 ~253 min (Tmax ~188 min, Vd/F 382 L, Cl/F 1.2 L/min); ~52% albumin-bound. No inhibition of CYP1A2, 2A6, 2B6, 2C8, 2C9, 2C19, 2D6, 2E1, or 3A4. Orange juice, water, and omeprazole 20 mg met 80–125% bioequivalence (n = 32, PMID 29411268).
- **Organ impairment:** Hepatic impairment not formally studied for Procysbi (closer monitoring advised). Single-dose 600 mg PK showed comparable exposure across mild-to-severe renal impairment.

## 4. Contraindications, Safety & Monitoring

- **Contraindication:** Serious hypersensitivity (including anaphylaxis) to **cysteamine** or **penicillamine**.
- **Risks:** GI ulcers/bleeding; **fibrosing colonopathy** / colonic strictures with DR capsules (4 FAERS cases, onset 12–31 mo; stop DR permanently if confirmed, PMID 38462547); Ehlers-Danlos-like skin/bone lesions (high doses); severe rashes (TEN/erythema multiforme); CNS events (seizures, lethargy, encephalopathy); benign intracranial hypertension/papilledema; leukopenia; elevated ALP; sulfur halitosis/odor. Rat teratogen (0.2–0.7× human dose); breastfeeding not recommended.
- **Monitoring:** CBC with differential, LFTs (ALP, ALT, AST), eGFR/creatinine, electrolytes (esp. K⁺), eye exams, GI symptoms (lipids/HbA1c in metabolic research). WBC cystine is cystinosis-only.

## Bottom Line

Current human evidence does **not** support off-label longevity use (Tier 3); investigation belongs strictly in supervised disease-specific trials.

```json
{
  "id": "cysteamine_bitartrate",
  "tier": 3,
  "category": "cells",
  "rx": true,
  "name_fr": "Bitartrate de cystéamine",
  "name_en": "Cysteamine Bitartrate",
  "subtitle_fr": "Aminothiol lysosomal (cystinose) — évaluation gérontoscience hors AMM",
  "subtitle_en": "Lysosomal aminothiol (cystinosis) — off-label geroscience audit",
  "verdict_fr": "Tier 3 (preuves insuffisantes hors cystinose) : aucun essai de longévité humaine, critères principaux négatifs dans la NAFLD pédiatrique (CyNCh) et Huntington, fenêtre étroite et toxicités notables.",
  "verdict_en": "Tier 3 (insufficient evidence outside cystinosis): zero human longevity trials, missed primary endpoints in pediatric NAFLD (CyNCh) and Huntington's disease, narrow window, and notable toxicities.",
  "profile_fr": "Le bitartrate de cystéamine est un aminothiol sur ordonnance (IR générique de référence Cystagon ; DR à libération retardée Procysbi) approuvé uniquement dans la cystinose néphropathique. Il forme un disulfure mixte cystéine-cystéamine exporté hors des lysosomes via PQLC2. En préclinique (modèles mitochondriaux C. elegans, poisson-zèbre et fibroblastes FBXL4), des doses micromolaires normalisent des voies métaboliques et le flux d'aspartate sans augmenter le glutathion total ni prolonger la durée de vie de C. elegans, tandis que le millimolaire induit du H2O2 toxique.",
  "profile_en": "Cysteamine bitartrate is a prescription aminothiol (reference IR Cystagon; enteric-coated DR Procysbi) approved strictly for nephropathic cystinosis. It forms a cysteine-cysteamine mixed disulfide exported from lysosomes via PQLC2. In preclinical respiratory-chain models (C. elegans, zebrafish, human FBXL4 fibroblasts), micromolar exposure normalized metabolic pathways and aspartate flux without raising total glutathione or extending C. elegans lifespan, whereas millimolar exposure caused H2O2-driven toxicity.",
  "dose_form_fr": "Résumé strictement informatif pour discussion médicale (aucun conseil de posologie personnelle). Formes orales Rx : gélules à libération immédiate (IR, historiques/génériques hors brevet) et gélules ou granules gastro-résistants (DR). Schémas observés en essais et étiquetage orphelin : dans la cystinose adulte approuvée, 2,0 g/jour en 4 prises IR (q6h ; max 1,95 g/m²/j) ou équivalent DR q12h (~82 % de la dose IR en croisé) ; CyNCh (NAFLD pédiatrique) : 300–450 mg DR 2×/j selon le poids pendant 52 sem. ; Huntington : 1 200 mg/j DR pendant 18 mois ; mucoviscidose (exacerbation) : 450 mg 2×/j pendant 14 j.",
  "dose_form_en": "Informational summary for physician discussion ONLY (no personal dosing advice). Oral Rx forms: immediate-release capsules (IR, off-patent reference salt) and enteric-coated delayed-release capsules/granules (DR). Observed trial and approved orphan regimens: adult cystinosis labeling uses 2.0 g/day IR divided q6h (max 1.95 g/m²/day) or DR q12h (~82% of IR daily dose in crossover); CyNCh (pediatric NAFLD) tested 300–450 mg DR twice daily by weight for 52 wk; Huntington's tested 1,200 mg/day DR for 18 mo; CF exacerbations tested 450 mg twice daily for 14 days.",
  "safety_fr": "Contre-indication absolue : hypersensibilité grave (anaphylaxie) à la cystéamine ou à la pénicillamine. Risques majeurs (notices FDA) : ulcères et hémorragies digestives ; colopathie fibrosante / sténoses coliques rapportées avec la forme DR (4 cas FAERS, délai 12–31 mois, arrêt définitif du DR si confirmée) ; syndrome pseudo-Ehlers-Danlos (lésions cutanées/osseuses à fortes doses) ; éruptions graves (NET/érythème polymorphe) ; signes SNC (convulsions, léthargie, encéphalopathie) ; HTIC bénigne/œdème papillaire ; leucopénie, élévation des phosphatases alcalines ; halitose/odeur soufrée sévère. Tératogène chez le rat (0,2–0,7× dose humaine) ; allaitement déconseillé. Suivi : NFS, bilan hépatique (PAL, ALAT, ASAT), créatinine/DFGe, électrolytes, examen ophtalmologique ; glycémie/HbA1c/lipides si contexte métabolique hors AMM ; cystine leucocytaire (cystinose uniquement).",
  "safety_en": "Contraindication: serious hypersensitivity (including anaphylaxis) to cysteamine or penicillamine. Key FDA-labeled risks: GI ulceration/bleeding; fibrosing colonopathy/colonic strictures with DR capsules (4 FAERS cases, onset 12–31 mo; permanently stop DR if confirmed); Ehlers-Danlos-like skin/bone lesions (high dose); severe rashes (TEN/erythema multiforme); CNS events (seizures, lethargy, encephalopathy); benign intracranial hypertension/papilledema; leukopenia and elevated alkaline phosphatase; severe sulfur halitosis/odor. Teratogenic in rats (0.2–0.7× human maintenance dose); breastfeeding not recommended. Monitoring: CBC, LFTs (ALP, ALT, AST), eGFR/creatinine, electrolytes, eye exams; lipids/HbA1c if metabolic context; WBC cystine (cystinosis only).",
  "human_evidence_fr": "Aucun ECR chez l'adulte sain sur le vieillissement ou la longévité. Dans la cystinose (n=43, essai croisé), le DR q12h est non inférieur à l'IR q6h sur la cystine leucocytaire (0,62 vs 0,54 nmol ½-cystine/mg prot.) avec 3× plus d'effets GI dans ce croisé. Hors AMM, CyNCh (NCT01529268, n=169 enfants, 52 sem.) a manqué son critère histologique principal (NAS −2 sans aggravation de fibrose : 28 % vs 22 %, p=0,34), mais a réduit ALAT (−53 vs −8 U/L, p=0,02), ASAT (−31 vs −4, p=0,008) et l'inflammation lobulaire (36 % vs 21 %, p=0,03) ; une méta-analyse 2025 (26 ECR, n=1 503) la classe 1re sur transaminases/fibrose pédiatriques. Dans Huntington (n=96, 18 mois), critère moteur principal négatif (p=0,385). Dans la mucoviscidose (NCT03000348, n=89, 14 j), signal exploratoire à 450 mg 2×/j (CRISS, leucocytes, CRP).",
  "human_evidence_en": "Zero RCTs in healthy aging adults or longevity endpoints. In cystinosis (n=43 crossover), DR q12h was noninferior to IR q6h for WBC cystine (0.62 vs 0.54 nmol ½-cystine/mg protein) with 3-fold more GI adverse events. Off-label, CyNCh (NCT01529268, n=169 children, 52 wk) missed its primary histologic endpoint (NAS drop ≥2 without fibrosis worsening: 28% vs 22%, p=0.34) despite lowering ALT (−53 vs −8 U/L, p=0.02), AST (−31 vs −4, p=0.008), and lobular inflammation (36% vs 21%, p=0.03); a 2025 NMA (26 RCTs, n=1,503) ranked CBDR highest for transaminases and fibrosis score. In Huntington's (n=96, 18 mo), motor endpoint was negative (p=0.385). In CF exacerbations (NCT03000348, n=89, 14 d), 450 mg twice daily showed exploratory CRISS, leukocyte, and CRP signals.",
  "pk_liver_fr": "Demi-vie d'élimination courte : ~90 min (IR, Tmax ~73 min, Vd/F 198 L, Cl/F 1,4 L/min) vs ~253 min (DR, Tmax ~188 min, Vd/F 382 L, Cl/F 1,2 L/min). Liaison aux protéines plasmatiques : ~52 % (albumine). Selon la notice FDA, la cystéamine n'inhibe pas les CYP1A2, 2A6, 2B6, 2C8, 2C9, 2C19, 2D6, 2E1 ni 3A4 (faible risque d'interaction CYP). Insuffisance hépatique : non étudiée formellement dans le dossier Procysbi (surveillance rapprochée de la cystine leucocytaire recommandée). Insuffisance rénale (600 mg dose unique) : exposition comparable de légère à sévère. Étude de phase 1 (n=32) : AUC et Cmax bioéquivalentes (80–125 %) avec jus d'orange, eau ou oméprazole 20 mg.",
  "pk_liver_en": "Short elimination half-life: ~90 min (IR, Tmax ~73 min, Vd/F 198 L, Cl/F 1.4 L/min) vs ~253 min (DR, Tmax ~188 min, Vd/F 382 L, Cl/F 1.2 L/min). Plasma protein binding is ~52% (albumin). Per FDA labeling, cysteamine does not inhibit CYP1A2, 2A6, 2B6, 2C8, 2C9, 2C19, 2D6, 2E1, or 3A4 (low CYP-mediated interaction risk). Hepatic impairment has not been formally studied for Procysbi (closer WBC cystine monitoring advised). Renal impairment (single 600 mg dose): exposure broadly comparable across mild-to-severe stages. Phase 1 study (n=32): AUC and Cmax met 80–125% bioequivalence with orange juice, water, or omeprazole 20 mg.",
  "pmids": [
    "27569726",
    "28436572",
    "33370348",
    "22554716",
    "41361375",
    "38462547",
    "29411268",
    "30668749"
  ],
  "refs": [
    {
      "label": "DailyMed — Procysbi (cysteamine bitartrate DR) Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d3a3ec28-f746-463a-bb92-3bc8826db09e"
    },
    {
      "label": "DailyMed — Cystagon (cysteamine bitartrate IR) Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f495b76d-96c6-48e5-8fa3-30a4336628eb"
    },
    {
      "label": "PubMed 27569726 — CyNCh RCT (Gastroenterology 2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27569726/"
    },
    {
      "label": "PubMed 28436572 — Huntington's Disease RCT (Mov Disord 2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28436572/"
    },
    {
      "label": "PubMed 33370348 — CF Exacerbation RCT (PLoS One 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33370348/"
    },
    {
      "label": "PubMed 38462547 — Fibrosing Colonopathy FAERS (Pediatr Nephrol 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38462547/"
    }
  ]
}
```