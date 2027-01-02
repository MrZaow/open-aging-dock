<!-- task_key=supplement_evidence_audit:tremella_fuciformis_beta_glucan_extract | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Tremella fuciformis Beta-Glucan Extract

## 1. Verdict — TIER_3 (Preliminary)
*Tremella fuciformis* (snow mushroom) has **no PubMed meta-analyses or systematic reviews** and only **two small, unreplicated monotherapy RCTs**, plus one confounded multi-ingredient trial. Its strongest placebo-compared signal involves **subjective memory and executive function** (PMID 29319408), supporting category `brain`. Cardiometabolic evidence relies on a statistically fragile beverage RCT (PMID 38439104), and oral skin-aging claims lack human RCTs (PMID 36757441). Tolerability appears benign (no LiverTox entry), though pesticide contamination warrants third-party testing (PMID 32429748).

## 2. Chemistry & Label Mismatch
OTC products often market "beta-glucan extract," yet canonical cereal β-(1→3)/(1→4)- or yeast/fungal β-(1→3)/(1→6)-D-glucans are **not** the dominant fraction of *T. fuciformis*. Native *Tremella* polysaccharides (TFP) are chiefly **ultra-high-MW acidic mannopyranose heteropolysaccharides** (~2,238 kDa; PMID 39353518). Purified glucans occur as minor or selectively extracted fractions: deep eutectic solvent (DES; choline chloride–lactic acid) extraction reached 33.09 ± 1.52% yield (+77.6% vs hot water), isolating a low-MW α-(1→4)/β-(1→6) glucan (TFPS-1; PMID 42354174). Routine assays can conflate acidic heteropolysaccharides with true β-glucans, obscuring OTC dose equivalence.

## 3. Human Clinical Evidence
- **Cognition (Monotherapy DB-RCT, PMID 29319408):** Ban et al. (2018) randomized 75 adults with subjective cognitive impairment (SCI) for 8 weeks to *T. fuciformis* extract 600 mg/day (n=30), 1,200 mg/day (n=30), or placebo (n=15). Active arms outperformed placebo on subjective memory complaints (primary), short-term memory, and executive functions; exploratory VBM showed group×visit gray-matter interactions (left precuneus, right supramarginal, middle frontal, and postcentral gyri; corrected p<0.05). Limits: small single-center sample, 8-week duration, unequal arms, no replication.
- **Cognition (Blended DB-RCT, PMID 37836504):** Lin et al. (2023) tested fish roe + snow fungus + yeast (n=64, 8 wk), finding faster response times, better memory cards, and lower anxiety/fatigue vs placebo. Co-ingredients preclude *Tremella*-specific attribution.
- **Prediabetes (DB-RCT, PMID 38439104):** Gitsomboon et al. (2024) randomized 56 overweight/obese prediabetic adults (28/arm, zero dropouts) for 12 weeks to 180 mL/day *T. fuciformis* beverage (reported as 6.4 g β-glucan) or 10% monk fruit placebo. **Key flaw:** endpoints were analyzed via **within-group paired t-tests only** (no between-group delta/ANCOVA). HbA1c shifted 6.03% to 5.96% (p=0.047, d=0.39) vs placebo 5.96% to 5.95% (p=0.891) — baseline imbalance (p=0.064) converging to identical endpoints, consistent with **regression to the mean** (note also baseline SD mismatch: 0.26% abstract vs 0.16% Tables 1–2). Waist circumference moved 95.20 to 93.46 cm (p=0.022, d=0.45) vs placebo 97.89 to 98.54 cm (p=0.395). Weight, BMI, waist/hip ratio, HOMA-IR, HDL, LDL, and triglycerides were null.
- **Skin & Gut (Preclinical Only):** A 2023 dermatology review (PMID 36757441) states cutaneous anti-aging/photoprotection findings remain limited to in vitro and animal models. Murine DSS colitis protection by TFPS-1 (mucus, barrier genes, ↓pro-inflammatory cytokines, ↑IL-10; PMID 42354174) lacks human trials.

## 4. Pharmacokinetics & First-Pass Metabolism
No human plasma PK trials (Cmax, AUC, t1/2, or hepatic first-pass metabolism) exist. Simulated digestion leaves TFP unaltered (MW, composition, FT-IR), confirming resistance to upper-GI enzymes (PMID 35651042). During 48 h in vitro human fecal fermentation, TFP expands *Phascolarctobacterium*, *Bacteroides*, and *Lachnoclostridium*, elevating SCFAs (acetic, propionic, n-butyric, n-valeric acids). Degrading 2,238 kDa TFP to 3 kDa amplified antioxidant/immune effects and SCFAs in mice (PMID 39353518).

## 5. Regulatory Limits, LiverTox & Safety
- **EFSA / NIH / FDA:** No EFSA or NIH UL is established. EU Novel Food Catalogue treats whole *T. fuciformis* Berk. fruiting bodies as traditional pre-1997 foods, whereas isolated novel derivatives (e.g., *Tremella*-derived chondroitin sulfate) are Novel Foods. No standalone FDA GRAS notice covers all concentrated extracts.
- **LiverTox & AEs:** Not listed in NIH LiverTox (NBK547852). AEs matched placebo in Ban et al. (40.4% high, 35.1% low vs 41.4% placebo; PMID 29319408) with zero AEs in Gitsomboon et al. (PMID 38439104), though neither published liver transaminase panels.
- **Contaminants & Interactions:** Of 91 Fujian samples screened for 44 pesticides, **65.9% held ≥1 residue** (chronic %ADI 0.53–1.49%, but acute carbofuran/methamidophos risks flagged; PMID 32429748). No human CYP450/drug-interaction studies exist; apply theoretical caution with antidiabetic or antithrombotic drugs.

```json
{
  "id": "tremella_fuciformis_beta_glucan_extract",
  "tier": 3,
  "category": "brain",
  "name_fr": "Extrait de bêta-glucanes de Tremella fuciformis",
  "name_en": "Tremella fuciformis Beta-Glucan Extract",
  "subtitle_fr": "Polysaccharides de trémelle : signal cognitif préliminaire, fragilité métabolique et absence d'ECR cutanés.",
  "subtitle_en": "Snow mushroom polysaccharides: preliminary cognitive signal, fragile metabolic RCT, and no skin RCTs.",
  "verdict_fr": "Tier 3 (Preuve préliminaire) : malgré une bonne tolérance culinaire et une absence d'alerte LiverTox, les preuves humaines restent limitées à deux petits ECR en monothérapie non répliqués. Le signal cognitif sur la mémoire subjective (n=75) est le plus solide mais court (8 semaines), tandis que l'essai métabolique (n=56) souffre de tests intra-groupe fragiles. L'étiquetage « bêta-glucanes » est en outre souvent imprécis face aux hétéropolysaccharides acides majoritaires.",
  "verdict_en": "Tier 3 (Preliminary evidence): despite benign culinary tolerability and no LiverTox alert, human evidence rests on just two small, unreplicated monotherapy RCTs. The subjective memory/executive cognition trial (n=75) is the strongest signal but brief (8 weeks), whereas the prediabetes trial (n=56) relies on fragile within-group statistics. Moreover, commercial 'beta-glucan' labels frequently conflate predominant acidic heteropolysaccharides with canonical glucans.",
  "profile_fr": "Champignon comestible asiatique (trémelle / snow mushroom) commercialisé pour la mémoire, la peau, l'immunité et la glycémie. Attention à la chimie : la fraction majoritaire de Tremella fuciformis est constituée d'hétéropolysaccharides acides de mannopyranose (~2 238 kDa, PMID 39353518) plutôt que de β-(1→3)/(1→6)-D-glucanes classiques, bien que des fractions glucaniques minoritaires α-(1→4)/β-(1→6) existent après extraction spécifique (ex. solvant eutectique profond, PMID 42354174). Sans standardisation analytique validée (NMR/HPLC), le taux de « bêta-glucanes » annoncé reste difficilement comparable entre marques.",
  "profile_en": "Culinary Asian mushroom (snow fungus) marketed for cognition, skin hydration, immunity, and glycemia. Chemically, its dominant bioactive macromolecules are ultra-high-MW acidic mannopyranose heteropolysaccharides (~2,238 kDa, PMID 39353518) rather than canonical β-(1→3)/(1→6)-D-glucans, though minor/purified α-(1→4)/β-(1→6) glucan fractions can be isolated (e.g., via deep eutectic solvents, PMID 42354174). Without validated structural assays (NMR/HPLC), commercial 'beta-glucan' percentages are poorly comparable across OTC supplements.",
  "dose_form_fr": "Posologies étudiées en monothérapie humaine : 600 à 1 200 mg/jour d'extrait sec pendant 8 semaines pour les plaintes mnésiques (PMID 29319408), ou boisson de 180 mL/jour apportant 6,4 g de fraction qualifiée de β-glucane pendant 12 semaines dans le prédiabète (PMID 38439104). Aucune limite supérieure (UL) EFSA ou NIH n'est établie. Privilégier des extraits hydrosolubles de carpophore avec certificat d'analyse indépendant (pesticides, métaux lourds) et profil polysaccharidique vérifié ; les fractions bas poids moléculaire (~3 kDa) ne sont testées qu'en préclinique (PMID 39353518).",
  "dose_form_en": "Human monotherapy trial doses: 600–1,200 mg/day dry extract for 8 weeks in subjective cognitive impairment (PMID 29319408), or a 180 mL/day beverage supplying 6.4 g labeled β-glucan for 12 weeks in prediabetes (PMID 38439104). Neither EFSA nor NIH sets a Tolerable Upper Limit (UL). Favor fruiting-body water extracts with third-party COAs screening pesticide residues, heavy metals, and verified carbohydrate identity; low-MW degraded fractions (~3 kDa) remain purely preclinical (PMID 39353518).",
  "safety_fr": "Profil globalement rassurant : aucun signal d'hépatotoxicité et aucune fiche dans NIH LiverTox. Effets indésirables similaires au placebo dans l'ECR cognitif (40,4 % haute dose, 35,1 % basse dose vs 41,4 % placebo ; PMID 29319408) et nuls dans l'essai prédiabète (PMID 38439104), sans bilan transaminases publié toutefois. Risque réel lié aux contaminants : dans 91 échantillons chinois (Fujian), 65,9 % contenaient au moins 1 pesticide (carbofuran en tête, risque aigu préoccupant malgré une exposition chronique faible à 0,53–1,49 % de la DJA ; PMID 32429748). Aucune interaction médicamenteuse humaine documentée ; prudence théorique avec antidiabétiques et anticoagulants. En Europe, le carpophore est historiquement consommé, mais certains isolats dérivés relèvent des Nouveaux Aliments.",
  "safety_en": "Overall reassuring tolerability: no hepatotoxicity signal and not listed in NIH LiverTox. Adverse events matched placebo in the cognitive RCT (40.4% high-dose, 35.1% low-dose vs 41.4% placebo; PMID 29319408) and none occurred in the prediabetes trial (PMID 38439104), though dedicated liver enzyme panels were not reported. Primary real-world hazard is contamination: among 91 Fujian samples, 65.9% carried ≥1 pesticide residue (led by carbofuran; low chronic %ADI 0.53–1.49%, but acute risk flagged; PMID 32429748). No proven human drug interactions; exercise theoretical caution with antidiabetic or antithrombotic therapy. In the EU, whole fruiting bodies have pre-1997 food history, whereas novel isolated derivatives require Novel Food authorization.",
  "human_evidence_fr": "Aucune méta-analyse ni revue systématique sur PubMed. Deux petits ECR en monothérapie : (1) Ban et al. 2018 (PMID 29319408, n=75, 8 sem., 600–1 200 mg/j) rapporte une amélioration significative face au placebo des plaintes mnésiques, de la mémoire à court terme, des fonctions exécutives et des variations IRM (précuneus gauche, gyrus frontal moyen droit). (2) Gitsomboon et al. 2024 (PMID 38439104, n=56 prédiabétiques, 12 sem.) utilise uniquement des tests appariés intra-groupe : l'HbA1c passe de 6,03 % à 5,96 % (p=0,047) contre 5,96 % à 5,95 % sous placebo (p=0,891), soit une convergence compatible avec une régression vers la moyenne ; poids, IMC, HOMA-IR et lipides restent inchangés. Un essai combiné (œufs de poisson, trémelle, levure ; PMID 37836504, n=64) est confondu. Peau : aucune preuve ECR humaine (PMID 36757441). Colite : données murines uniquement (PMID 42354174).",
  "human_evidence_en": "No PubMed meta-analyses or systematic reviews exist. Only two small monotherapy RCTs are published: (1) Ban et al. 2018 (PMID 29319408, n=75 SCI, 8 wk, 600–1,200 mg/d) reported greater gains vs placebo in subjective memory complaints, short-term memory, executive function, and exploratory gray-matter MRI changes (left precuneus, right middle frontal gyrus). (2) Gitsomboon et al. 2024 (PMID 38439104, n=56 prediabetes, 12 wk) relied solely on within-group paired t-tests: HbA1c shifted 6.03% to 5.96% (p=0.047) vs placebo 5.96% to 5.95% (p=0.891), converging to identical values consistent with regression to the mean; weight, BMI, HOMA-IR, and lipids were null. A multi-ingredient RCT (fish roe, snow fungus, yeast; PMID 37836504, n=64) is confounded. Skin aging lacks human RCTs (PMID 36757441); colitis data are murine only (PMID 42354174).",
  "pk_liver_fr": "Aucune étude pharmacocinétique humaine (Cmax, AUC, demi-vie, clairance ou premier passage hépatique) n'est disponible. En digestion simulée in vitro, les polysaccharides natifs de T. fuciformis restent inchangés (masse molaire, composition, FT-IR), confirmant leur résistance aux enzymes digestives hautes (PMID 35651042). Leur métabolisme repose sur la fermentation colique : en 48 h avec microbiote fécal humain, ils stimulent Phascolarctobacterium, Bacteroides et Lachnoclostridium et augmentent les AGCC (acétate, propionate, butyrate, valérate). Chez la souris, la réduction de 2 238 kDa à 3 kDa amplifie l'activité antioxydante/immunomodulatrice et la production d'AGCC (PMID 39353518). Aucun essai d'interaction CYP450 hépatique ni de toxicité biliaire ou cytolytique documentée.",
  "pk_liver_en": "No human pharmacokinetic data (Cmax, AUC, half-life, systemic bioavailability, or hepatic first-pass clearance) exist. In simulated in vitro GI digestion, native T. fuciformis polysaccharides remain unaltered (MW, composition, FT-IR), confirming resistance to upper-GI human enzymes (PMID 35651042). Bioactivity is plausibly mediated via colonic fermentation: after 48 h with human fecal microbiota, they expand Phascolarctobacterium, Bacteroides, and Lachnoclostridium while raising SCFAs (acetic, propionic, n-butyric, n-valeric acids). In mice, degrading MW from 2,238 kDa to 3 kDa enhances antioxidant/immunomodulatory effects and SCFA output (PMID 39353518). No human CYP450 interaction studies or documented hepatotoxic/cholestatic effects exist.",
  "pmids": [
    "29319408",
    "38439104",
    "37836504",
    "36757441",
    "35651042",
    "39353518",
    "32429748",
    "42354174"
  ],
  "refs": [
    {
      "label": "Ban et al. (2018) - J Med Food DB-RCT (SCI, n=75)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29319408/"
    },
    {
      "label": "Gitsomboon et al. (2024) - BMC Nutr RCT (Prediabetes, n=56)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38439104/"
    },
    {
      "label": "Lin et al. (2023) - Nutrients Multi-Ingredient RCT (n=64)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37836504/"
    },
    {
      "label": "Mineroff & Jagdeo (2023) - Arch Dermatol Res Skin Review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36757441/"
    },
    {
      "label": "Wu et al. (2022) - Food Res Int Digestion & Fermentation",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35651042/"
    },
    {
      "label": "Yao et al. (2020) - Pesticide Residue Risk Assessment",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32429748/"
    }
  ]
}
```