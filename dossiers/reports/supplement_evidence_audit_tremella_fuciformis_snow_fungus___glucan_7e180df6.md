<!-- task_key=supplement_evidence_audit:tremella_fuciformis_snow_fungus_β_glucan | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: *Tremella fuciformis* (Snow Fungus Polysaccharide / "β-Glucan")

**Verdict: TIER_3 — Preliminary Human Evidence** | **Primary Category:** `brain` (secondary: metabolic / gut-SCFA axis)

## 1. Chemical Identity: Glucuronoxylomannan vs "β-Glucan"
Supplements often market *Tremella fuciformis* (snow fungus / white jelly mushroom) as a "β-glucan" or "vegan hyaluronic acid." Structural reviews show its core bioactive fraction (TFPS) is an **acidic heteropolysaccharide (glucuronoxylomannan)** with a linear α-(1→3)-D-mannan backbone and branched β-D-xylose, α-D-fucose, and β-D-glucuronic acid side chains, spanning **582 kDa-3.74 MDa** (PMID 31030755; PMID 41650717). Although mushroom β-glucan assays (Megazyme K-YBGL) register measurable content in extracts, TFPS is structurally distinct from oat/barley β-(1→3)(1→4)-glucans and yeast β-(1→3)(1→6)-glucans; cereal β-glucan health claims do not transfer.

## 2. Human Clinical Evidence (PubMed Audit)
PubMed contains **zero meta-analyses or systematic reviews of human RCTs**, only **two monotherapy DB-RCTs** across separate endpoints, and **one severely confounded multi-ingredient trial**:

- **Subjective Cognitive Impairment (PMID 29319408, *J Med Food* 2018 — monotherapy DB-RCT):** n=75 adults randomized for 8 weeks to TF 600 mg/day (n=30), 1,200 mg/day (n=30), or placebo (n=15). The TF group showed greater gains than placebo on the Subjective Memory Complaint Questionnaire (primary outcome), short-term memory, and executive function. Exploratory VBM imaging noted group-by-visit gray matter volume interactions (left precuneus, right supramarginal, middle frontal, and postcentral gyri; corrected p<0.05). Adverse-event rates matched placebo: 40.4% (high-dose TF), 35.1% (low-dose TF), and 41.4% (placebo). *Limits:* small placebo arm (n=15), 8 weeks, single center, unreplicated.
- **Overweight/Obese Prediabetes (PMID 38439104, *BMC Nutr* 2024 — TCTR20210714004):** n=56 randomized (28/28; all completed; 51/56 compliance checked, 98.8 ± 3.2%) for 12 weeks to 180 mL/day beverage (15% *T. fuciformis*, reported as 6.4 g β-glucan via Megazyme K-YBGL, plus 0.08% monk fruit and 0.04% licorice) vs placebo; funded by CPF Food Research & Development Center Co. Ltd. *Critical statistical flaw:* results report **only within-group baseline-vs-12-week tests** (HbA1c 6.03% to 5.96%, delta -0.07%, p=0.047, d=0.39; waist 95.2 to 93.46 cm, p=0.022, d=0.45), with **no between-group vs placebo test**. FPG, 2-h glucose, Matsuda index, HOMA-IR, weight, BMI, WHR, and lipids were null. Baseline HbA1c SD also differed (0.26% abstract vs 0.16% text). Zero adverse events reported.
- **Confounded Blend Trial (PMID 37836504, *Nutrients* 2023):** n=64, 8 weeks, MelaGene+™ (30 g/day) contained 3,400 mg salmon roe (11.3%), 90 mg yeast (0.3%), and only **56 mg snow fungus (0.18%)**. Cognitive and anxiety improvements cannot be attributed to *T. fuciformis*.
- **Skin Aging (PMID 36757441, *Arch Dermatol Res* 2023):** Cutaneous antiaging and photoprotective findings remain mainly *in vitro* and animal-based; oral human dermatology RCTs are lacking.

## 3. Bioavailability, Gut Fermentation & Liver Metabolism
No human oral PK trials (Cmax, Tmax, AUC) exist in PubMed for TFPS. In simulated digestion, TFPS stayed intact (unchanged MW, monosaccharides, FT-IR spectra), indicating negligible direct systemic absorption or classic hepatic first-pass exposure of native polymers (PMID 35651042). During 48-h *in vitro* human fecal fermentation, TFPS enriched *Phascolarctobacterium*, *Bacteroides*, and *Lachnoclostridium* and raised SCFAs (acetate, propionate, *n*-butyrate, *n*-valerate). Classic rodent hypoglycemic work used intraperitoneal dosing (PMID 8014840), limiting oral translation. In China, enteric-coated TFPS capsules received SFDA approval (2002) for chemo/radiotherapy-induced leukopenia and adjuvant chronic hepatitis (PMID 31030755), without modern independent international RCT confirmation.

## 4. Safety, Limits & Interactions
- **EFSA / NIH ULs:** No established EFSA or NIH UL and no specific EU authorized health claim.
- **LiverTox:** Zero *Tremella* monographs or clinical DILI reports in NCBI Books/LiverTox or PubMed.
- **Interactions & QC:** No confirmed human CYP450 interactions; theoretical caution with antidiabetic, anticoagulant, or immunomodulatory therapy. OTC standardization is uneven; HPLC/GC-MS fingerprinting and HPSEC-MALLS are advised (PMID 41650717).

## 5. Tier Rationale
`TIER_3` reflects benign culinary safety, plausible colonic-SCFA mechanisms, and two small unreplicated monotherapy DB-RCTs (one cognitive positive; one weak, industry-funded metabolic trial lacking between-group tests), without human PK, dermatology RCTs, or hard aging endpoints.

```json
{
  "id": "tremella_fuciformis_snow_fungus_glucan",
  "tier": 3,
  "category": "brain",
  "name_fr": "Tremella fuciformis (champignon des neiges)",
  "name_en": "Tremella fuciformis (Snow Fungus Polysaccharide)",
  "subtitle_fr": "Polysaccharide glucuronoxylomannane (vendu comme « β-glucane ») : 2 petits ECR isolés, fermentation colique, tolérance bénigne sans UL EFSA/NIH.",
  "subtitle_en": "Glucuronoxylomannan polysaccharide (marketed as “β-glucan”): 2 small unreplicated RCTs, colonic SCFA fermentation, benign safety, no EFSA/NIH UL.",
  "verdict_fr": "Niveau 3 (preuves humaines préliminaires). Seuls deux petits ECR monothérapie existent sur des critères distincts : cognition subjective (n=75, 8 sem., placebo n=15, non répliqué ; PMID 29319408) et prédiabète (n=56, 12 sem., financé par l’industrie, analyse intra-groupe uniquement avec ΔHbA1c −0,07 % ; PMID 38439104). Aucune méta-analyse ni ECR oral validé sur la peau/vieillissement cutané (PMID 36757441). Intérêt exploratoire, sans niveau de preuve suffisant pour des allégations anti-âge ou métaboliques robustes.",
  "verdict_en": "Tier 3 (preliminary human evidence). Only two small monotherapy DB-RCTs exist across distinct endpoints: subjective cognitive impairment (n=75, 8 wk, placebo n=15, unreplicated; PMID 29319408) and prediabetes (n=56, 12 wk, industry-funded, within-group tests only with ΔHbA1c −0.07%; PMID 38439104). Zero meta-analyses and no oral dermatology RCTs confirm skin antiaging claims (PMID 36757441). Mechanistically plausible and safe as a food fungus, but insufficient evidence for robust longevity or metabolic claims.",
  "profile_fr": "Champignon comestible asiatique traditionnel (Yiner / Baimuer), souvent commercialisé à tort comme un simple « β-glucane » ou « acide hyaluronique végétal ». Son actif majeur (TFPS) est en réalité un hétéropolysaccharide acide (glucuronoxylomannane) à squelette α-(1→3)-D-mannane ramifié en β-D-xylose, α-D-fucose et acide β-D-glucuronique (582 kDa à 3,74 MDa ; PMID 31030755, 41650717). Il diffère donc structurellement des β-glucanes d’avoine, d’orge ou de levure. Les effets précliniques couvrent la modulation immunitaire, l’antioxydation, la neuroprotection et le métabolisme glucidique (PMID 8014840, 31030755).",
  "profile_en": "Traditional edible East Asian fungus (Yiner / Baimuer), commonly marketed as a “β-glucan” or “vegan hyaluronic acid.” Its principal bioactive fraction (TFPS) is actually an acidic heteropolysaccharide (glucuronoxylomannan) with an α-(1→3)-D-mannan backbone and branched β-D-xylose, α-D-fucose, and β-D-glucuronic acid side chains (582 kDa–3.74 MDa; PMID 31030755, 41650717), structurally distinct from cereal or yeast β-glucans. Preclinical actions span immunomodulation, antioxidant defense, neuroprotection, and glucose regulation (PMID 8014840, 31030755).",
  "dose_form_fr": "Extrait oral testé en cognition à 600 mg/j ou 1 200 mg/j pendant 8 semaines (PMID 29319408 ; standardisation non détaillée dans le résumé). En prédiabète, boisson de 180 mL/j à 15 % de T. fuciformis (rapportée à 6,4 g de β-glucane par kit Megazyme K-YBGL, avec 0,08 % monk fruit et 0,04 % réglisse) pendant 12 semaines (PMID 38439104). La qualité OTC varie fortement ; privilégier un contrôle analytique par empreinte HPLC/GC-MS ou HPSEC-MALLS plutôt qu’un seul titre « β-glucanes » (PMID 41650717). Aucune dose optimale établie.",
  "dose_form_en": "Cognitive RCT evaluated 600 mg/day or 1,200 mg/day oral extract for 8 weeks (PMID 29319408; extract standardization unavailable in abstract). The prediabetes RCT used a 180 mL/day beverage (15% T. fuciformis, reported as 6.4 g β-glucan via Megazyme K-YBGL assay, plus 0.08% monk fruit and 0.04% licorice) for 12 weeks (PMID 38439104). Commercial OTC quality criteria remain unstandardized; HPLC/GC-MS fingerprinting and HPSEC-MALLS characterization are preferable to generic “β-glucan” labels (PMID 41650717). No consensus optimal dose exists.",
  "safety_fr": "Aucune limite supérieure (UL) définie par l’EFSA ni le NIH, et aucune entrée hépatotoxicité (DILI) dans LiverTox (0 résultat NCBI Books). Dans l’ECR cognitif (PMID 29319408), l’incidence des événements indésirables était similaire entre forte dose (40,4 %), faible dose (35,1 %) et placebo (41,4 %) ; aucun événement indésirable rapporté dans l’ECR prédiabète (PMID 38439104). Aucune interaction CYP450 humaine confirmée ; prudence théorique en cas de traitement antidiabétique ou anticoagulant/immunomodulateur (effets précliniques ; PMID 8014840, 31030755).",
  "safety_en": "No EFSA or NIH Tolerable Upper Intake Level (UL) is established, and NCBI Books/LiverTox contains zero hepatotoxicity entries (no documented clinical DILI cases in PubMed). Adverse-event rates in the cognitive RCT were similar across 1,200 mg/d (40.4%), 600 mg/d (35.1%), and placebo (41.4%; PMID 29319408); zero adverse events occurred in the 12-week prediabetes trial (PMID 38439104). No confirmed human CYP450 interactions exist; apply theoretical caution with antidiabetic, anticoagulant, or immunomodulatory drugs based on preclinical activity (PMID 8014840, 31030755).",
  "human_evidence_fr": "Zéro méta-analyse ou revue systématique d’ECR. 1) Cognition (PMID 29319408, 2018, n=75, 8 sem.) : amélioration supérieure au placebo sur plaintes mnésiques subjectives, mémoire à court terme, fonctions exécutives et volume de matière grise exploratoire (p<0,05 corrigé), mais petit placebo (n=15) et non répliqué. 2) Prédiabète (PMID 38439104, 2024, n=56, 12 sem.) : baisses intra-groupe d’HbA1c (6,03→5,96 %, p=0,047) et tour de taille (−1,74 cm, p=0,022) sans test inter-groupe vs placebo ni effet sur glycémie à jeun, HOMA-IR, poids ou lipides. 3) Boisson multi-ingrédients (PMID 37836504, 2023, n=64) : confondue (56 mg Tremella vs 3 400 mg œufs de saumon et 90 mg levure). Peau : absence d’ECR oral concluant (PMID 36757441).",
  "human_evidence_en": "Zero meta-analyses or systematic reviews of RCTs. 1) Subjective cognitive impairment (PMID 29319408, 2018, n=75, 8 wk): greater gains vs placebo in subjective memory complaints, short-term memory, executive function, and exploratory gray matter volume interactions (corrected p<0.05), but small placebo (n=15) and unreplicated. 2) Prediabetes (PMID 38439104, 2024, n=56, 12 wk): reported within-group drops in HbA1c (6.03→5.96%, p=0.047) and waist (−1.74 cm, p=0.022) with no between-group vs placebo test, and null FPG, HOMA-IR, weight, and lipid results. 3) Multi-ingredient drink (PMID 37836504, 2023, n=64): confounded (56 mg snow fungus vs 3,400 mg salmon roe + 90 mg yeast). Dermatology lacks oral RCTs (PMID 36757441).",
  "pk_liver_fr": "Aucune étude pharmacocinétique humaine (Cmax, Tmax, AUC) n’est publiée sur PubMed pour les TFPS oraux. En digestion simulée in vitro, ces polymères de haut poids moléculaire restent intacts (MM, monosaccharides et spectres FT-IR inchangés), indiquant une absorption systémique directe et un premier passage hépatique natif négligeables (PMID 35651042). Leur voie principale passe par la fermentation fécale colique (48 h in vitro), favorisant Phascolarctobacterium, Bacteroides et Lachnoclostridium et augmentant les AGCC (acétate, propionate, n-butyrate, n-valérate). Aucun signal d’hépatotoxicité humaine (absent de LiverTox) ; capsules gastrorésistantes approuvées en Chine en adjuvant hépatique/oncologique (SFDA 2002 ; PMID 31030755).",
  "pk_liver_en": "No human oral pharmacokinetic studies (Cmax, Tmax, AUC) exist in PubMed for TFPS. Under simulated upper-GI digestion, native high-MW polysaccharides remain intact (unchanged MW, monosaccharides, and FT-IR spectra), indicating minimal direct systemic absorption or classic hepatic first-pass exposure (PMID 35651042). Primary metabolism occurs via colonic microbiota (48 h in vitro human fecal fermentation), enriching Phascolarctobacterium, Bacteroides, and Lachnoclostridium and raising SCFAs (acetate, propionate, n-butyrate, n-valerate). No human hepatotoxicity signal (absent from LiverTox); enteric-coated capsules hold Chinese SFDA approval (2002) as chemo-leukopenia/chronic hepatitis adjuvant (PMID 31030755).",
  "pmids": [
    "29319408",
    "38439104",
    "37836504",
    "35651042",
    "36757441",
    "31030755",
    "41650717",
    "8014840"
  ],
  "refs": [
    {
      "label": "J Med Food 2018 — SCI RCT (PMID 29319408)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29319408/"
    },
    {
      "label": "BMC Nutr 2024 — Prediabetes RCT (PMID 38439104)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38439104/"
    },
    {
      "label": "Nutrients 2023 — Multi-ingredient RCT (PMID 37836504)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37836504/"
    },
    {
      "label": "Food Res Int 2022 — Digestion & Fermentation (PMID 35651042)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35651042/"
    },
    {
      "label": "Arch Dermatol Res 2023 — Cutaneous Review (PMID 36757441)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36757441/"
    },
    {
      "label": "Prog Mol Biol Transl Sci 2019 — TFPS Review (PMID 31030755)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31030755/"
    }
  ]
}
```