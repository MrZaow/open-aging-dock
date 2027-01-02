<!-- task_key=supplement_evidence_audit:inactivated_limosilactobacillus_reuteri_dsm_17648 | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence-Based Audit: Inactivated *Limosilactobacillus reuteri* DSM 17648 (TIER_3)

### 1. Identity & Mechanism
*Limosilactobacillus reuteri* (formerly *Lactobacillus reuteri*) DSM 17648 is a spray-dried, heat-inactivated (non-viable) postbiotic/paraprobiotic marketed as Pylopass. Screened from >700 wild-type *Lactobacillus* isolates (Holz 2015, PMID 25481036), it selectively co-aggregates *Helicobacter pylori* (across serotypes) and *H. heilmannii* under gastric conditions without binding *Campylobacter jejuni* or tested commensal flora. Being non-viable, it acts independently of colonization or antibiotic susceptibility.

### 2. Human Clinical Evidence (PubMed-Verified)
Published trials address *H. pylori* load, adjunctive eradication, and upper-GI tolerance only. **Zero human RCTs assess aging, longevity, mortality, frailty, or systemic inflammaging.**

* **Positive Adjunctive RCTs:**
  * *Ivashkin 2024* (PMID 39023173; multicenter double-blind RCT, n=129, functional dyspepsia, ISRCTN20716052): 200 mg BID with 14-day triple therapy (esomeprazole + amoxicillin + clarithromycin) plus 14 days alone improved eradication (**96.7% vs 86.0%**, p=0.039). QoL and most GI symptoms improved similarly in both arms (no inter-group difference); total digestive AEs were lower; no SAEs occurred.
  * *Ismail 2023* (PMID 37614081; double-blind RCT, n=90): adjunct DSM 17648 improved eradication in ITT (**91.1% vs 68.9%**, p=0.007) and PP (**93.2% vs 68.9%**, p=0.007), total GSRS (12.41±12.19 vs 4.24±13.72, p=0.004), headache (0% vs 15.6%), and abdominal pain (0% vs 13.3%).
* **Null / Mixed Adjunctive RCTs (Largest Trials):**
  * *Yang 2021* (PMID 34628695; double-blind RCT, n=200): 4 weeks non-viable DSM 17648 with 14-day triple therapy yielded **no eradication gain** (ITT **81.8% vs 83.7%**, p=0.730; PP 86.2% vs 87.2%, p=0.830), though post-treatment GSRS (1.9±0.2 vs 2.7±0.3, p=0.030), distention (5.1% vs 16.3%, p=0.010), and diarrhea (11.1% vs 23.5%, p=0.022) improved, alongside blunted *Proteobacteria* (~4.0x lower) and *Escherichia-Shigella* (~8.1x lower) at week 2.
  * *Naghibzadeh 2022* (PMID 35255819; 3-arm double-blind RCT, n=156, IRCT20200106046021N1): with bismuth quadruple therapy, eradication was **92.3% (DSM 17648) vs 86.5% (control)** (NS), with no significant AE reduction (unlike *S. boulardii*).
* **Small Comparison / Monotherapy Pilots:**
  * *Muresan 2019* (PMID 31750434; open-label randomized trial, n=46): pantoprazole + DSM 17648 BID for 8 weeks gave 65.22% vs 73.91% eradication for triple therapy (p=0.75); underpowered and unblinded, insufficient to claim non-inferiority.
  * *Buckley 2018* (PMID 32153909; single-blind sequential study, n=24, NCT02051348): 28 days at 2x10^10 cells/day lowered ¹³C-UBT delta by 22.5% (-3.14) vs +37.3% (+3.79) on placebo, improved overall GSRS (p=0.005), with no AEs or blood-safety shifts.
  * *Mehling & Busjahn 2013* (PMID 23917169; n=22) and *Holz 2015* (PMID 25481036) confirmed ¹³C-UBT load reduction using spray-dried non-viable cells.
* **Meta-Analysis Caveat:** *Li 2024* (PMID 38846173; 8 RCTs, n=1,087, PROSPERO CRD42023424052) found higher eradication (ITT 80.0% vs 72.6%, RR 1.10, 95% CI 1.03–1.17, p=0.005, NNT=14) and fewer AEs (ITT RR 0.72, 95% CI 0.67–0.78). However, it **pooled live strains (DSM 17938/ATCC PTA 6475, ATCC 55730) with DSM 17648**, precluding strain-specific attribution.

### 3. Pharmacokinetics, First-Pass & Hepatic Profile
Classical systemic PK (oral bioavailability, Cmax, plasma t½, hepatic first-pass extraction, CYP450/UGT metabolism) does not apply. Acid- and pepsin-stable surface adhesins act strictly in the gastric lumen, forming *H. pylori* co-aggregates cleared mechanically in feces with negligible systemic absorption.

### 4. Upper Limits, LiverTox & Interactions
* **Regulatory:** No EFSA or NIH Tolerable Upper Intake Level (UL) exists. *L. reuteri* holds **EFSA QPS** species status. No FDA GRAS Notice (GRN) issued specifically for DSM 17648 was confirmed in FDA's public inventory (GRN 254 covers live DSM 17938).
* **Safety:** No LiverTox monograph, DILI reports, or CYP450 interactions; non-viability avoids bacteremia/gene transfer and antibiotic inactivation. Key clinical risk is **delayed standard eradication therapy** if substituted OTC for confirmed *H. pylori* infection or alarm symptoms.

### 5. Verdict — TIER_3
Safe and mechanistically plausible for a narrow gastric niche, but null eradication in the two largest RCTs, a strain-confounded meta-analysis, and zero aging/longevity RCTs support **TIER_3** (targeted adjunct only).

```json
{
  "id": "inactivated_limosilactobacillus_reuteri_dsm_1764",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Limosilactobacillus reuteri DSM 17648 inactivé",
  "name_en": "Inactivated Limosilactobacillus reuteri DSM 17648",
  "subtitle_fr": "Postbiotique gastrique ciblant Helicobacter pylori — preuves cliniques mixtes, aucun essai sur la longévité",
  "subtitle_en": "Gastric postbiotic targeting Helicobacter pylori — mixed human RCT evidence, no longevity trials",
  "verdict_fr": "Preuves humaines limitées à une niche gastro-intestinale étroite (adjuvant d'éradication et réduction de charge d'Helicobacter pylori). Les essais randomisés en double aveugle sont hétérogènes : bénéfice sur l'éradication dans deux études (Ivashkin 2024 ; Ismail 2023), mais absence d'effet significatif dans les deux plus grands essais (Yang 2021, n=200 ; Naghibzadeh 2022, n=156). Aucune preuve humaine en géroscience (inflammation systémique, vieillissement, mortalité). Tolérance élevée, mais ne remplace jamais un traitement d'éradication validé.",
  "verdict_en": "Human evidence is confined to a narrow upper-GI niche (adjunct to Helicobacter pylori eradication and gastric load reduction). Double-blind RCTs are inconsistent: higher eradication in two trials (Ivashkin 2024; Ismail 2023), but no significant eradication benefit in the two largest RCTs (Yang 2021, n=200; Naghibzadeh 2022, n=156). No human aging, inflammaging, or longevity trials exist. Well tolerated, but not a substitute for guideline-directed antibiotic eradication therapy.",
  "profile_fr": "Souche bactérienne inactivée par séchage par atomisation (postbiotique / paraprobiotique, commercialisée sous le nom Pylopass), anciennement classée Lactobacillus reuteri DSM 17648. Contrairement aux probiotiques vivants, elle ne colonise pas le tube digestif. Ses structures de surface résistantes à l'acidité gastrique reconnaissent et co-agrègent sélectivement Helicobacter pylori (et H. heilmannii) dans l'estomac, sans lier la flore commensale testée, favorisant leur élimination mécanique fécale.",
  "profile_en": "Spray-dried, heat-inactivated bacterial strain (postbiotic/paraprobiotic, marketed as Pylopass), formerly classified as Lactobacillus reuteri DSM 17648. Unlike live probiotics, it does not colonize the GI tract. Its acid-stable surface structures selectively recognize and co-aggregate Helicobacter pylori (and H. heilmannii) in the stomach without binding tested commensal bacteria, enabling mechanical fecal clearance and reducing gastric pathogen adhesion.",
  "dose_form_fr": "Poudre atomisée non viable (gélules, comprimés à croquer, sachets), stable à température ambiante sans chaîne du froid. Posologies étudiées : 200 mg/j (~1×10^10 à 2×10^10 cellules inactivées/j) sur 14 à 30 j (Buckley 2018 : 2×10^10/j sur 28 j ; Ismail 2023 : 200 mg/j sur 30 j), ou 200 mg 2×/j (400 mg/j) en adjuvant sur 28 j (Ivashkin 2024). Aucune limite supérieure (UL) officielle fixée par l'EFSA ou le NIH.",
  "dose_form_en": "Spray-dried non-viable powder (capsules, chewable tablets, sachets), shelf-stable at ambient temperature without refrigeration. Studied clinical doses: 200 mg/day (~1×10^10 to 2×10^10 inactivated cells/day) for 14–30 days (Buckley 2018: 2×10^10/day, 28 days; Ismail 2023: 200 mg/day, 30 days), or 200 mg twice daily (400 mg/day) adjunctively for 28 days (Ivashkin 2024). No official EFSA or NIH Tolerable Upper Intake Level (UL) is established.",
  "safety_fr": "Très bon profil de tolérance dans les essais humains (effets indésirables digestifs égaux ou inférieurs au placebo, aucun événement grave signalé). Espèce L. reuteri dotée du statut QPS de l'EFSA (absence de risque de colonisation ou de transfert de gènes de résistance vu l'inactivation). Aucune monographie LiverTox ni hépatotoxicité rapportée. Aucune interaction pharmacocinétique CYP450 connue et compatibilité directe avec les antibiotiques. Risque clinique principal : retarder une vraie éradication en cas d'automédication isolée ou masquer des signes d'alarme gastriques. Vérifier les excipients porteurs (ex. dextrine).",
  "safety_en": "Favorable tolerability in human trials (GI adverse events equal to or lower than placebo; no serious adverse events reported). L. reuteri species holds EFSA QPS status; inactivation removes colonization, bacteremia, and gene-transfer risks typical of live strains. No LiverTox entry or hepatotoxicity reports exist. No known CYP450 interactions; stable alongside antibiotics. Main clinical hazard is false reassurance or delayed guideline-directed H. pylori eradication if used alone in symptomatic patients or with alarm signs. Check carrier excipients (e.g., dextrin).",
  "human_evidence_fr": "Huit essais/pilotes humains vérifiés et une méta-analyse. En adjuvant : Ivashkin 2024 (n=129, 200 mg 2×/j) rapporte 96,7 % vs 86,0 % d'éradication (p=0,039), sans différence significative sur les symptômes globaux ; Ismail 2023 (n=90) montre 91,1 % vs 68,9 % (ITT, p=0,007) et un meilleur score GSRS (p=0,004). En revanche, Yang 2021 (n=200) est négatif sur l'éradication (ITT 81,8 % vs 83,7 %, p=0,730) mais réduit ballonnements et diarrhées ; Naghibzadeh 2022 (n=156, quadrithérapie) est non significatif (92,3 % vs 86,5 %). En monothérapie, les pilotes (n=22–24 ; Mehling 2013, Holz 2015, Buckley 2018) baissent le test respiratoire ¹³C-UBT. La méta-analyse Li 2024 (8 ECR, n=1 087 ; RR ITT 1,10, IC 95 % 1,03–1,17) mélange souches vivantes et DSM 17648, limitant la généralisation. Aucun ECR sur le vieillissement.",
  "human_evidence_en": "Eight verified human studies/pilots plus one meta-analysis. Adjunctive RCTs conflict: Ivashkin 2024 (n=129, 200 mg BID) found 96.7% vs 86.0% eradication (p=0.039) with no inter-group symptom difference; Ismail 2023 (n=90) showed ITT 91.1% vs 68.9% (p=0.007) and lower GSRS total score (p=0.004). Conversely, Yang 2021 (n=200) showed no eradication gain (ITT 81.8% vs 83.7%, p=0.730) despite less bloating (p=0.010) and diarrhea (p=0.022), and Naghibzadeh 2022 (n=156, quadruple therapy) was null (92.3% vs 86.5%). Small single-blind pilots (n=22–24; Mehling 2013, Holz 2015, Buckley 2018) reduced ¹³C-UBT load. Li 2024 meta-analysis (8 RCTs, n=1,087; ITT RR 1.10, 95% CI 1.03–1.17) pools live strains with DSM 17648, preventing strain-specific attribution. No aging/longevity RCTs exist.",
  "pk_liver_fr": "La pharmacocinétique systémique classique ne s'applique pas : agent postbiotique d'action strictement locale dans la lumière gastrique. Les cellules inactivées résistent à l'acidité et aux protéases gastriques, conservent leur capacité de co-agrégation avec H. pylori et ne traversent pas la muqueuse digestive. Biodisponibilité systémique négligeable, absence de demi-vie plasmatique, aucun effet de premier passage hépatique ni métabolisme CYP450/UGT. Les complexes agrégés sont évacués par le péristaltisme normal dans les selles. Non affecté par la prise concomitante d'antibiotiques.",
  "pk_liver_en": "Conventional systemic pharmacokinetics do not apply to this locally acting intraluminal postbiotic. Non-viable spray-dried cells tolerate low gastric pH and pepsin, preserving surface binding to H. pylori without crossing the gastric or intestinal epithelium. Systemic bioavailability is negligible, with no plasma Cmax/AUC/t½, no hepatic first-pass extraction, and no CYP450 or UGT metabolism. Co-aggregated pathogen-cell complexes are cleared mechanically via peristalsis and fecal excretion, and efficacy is unaffected by concomitant antibiotic exposure.",
  "pmids": [
    "39023173",
    "37614081",
    "35255819",
    "34628695",
    "38846173",
    "32153909",
    "25481036",
    "23917169"
  ],
  "refs": [
    {
      "label": "Ivashkin et al. 2024 — RCT DSM 17648 (Clin Transl Gastroenterol, n=129)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39023173/"
    },
    {
      "label": "Ismail et al. 2023 — RCT DSM 17648 (Helicobacter, n=90)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37614081/"
    },
    {
      "label": "Naghibzadeh et al. 2022 — RCT Quadruple Therapy (BMC Gastroenterol, n=156)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35255819/"
    },
    {
      "label": "Yang et al. 2021 — RCT Non-viable DSM 17648 (Helicobacter, n=200)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34628695/"
    },
    {
      "label": "Li et al. 2024 — L. reuteri Meta-Analysis (Ther Adv Gastroenterol, n=1,087)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38846173/"
    },
    {
      "label": "Buckley et al. 2018 — Safety & UBT Study (BMC Nutr, n=24)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32153909/"
    }
  ]
}
```