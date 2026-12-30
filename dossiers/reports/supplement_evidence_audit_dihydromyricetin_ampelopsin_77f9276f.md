<!-- task_key=supplement_evidence_audit:dihydromyricetin_ampelopsin | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Dihydromyricetin (Ampelopsin / DHM)

**Verdict: TIER_3 (Emerging / Limited Human Evidence)** | **Category:** `inflammation` | **LiverTox:** Score **E** (NBK594407, PMID 37643278)

## 1. Human Clinical Evidence

DHM (ampelopsin) is the main dihydroflavonol of *Ampelopsis grossedentata* (vine tea) and also occurs in *Hovenia dulcis*. Despite OTC claims for hangover recovery, liver support, and healthy aging, peer-reviewed human evidence rests on a few small, short-term metabolic/hepatic RCTs:

| Study (PMID) | Design & n | Regimen & Duration | Key Outcomes | Limitations |
| :--- | :--- | :--- | :--- | :--- |
| Chen 2015 (`26032587`, *Pharmacol Res*) | DB-RCT, n=60 NAFLD | DHM 600 mg/d (2×150 mg BID) vs placebo, 3 mo | Lower ALT, AST, GGT, glucose, LDL-C, ApoB, HOMA-IR, TNF-α, CK-18, FGF-21; higher adiponectin | Single-center, small n, surrogate markers only |
| Ran 2019 (`30089792`, *Eur J Clin Nutr*) | DB-RCT, n=80 T2DM (70 completed) | 10 g/d *A. grossedentata* (970 mg DHM) vs DHM-depleted control, 1 mo | Lower fasting glucose, glycated albumin, cystatin C, RBP-4 (p<0.05); lipids unchanged | 4-week duration, whole-plant matrix, 10 dropouts |
| Michailidou 2026 (`41612982`, *Ann Gastroenterol*) | DB-RCT, n=55 MASLD (9 withdrawals) | DHM 300 mg/d + vit C/E + choline vs placebo, 12 mo | ALT/GGT normalization 35% vs 5% (P=0.028); lower stiffness (LSM), HbA1c, glucose, TC/LDL | Multi-ingredient confounders; attrition (2 vs 7) |
| Wang 2025 (`40416369`, *Front Nutr*) | Bayesian NMA, 54 RCTs (n=3,132 NAFLD) | 13 dietary polyphenols incl. DHM | Effective for LDL-C reduction (SUCRA 73.22%) | Flags small DHM RCTs, low bioavailability, safety gaps |
| Skinner 2026 (`42514290`, *Nutrients*) | SR, alcohol conditions (22 studies) | 8 in vitro, 17 in vivo, 2 clinical (*H. dulcis*) | Preclinical hepatoprotection; clinical hangover relief only with *H. dulcis* extracts | Zero RCTs of isolated DHM in alcohol/ALD |

**Pre-fetched literature notes:** `36803186` (*Rev Recent Clin Trials*, 2023) listed DHM/ampelopsin among search terms in an anticancer-cardiotoxicity meta-analysis rather than establishing isolated DHM RCT efficacy; `36878051` (*Biomed Pharmacother*, 2023) reviews preclinical SIRT1 modulation in Alzheimer's models and calls for clinical trials.

**Aging & registry status:** No human RCT tests DHM for lifespan, healthspan, cognition, epigenetic clocks, or sarcopenia. On ClinicalTrials.gov, `NCT05623501` (Phase 1 ALD, n=12) and `NCT03606694` (Phase 2 T2DM, n=24) remain `UNKNOWN`.

## 2. Oral Bioavailability & Pharmacokinetics

- **Low systemic exposure (rat PK):** LC-MS/MS dosing (IV 2 mg/kg vs oral 20 mg/kg) measured **4.02%** absolute oral bioavailability, Cmax 21.63 ± 3.62 ng/mL, Tmax ~2.67 h, t1/2 3.70 ± 0.99 h, and MRT 5.98 h (`27951743`). Robust human oral PK trials for isolated DHM are absent.
- **Intestinal efflux:** Human Caco-2 cells show poor passive diffusion, pH-dependent uptake (higher at pH 6.0 vs 8.0), and active efflux via **MRP2** and **BCRP** (`29969512`).
- **Gut microbiota:** Fecal microflora degrade DHM via reduction and dehydroxylation; pseudo-germ-free rats show significantly higher Cmax (`29660761`).

## 3. Regulatory Limits, LiverTox & Drug Interactions

- **EFSA / EU Novel Food & NIH ODS:** No EFSA or NIH Tolerable Upper Intake Level (UL) or ADI exists, and NIH ODS has no DHM monograph. Under Regulation (EU) 2015/2283, concentrated or isolated extracts lacking pre-May-1997 EU consumption history require Novel Food evaluation.
- **LiverTox (NBK594407, PMID `37643278`):** **Likelihood Score E** (unlikely cause of clinically apparent liver injury; no linked enzyme elevations or jaundice). Short-term trials (1–12 mo, 300–970 mg/d) report no hepatotoxicity signal; safety >12 months and in pregnancy/lactation is unestablished.
- **CYP450 / DDI profile:** In human liver microsomes (`28614988`), DHM inhibited **CYP3A4** (IC50 14.75 µM, Ki 6.06 µM; non-competitive and time-dependent), **CYP2D6** (IC50 22.69 µM, Ki 10.52 µM; competitive), and **CYP2E1** (IC50 25.74 µM, Ki 9.24 µM; competitive), sparing CYP1A2, 2A6, 2C8, 2C9, and 2C19. A 2024 in vitro study (`39344282`) found minimal inhibition of CYP2C9, 2C19, and 3A4 by ampelopsin and its 4'-O-sulfate. Given low unconjugated plasma exposure, clinical DDIs remain unproven, yet caution is prudent with narrow-therapeutic-index CYP3A4/2D6 drugs and GABAergic/CNS agents.

## 4. Conclusion

`TIER_3` reflects promising surrogate hepatometabolic RCT signals and a reassuring LiverTox E score tempered by small/short or confounded trials, ~4% oral bioavailability, absent human PK/ULs, no aging or isolated-DHM alcohol RCTs, and in vitro CYP3A4/2D6/2E1 inhibition.

```json
{
  "id": "dihydromyricetin_ampelopsin",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Dihydromyricétine (Ampélopsine / DHM)",
  "name_en": "Dihydromyricetin (Ampelopsin / DHM)",
  "subtitle_fr": "Flavonoïde d'Ampelopsis grossedentata : petits essais hépatométaboliques prometteurs, biodisponibilité faible et preuves vieillissement/alcool insuffisantes.",
  "subtitle_en": "Flavonoid from Ampelopsis grossedentata: small hepatometabolic RCTs show promise, yet oral bioavailability is poor and aging/alcohol human trials remain lacking.",
  "verdict_fr": "Preuves émergentes mais limitées (Tier 3) : deux petits essais randomisés contrôlés (NAFLD n=60, DT2 n=80) et un essai combiné MASLD (n=55) rapportent des améliorations de biomarqueurs hépatiques, glycémiques et inflammatoires (ALT, AST, GGT, HOMA-IR, LDL-C, TNF-α). Cependant, aucun essai clinique majeur ne démontre de bénéfice sur des critères durs, le vieillissement ou la longévité humaine. Les allégations « gueule de bois » reposent surtout sur des extraits d'Hovenia dulcis ou des modèles précliniques, sans RCT sur la DHM isolée. La biodisponibilité orale très basse (~4 % chez le rat) et l'absence de pharmacocinétique humaine robuste freinent encore la recommandation systématique.",
  "verdict_en": "Emerging, limited evidence (Tier 3): two small double-blind RCTs (NAFLD n=60, T2DM n=80) and one combination MASLD trial (n=55) show improvements in hepatic, glycemic, and inflammatory biomarkers (ALT, AST, GGT, HOMA-IR, LDL-C, TNF-α). However, no large trials prove benefits on hard clinical endpoints, aging, or human longevity. Popular hangover and alcohol-liver claims rely largely on preclinical data or Hovenia dulcis extracts rather than isolated DHM RCTs. Poor oral bioavailability (~4% in rats) and scarce human pharmacokinetic data prevent strong routine endorsement.",
  "profile_fr": "La dihydromyricétine (DHM, ampélopsine) est un flavonoïde dihydroflavonol majeur du thé de vigne (Ampelopsis grossedentata) et présent dans Hovenia dulcis. Sur le plan mécanistique (préclinique), elle active AMPK/SIRT1 et Nrf2, freine NF-κB/NLRP3 et la lipogenèse (SREBP-1c), et module positivement les récepteurs GABA-A. En clinique humaine, son intérêt documenté porte surtout sur la stéatose hépatique métabolique (NAFLD/MASLD), la résistance à l'insuline et l'inflammation chronique de bas grade. Les données humaines sur la cognition, le muscle, la longévité ou le sevrage alcoolique restent absentes ou indirectes.",
  "profile_en": "Dihydromyricetin (DHM, ampelopsin) is the predominant dihydroflavonol flavonoid in Chinese vine tea (Ampelopsis grossedentata) and occurs in Hovenia dulcis. Preclinically, it activates AMPK/SIRT1 and Nrf2 signaling, suppresses NF-κB/NLRP3 and de novo lipogenesis (SREBP-1c), and modulates GABA-A receptors. Current human clinical interest centers on metabolic steatotic liver disease (NAFLD/MASLD), insulin resistance, and low-grade metabolic inflammation. Direct human evidence for cognitive aging, muscle function, longevity, or alcohol use disorder remains absent or indirect.",
  "dose_form_fr": "Posologies étudiées dans les essais cliniques : 600 mg/j de DHM (2 × 150 mg, 2 fois/j) pendant 3 mois dans la NAFLD (PMID 26032587) ; 10 g/j d'extrait d'A. grossedentata apportant 970 mg/j de DHM pendant 1 mois dans le DT2 (PMID 30089792) ; 300 mg/j de DHM combinée aux vitamines C/E et choline pendant 12 mois dans la MASLD (PMID 41612982). Aucune dose optimale standardisée ni limite supérieure (UL) n'est fixée par l'EFSA ou le NIH. En UE, le statut Novel Food dépend de l'historique de consommation pré-1997 de l'extrait précis (Catalogue UE). Les formulations avancées (cyclodextrines, liposomes) restent essentiellement précliniques.",
  "dose_form_en": "Doses used in human RCTs include 600 mg/day isolated DHM (two 150 mg capsules BID) for 3 months in NAFLD (PMID 26032587), 10 g/day A. grossedentata providing 970 mg/day DHM for 1 month in T2DM (PMID 30089792), and 300 mg/day DHM plus vitamins C/E and choline for 12 months in MASLD (PMID 41612982). No standardized optimal dose or tolerable upper intake level (UL) is established by EFSA or NIH. In the EU, Novel Food authorization depends on pre-May-1997 consumption history of the specific botanical extract. Cyclodextrin and liposomal forms remain mainly preclinical.",
  "safety_fr": "Profil de tolérance à court terme globalement favorable : selon la base NIH LiverTox (NBK594407, PMID 37643278), la DHM obtient un score de vraisemblance E (cause improbable d'atteinte hépatique cliniquement apparente ; aucune élévation enzymatique ni hépatite ictérique documentée). Les essais courts (1 à 12 mois, 300–970 mg/j) n'ont pas signalé de toxicité majeure. Précautions : absence de données de sécurité à long terme (>12 mois), grossesse/allaitement, ni d'UL EFSA/NIH. Interactions potentielles in vitro avec CYP3A4, CYP2D6 et CYP2E1 (prudence avec statines, immunosuppresseurs, antidépresseurs, médicaments à marge thérapeutique étroite et sédatifs/GABAergiques).",
  "safety_en": "Short-term tolerability appears favorable: per NIH LiverTox (NBK594407, PMID 37643278), DHM carries a Likelihood Score of E (unlikely cause of clinically apparent liver injury; no linked enzyme elevations or jaundice). Trials spanning 1–12 months (300–970 mg/day) reported no major hepatotoxicity signals. Caveats include no long-term (>12-month) safety trials, no pregnancy/lactation data, and no EFSA/NIH UL. In vitro CYP3A4, CYP2D6, and CYP2E1 inhibition warrants caution alongside narrow-therapeutic-index drugs, CYP3A4/2D6 substrates (e.g., certain statins or antidepressants), and CNS/GABAergic agents.",
  "human_evidence_fr": "Chen et al. 2015 (PMID 26032587, RCT double aveugle, n=60 NAFLD, 600 mg/j × 3 mois) : baisses significatives d'ALT, AST, GGT, glycémie, LDL-C, ApoB, HOMA-IR, TNF-α, CK-18 et FGF-21, hausse de l'adiponectine. Ran et al. 2019 (PMID 30089792, RCT, n=80 DT2, 70 analysés, 1 mois) : A. grossedentata (970 mg/j DHM) vs plante déplétée en DHM abaisse la glycémie à jeun, l'albumine glyquée, la cystatine C et la RBP-4 (lipides inchangés). Michailidou et al. 2026 (PMID 41612982, RCT MASLD, n=55, 12 mois) : DHM 300 mg/j + vitamines C/E + choline améliore la normalisation ALT/GGT (35 % vs 5 %, p=0,028) et l'élastométrie (facteurs confondants). Méta-analyse réseau 2025 (PMID 40416369, 54 RCT, n=3 132) : DHM efficace sur le LDL-C (SUCRA 73,2 %). Revue systématique alcool 2026 (PMID 42514290) : 2 essais cliniques seulement, tous sur Hovenia dulcis, aucun sur la DHM isolée.",
  "human_evidence_en": "Chen et al. 2015 (PMID 26032587, double-blind RCT, n=60 NAFLD, 600 mg/day × 3 mo) showed significant reductions in ALT, AST, GGT, fasting glucose, LDL-C, ApoB, HOMA-IR, TNF-α, CK-18, and FGF-21, plus higher adiponectin. Ran et al. 2019 (PMID 30089792, RCT, n=80 T2DM, 70 completers, 1 mo) comparing A. grossedentata (970 mg/day DHM) vs DHM-depleted control lowered fasting glucose, glycated albumin, cystatin C, and RBP-4 (lipids unchanged). Michailidou et al. 2026 (PMID 41612982, MASLD RCT, n=55, 12 mo) found DHM 300 mg/day + vitamins C/E + choline raised ALT/GGT normalization (35% vs 5%, P=0.028) and improved stiffness (confounded). A 2025 network meta-analysis (PMID 40416369, 54 RCTs, n=3,132) noted LDL-C reduction (SUCRA 73.2%). A 2026 alcohol systematic review (PMID 42514290) found only 2 Hovenia dulcis trials, none with isolated DHM.",
  "pk_liver_fr": "Biodisponibilité orale très limitée : chez le rat (LC-MS/MS, PMID 27951743), la biodisponibilité absolue n'est que de 4,02 % (IV 2 mg/kg vs oral 20 mg/kg ; Cmax 21,63 ng/mL, Tmax ~2,67 h, demi-vie 3,70 h). Sur cellules intestinales humaines Caco-2 (PMID 29969512), l'absorption passive est faible, pH-dépendante (meilleure à pH 6,0) et freinée par les transporteurs d'efflux MRP2 et BCRP. Le microbiote colique dégrade la DHM par réduction et déshydroxylation (PMID 29660761). Dans les microsomes hépatiques humains (PMID 28614988), la DHM inhibe CYP3A4 (IC50 14,75 µM, Ki 6,06 µM, temps-dépendante), CYP2D6 (IC50 22,69 µM, Ki 10,52 µM) et CYP2E1 (IC50 25,74 µM, Ki 9,24 µM) ; CYP1A2, 2A6, 2C8, 2C9 et 2C19 sont épargnés. Toutefois, un essai in vitro récent (PMID 39344282) note peu d'inhibition directe sur CYP2C9/2C19/3A4. Score LiverTox : E (aucune hépatotoxicité clinique).",
  "pk_liver_en": "Oral bioavailability is severely restricted: in rats (LC-MS/MS, PMID 27951743), absolute bioavailability is 4.02% (IV 2 mg/kg vs oral 20 mg/kg; Cmax 21.63 ng/mL, Tmax ~2.67 h, t1/2 3.70 h). In human intestinal Caco-2 monolayers (PMID 29969512), passive permeability is poor, pH-dependent (higher at pH 6.0), and constrained by MRP2 and BCRP efflux. Gut microbiota metabolize DHM via reduction and dehydroxylation (PMID 29660761). In human liver microsomes (PMID 28614988), DHM inhibited CYP3A4 (IC50 14.75 µM, Ki 6.06 µM, non-competitive plus time-dependent), CYP2D6 (IC50 22.69 µM, Ki 10.52 µM), and CYP2E1 (IC50 25.74 µM, Ki 9.24 µM), sparing CYP1A2, 2A6, 2C8, 2C9, and 2C19. A later 2024 in vitro study (PMID 39344282) found minimal CYP2C9/2C19/3A4 inhibition for ampelopsin and its 4'-O-sulfate, leaving clinical DDI relevance uncertain. LiverTox score: E (non-hepatotoxic).",
  "pmids": [
    "26032587",
    "30089792",
    "41612982",
    "40416369",
    "42514290",
    "27951743",
    "29969512",
    "28614988"
  ],
  "refs": [
    {
      "label": "Chen et al. 2015 — RCT NAFLD (PMID 26032587)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26032587/"
    },
    {
      "label": "Ran et al. 2019 — RCT T2DM (PMID 30089792)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30089792/"
    },
    {
      "label": "Michailidou et al. 2026 — RCT MASLD (PMID 41612982)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41612982/"
    },
    {
      "label": "Wang et al. 2025 — NMA NAFLD (PMID 40416369)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40416369/"
    },
    {
      "label": "Skinner et al. 2026 — SR Alcohol/DHM (PMID 42514290)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42514290/"
    },
    {
      "label": "NIH LiverTox — Dihydromyricetin (NBK594407)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK594407/"
    }
  ]
}
```