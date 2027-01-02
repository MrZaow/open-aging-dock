<!-- task_key=supplement_evidence_audit:casein_tripeptide_met_lys_pro_mkp | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Casein Tripeptide Met-Lys-Pro (MKP)

**Verdict: TIER_3 (Preliminary / Limited Human Evidence) — Category: `cardio`**

## 1. Identity & Mechanism
Met-Lys-Pro (MKP) is an αS2-casein-derived bioactive tripeptide identified in enzymatically hydrolyzed bovine lactic casein (**CH-3**, Morinaga Milk Industry Co., Ltd.). Though representing only **0.053% (w/w)** of CH-3, MKP accounts for **33%** of its angiotensin I-converting enzyme (ACE) inhibitory activity (`IC50` = **0.12 µg/mL / 0.3 µM**, PMID 23993549; **0.43 µM**, PMID 25442576). Preclinical models also investigate cerebral blood flow, neuroinflammation, and Aβ40/Aβ42 modulation (PMIDs 28158298, 35964178).

## 2. Human Clinical Trials & Evidence Quality
No independent (non-manufacturer) human RCTs and no systematic reviews or meta-analyses dedicated to MKP exist in PubMed. All indexed trials were funded and co-authored by **Morinaga Milk Industry Co., Ltd.** in Japanese cohorts:

- **Blood pressure RCT — Sato et al., *Nutrients* 2024 (PMID 39275290, UMIN000052102):** 12-week (+2-wk washout), randomized, double-blind, placebo-controlled trial testing **100 µg/day MKP** (casein hydrolysate) vs dextrin in healthy adults (20–74 yr) with SBP 120–139 and/or DBP 80–89 mmHg. Power calculation required **n = 174** (200 planned), yet only **121** were randomized (61 MKP, 60 placebo); **5** dropped out and **18** were excluded for compliance/lifestyle/medication/measurement issues, leaving a **Per-Protocol Set (PPS, n = 98: 50 MKP, 48 placebo)** for primary efficacy. At Week 12 (ANCOVA, ls mean ± SE), SBP was **123.0 ± 1.4 vs 128.1 ± 1.4 mmHg** (Δ −7.6 ± 10.2 vs −2.7 ± 10.3; p < 0.05) and DBP **77.4 ± 0.9 vs 80.1 ± 0.9 mmHg** (Δ −4.0 ± 6.7 vs −1.1 ± 6.2; p < 0.05). Mild/transient AEs did not differ (65.0% vs 59.3%, p > 0.1). No blood chemistry/hepatic panels or 24-h ABPM were reported. An earlier non-PubMed RCT cited therein (*Jpn Pharmacol Ther* 2018;46:529–537) lowered SBP without significant DBP separation vs placebo.
- **Cognitive RCT — Yuda et al., *Clin Interv Aging* 2020 (PMID 32546992, UMIN000032833):** 24-week exploratory RCT in **268** non-demented adults (mean age 68.3 yr; 134/arm) receiving **200 µg/day MKP** (4 tablets × 50 µg in 0.25 g casein hydrolysate each) vs dextrin. The **primary outcome (ADAS-cog total) was NULL** (4.08 → 3.18 vs 4.10 → 3.43; P = 0.302, d = 0.12), as were MoCA-J (P = 0.417) and HDS-R (P = 0.885). Only 1 of 11 subscales (**Orientation**: 0.10 → 0.05 vs 0.13 → 0.15; P = 0.022, d = 0.30) reached nominal significance without stated multiplicity adjustment. AEs were balanced and unrelated.
- **High-dose safety RCT — Yuda et al., *Food Sci Nutr* 2021 (PMID 33598151, UMIN000038963):** 30 healthy adults (15/arm), **1,000 µg/day MKP in 5.0 g casein hydrolysate** for 4 weeks (+2-wk follow-up). AST, ALT, ALP, γ-GT, total bilirubin, BUN, creatinine, and K+ stayed within reference ranges with no related AEs. DBP transiently dipped at Week 4 (68.5 ± 7.2 vs 74.7 ± 6.5 mmHg, p < 0.05), returning to 70.8 ± 9.2 at Week 6.

## 3. Oral Bioavailability & First-Pass Metabolism
**Zero human pharmacokinetic studies (Cmax, AUC, t½, oral %F) exist.** In vitro (PMID 39160040), intact MKP crosses Caco-2 and hiSIEC monolayers with low apparent permeability (`Papp` = 0.57 ± 0.14 × 10⁻⁷ and 1.03 ± 0.44 × 10⁻⁷ cm/s); co-administered casein hydrolysate peptides protect MKP from peptidases and boost intact transport vs synthetic MKP alone. In SHRs (PMID 25442576), oral `14C-MKP` entered plasma intact and lowered SBP. Clearance occurs via brush-border and plasma peptidases rather than hepatic CYP450 pathways.

## 4. EFSA/NIH Limits, LiverTox & Interactions
- **EFSA / NIH ULs:** No Tolerable Upper Intake Level (UL), ADI, NOAEL, or EFSA authorized health claim exists for isolated MKP.
- **LiverTox (NBK547852):** No monograph or DILI report exists for casein or MKP (unlike rare idiosyncratic liver injury with prescription ACE inhibitors); however, n = 15/arm × 4 wk cannot exclude rare idiosyncratic injury.
- **Interactions / contraindications:** Theoretical **additive hypotension** (and hyperkalemia/renal caution) with prescription ACE inhibitors, ARBs, or antihypertensives. Low CYP450 liability. Contraindicated in bovine milk/casein allergy.

## 5. Verdict Rationale
MKP merits **TIER_3** (not TIER_2) because all human efficacy trials share a single commercial sponsor (Morinaga), lack independent replication, meta-analysis, or 24-h ABPM, rely on an underpowered PPS analysis for BP (PMID 39275290), missed the cognitive primary endpoint (PMID 32546992), and lack human PK data.

```json
{
  "id": "casein_tripeptide_met_lys_pro_mkp",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Tripeptide de caséine Met-Lys-Pro (MKP)",
  "name_en": "Casein Tripeptide Met-Lys-Pro (MKP)",
  "subtitle_fr": "Tripeptide laitier inhibiteur de l'ECA : signal tensionnel préliminaire, essai cognitif primaire négatif, zéro réplication indépendante.",
  "subtitle_en": "Dairy ACE-inhibitory tripeptide: preliminary blood-pressure signal, null primary cognitive RCT, and zero independent replication.",
  "verdict_fr": "TIER 3 — Preuves humaines préliminaires. Un seul essai randomisé indexé PubMed sur la tension artérielle (100 µg/j, 12 semaines, n=98 en PPS) montre une baisse d'environ 5/3 mmHg, mais il est sous-dimensionné et entièrement financé par le fabricant (Morinaga). L'essai cognitif à 24 semaines (n=268) a échoué sur son critère principal (ADAS-cog total, P=0,302). Aucune donnée pharmacocinétique humaine ni méta-analyse n'existe. Tolérance courte favorable jusqu'à 1 000 µg/j.",
  "verdict_en": "TIER 3 — Preliminary human evidence. One PubMed-indexed blood pressure RCT (100 µg/day, 12 weeks, PPS n=98) shows ~5/3 mmHg reductions, but is underpowered and wholly manufacturer-funded (Morinaga). The 24-week cognitive RCT (n=268) missed its primary endpoint (ADAS-cog total, P=0.302). Human pharmacokinetic data and meta-analyses are absent. Short-term safety is favorable up to 1,000 µg/day.",
  "profile_fr": "Le Met-Lys-Pro (MKP) est un tripeptide bioactif issu de la caséine bovine αS2 présent dans l'hydrolysat enzymatique CH-3 (Morinaga). Bien qu'il ne représente que 0,053 % de CH-3, il explique 33 % de son inhibition de l'enzyme de conversion de l'angiotensine (ECA ; IC50 = 0,3 à 0,43 µM). Les modèles précliniques suggèrent aussi une amélioration de la perfusion cérébrale et une baisse des marqueurs inflammatoires et amyloïdes.",
  "profile_en": "Met-Lys-Pro (MKP) is an αS2-casein-derived bioactive tripeptide found in the CH-3 enzymatic hydrolysate (Morinaga). Although comprising only 0.053% of CH-3, it accounts for 33% of its angiotensin-converting enzyme (ACE) inhibitory activity (IC50 = 0.3–0.43 µM). Preclinical models also explore improved cerebral perfusion and reduced neuroinflammatory and amyloid markers.",
  "dose_form_fr": "Les essais cliniques utilisent des poudres ou comprimés d'hydrolysat de caséine standardisés en MKP : 100 µg/j pendant 12 semaines pour la tension artérielle (PMID 39275290) et 200 µg/j (4 × 50 µg dans 1,0 g d'hydrolysat total) pendant 24 semaines pour la cognition (PMID 32546992). La matrice d'hydrolysat protège le tripeptide face aux peptidases digestives mieux que le MKP synthétique isolé (PMID 39160040). Aucun apport optimal indépendant n'est établi.",
  "dose_form_en": "Clinical trials use casein hydrolysate powders or tablets standardized for MKP: 100 µg/day for 12 weeks for blood pressure (PMID 39275290) and 200 µg/day (4 × 50 µg in 1.0 g total hydrolysate) for 24 weeks for cognition (PMID 32546992). The hydrolysate matrix shields MKP from digestive peptidases better than isolated synthetic MKP (PMID 39160040). No independent optimal dose is established.",
  "safety_fr": "Aucune limite supérieure (UL/ADI) EFSA ou NIH n'existe pour le MKP isolé, et il ne figure pas dans LiverTox (NBK547852). À 1 000 µg/j (dans 5,0 g d'hydrolysat) pendant 4 semaines (n=30), AST, ALT, ALP, γ-GT, bilirubine, urée, créatinine et potassium sont restés normaux, sans effet indésirable imputable (PMID 33598151), mais cet effectif court ne peut exclure une hépatotoxicité idiosyncrasique rare. Risque d'hypotension additive avec inhibiteurs de l'ECA, ARA2 ou antihypertenseurs. Contre-indiqué en cas d'allergie au lait/caséine.",
  "safety_en": "No EFSA or NIH tolerable upper intake level (UL/ADI) exists for isolated MKP, and it has no LiverTox (NBK547852) entry. At 1,000 µg/day (in 5.0 g hydrolysate) for 4 weeks (n=30), AST, ALT, ALP, γ-GT, bilirubin, BUN, creatinine, and potassium stayed within normal ranges with no related AEs (PMID 33598151), though this small short trial cannot rule out rare idiosyncratic injury. Potential additive hypotension with ACE inhibitors, ARBs, or antihypertensives. Avoid in bovine milk/casein allergy.",
  "human_evidence_fr": "Aucune méta-analyse ni essai indépendant : 100 % des RCT PubMed sont financés et co-signés par Morinaga au Japon. Tension artérielle (PMID 39275290, n=121 randomisés, cible 174, analyse PPS n=98) : à 12 semaines sous 100 µg/j, PAS 123,0 vs 128,1 mmHg (Δ −7,6 vs −2,7) et PAD 77,4 vs 80,1 mmHg (Δ −4,0 vs −1,1 ; p<0,05), sans MAPA 24 h ni bilan hépatique. Cognition (PMID 32546992, n=268, 200 µg/j, 24 semaines) : critère principal ADAS-cog total négatif (P=0,302 ; d=0,12), MoCA-J (P=0,417) et HDS-R (P=0,885) négatifs ; seule la sous-échelle Orientation atteint P=0,022 en analyse exploratoire non corrigée.",
  "human_evidence_en": "Zero meta-analyses or independent trials: all PubMed RCTs are funded and co-authored by Morinaga in Japanese cohorts. Blood pressure (PMID 39275290, n=121 randomized vs 174 planned, PPS n=98): 12 weeks of 100 µg/day lowered SBP (123.0 vs 128.1 mmHg; Δ −7.6 vs −2.7) and DBP (77.4 vs 80.1 mmHg; Δ −4.0 vs −1.1; p<0.05), without 24-h ABPM or liver labs. Cognition (PMID 32546992, n=268, 200 µg/day, 24 wk): null primary ADAS-cog total (P=0.302; d=0.12), MoCA-J (P=0.417), and HDS-R (P=0.885); only the Orientation subscale reached unadjusted exploratory P=0.022.",
  "pk_liver_fr": "Aucune étude pharmacocinétique humaine (Cmax, AUC, demi-vie, biodisponibilité orale) n'est publiée. In vitro (PMID 39160040), le MKP intact traverse Caco-2 et hiSIEC avec une perméabilité apparente faible (Papp = 0,57 et 1,03 × 10⁻⁷ cm/s), nettement accrue en matrice d'hydrolysat de caséine. Chez le rat SHR (PMID 25442576), le 14C-MKP oral passe intact dans le plasma. Clairance attendue via peptidases intestinales et plasmatiques, sans métabolisme CYP450 hépatique ni signal d'hépatotoxicité documenté.",
  "pk_liver_en": "No human pharmacokinetic study (Cmax, AUC, half-life, oral bioavailability) exists. In vitro (PMID 39160040), intact MKP crosses Caco-2 and hiSIEC monolayers with low apparent permeability (Papp = 0.57 and 1.03 × 10⁻⁷ cm/s), significantly enhanced by the casein hydrolysate matrix. In SHRs (PMID 25442576), oral 14C-MKP reaches plasma intact. Clearance occurs primarily via gut and plasma peptidases rather than hepatic CYP450 enzymes, with no hepatotoxicity signal reported.",
  "pmids": [
    "39275290",
    "32546992",
    "33598151",
    "39160040",
    "25442576",
    "23993549",
    "35964178",
    "28158298"
  ],
  "refs": [
    {
      "label": "Sato et al., Nutrients 2024 — MKP Blood Pressure RCT (PMID 39275290)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39275290/"
    },
    {
      "label": "Yuda et al., Clin Interv Aging 2020 — MKP Cognition RCT (PMID 32546992)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32546992/"
    },
    {
      "label": "Yuda et al., Food Sci Nutr 2021 — High-Dose Safety RCT (PMID 33598151)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33598151/"
    },
    {
      "label": "Yago et al., Food Res Int 2024 — Intestinal Transport (PMID 39160040)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39160040/"
    },
    {
      "label": "Yamada et al., Food Chem 2015 — ACE & Rat PK (PMID 25442576)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25442576/"
    },
    {
      "label": "NCBI LiverTox Database (NBK547852)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```