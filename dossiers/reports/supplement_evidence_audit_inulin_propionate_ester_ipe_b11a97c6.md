<!-- task_key=supplement_evidence_audit:inulin_propionate_ester_ipe | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Inulin-Propionate Ester (IPE)

**Verdict: TIER_3 (Preliminary / Mixed Evidence) | Category: Cardiometabolic (`cardio`)**

## 1. Human RCTs & Meta-Analyses
No systematic reviews, meta-analyses, or longevity/healthspan trials exist for IPE (only 13 PubMed records match `"inulin-propionate ester"` / `"inulin propionate ester"` in title/abstract).

- **iPREVENT — 12-mo RCT (PMID 39391015, *EClinicalMedicine* 2024; ISRCTN16299902):** Double-blind multi-centre UK trial in overweight adults aged 20–40 y (n=135/arm randomized; n=226 ITT analyzed), 10 g/d IPE vs inulin. **Primary endpoint negative:** baseline-adjusted weight gain difference +1.02 kg (95% CI -0.37 to 2.41; p=0.15; unadjusted +1.22 kg IPE vs +0.07 kg inulin). Secondary endpoints: fat-free mass +1.07 kg (95% CI 0.21–1.93) and blood glucose +0.11 mmol/L (95% CI 0.01–0.21). Compliance (>=50% sachets) was 63%; no unexpected adverse events.
- **24-wk RCT (PMID 25500202, *Gut* 2015; NCT00750438):** Overweight adults (n=60), 10 g/d IPE vs inulin. Reduced weight gain, intra-abdominal adipose tissue, and intrahepatocellular lipid (IHCL), preventing insulin-sensitivity deterioration seen in control; acute 10 g IPE raised PYY/GLP-1 and reduced energy intake.
- **Crossover RCT (PMID 30971437, *Gut* 2019):** Double-blind crossover (n=12, overweight/obese), 20 g/d IPE vs inulin vs cellulose (42 d each). Both IPE (HOMA2-IR 1.23±0.17 vs 1.59±0.17, p=0.001) and inulin (1.17±0.15, p=0.009) improved insulin resistance vs cellulose, with **no difference between IPE and inulin (p=0.272)**. IPE uniquely reduced IL-8 vs cellulose.
- **NAFLD Pilot (PMID 30098126, *Diabetes Obes Metab* 2019):** n=18, 20 g/d IPE vs inulin (42 d). Between-group IHCL change was non-significant (p=0.082); IHCL rose within inulin (20.9% to 26.8%, p=0.012) but stabilized on IPE (22.6% to 23.5%, p=0.635).
- **Supportive Acute/Short Studies:** Lower striatal reward BOLD response to high-energy foods (fMRI, n=18, PMID 27169834), enhanced beta-cell function at 24 wk (PMID 27761989), lower ad libitum intake in bread/smoothies (n=21, PMID 30995824), and higher resting fat oxidation with 4-wk exercise in overweight women (n=20, PMID 31790692).

## 2. Oral Bioavailability & First-Pass Metabolism
Per EFSA (PMID 40708711), IPE (inulin 65–95% w/w esterified with propionic acid 5–35% w/w) is **not absorbed intact**; it is hydrolyzed and fermented in the large intestine into inulin and propionate. Using 13C-labelled IPE (PMID 27464984), **IPE-27 (27 wt% propionate)** outperformed IPE-54 in breath 13CO2 recovery (64.9% vs 24.9%, p=0.001) and cut ad libitum intake vs inulin (439.5 vs 703.9 kcal, p=0.025) and IPE-54 (659.3 kcal, p=0.025).

In reference human kinetics (**13C free-SCFA colon-delivery capsules, not IPE**; Boets et al., PMID 27510655, n=12), systemic availability of colonic propionate was **9%** (acetate 36%, butyrate 2%), indicating ~91% colonic, splanchnic, and hepatic first-pass extraction; ~6% entered glucose, primary elimination was exhaled CO2, and <0.05% exited in urine.

## 3. EFSA/NIH Limits, OTC Status, LiverTox & Interactions
- **EFSA / EU Novel Food:** EFSA NDA (July 2025, PMID 40708711; `EFSA J 2025;23(7):e9534`) deemed IPE safe for proposed food uses, noting good tolerance up to 20 g/d for 12 mo (mild GI effects e.g. flatulence). Commission Implementing Regulation (EU) 2026/1219 (effective 30 June 2026) authorizes IPE solely in cereal bars (max 17 g/100 g) and fruit smoothies (max 3 g/100 ml), with 5-y data protection to 30 June 2031 (Imperial College Hammersmith Campus).
- **ULs & OTC:** No numerical NIH UL or EFSA ADI exists for IPE (EFSA ANS 2014 set no numerical ADI for propionic acid E 280–283). IPE lacks standalone FDA GRAS status and **is not retailed as an OTC supplement**; standard chicory inulin lacks esterified propionate.
- **LiverTox & Metabolic Caution:** Absent from NIDDK LiverTox; no DILI reports. Notably, **bolus free oral propionate** (preservative-level meal, *not* colonic IPE) raised glucagon, FABP4, and norepinephrine and impaired insulin action in mice and a human RCT (PMID 31019023). Combined with the +0.11 mmol/L glucose rise in iPREVENT, glycemic monitoring is prudent in dysglycemia.
- **Interactions:** No CYP450 or established clinical drug interactions; separate dosing from oral drugs theoretically as with concentrated fibers.

## 4. Tier Rationale
**TIER_3** fits because short-term surrogate benefits (satiety, visceral fat, IL-8) conflict with non-replication in the largest 12-month RCT (iPREVENT) and parity with plain inulin on HOMA2-IR, alongside zero meta-analyses, zero aging endpoints, and no OTC availability.

```json
{
  "id": "inulin_propionate_ester_ipe",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Ester d'inuline-propionate (IPE)",
  "name_en": "Inulin-Propionate Ester (IPE)",
  "subtitle_fr": "Fibre estérifiée ciblant le propionate colique : signal métabolique initial, mais essai iPREVENT à 12 mois négatif sur le poids et absence de forme OTC.",
  "subtitle_en": "Esterified fiber targeting colonic propionate: early cardiometabolic signals, but negative 12-month iPREVENT weight trial and no standalone OTC supplement.",
  "verdict_fr": "Preuves humaines préliminaires et mitigées (Palier 3). Malgré des signaux initiaux sur la satiété, la graisse intra-abdominale et l'IL-8, le plus vaste essai randomisé (iPREVENT, n=270, 12 mois) n'a pas démontré de supériorité sur la prise de poids face à l'inuline (+1,02 kg, p=0,15) et a relevé une légère hausse glycémique (+0,11 mmol/L). Aucune méta-analyse ni donnée directe sur la longévité n'existe, et le produit reste non commercialisé en complément OTC autonome.",
  "verdict_en": "Preliminary and mixed human evidence (Tier 3). Despite encouraging early data on satiety, visceral fat, and IL-8, the largest definitive RCT (iPREVENT, n=270, 12 months) failed its primary weight-gain endpoint versus plain inulin (+1.02 kg, p=0.15) and showed a modest blood glucose rise (+0.11 mmol/L). No meta-analyses or direct longevity/healthspan outcomes exist, and standalone OTC retail supplements are currently unavailable.",
  "profile_fr": "Composé hybride synthétisé par estérification chimique de l'inuline (65–95 % p/p) avec l'anhydride propionique (5–35 % p/p), mis au point à l'Imperial College London. Conçu pour franchir l'estomac et l'intestin grêle sans absorption intacte, il libère du propionate dans le côlon proximal par fermentation microbienne, activant potentiellement les récepteurs FFAR2/FFAR3 (GLP-1, PYY) et les voies métaboliques entéro-hépatiques et striatales. Autorisé comme nouvel aliment dans l'UE (Règlement 2026/1219) uniquement dans les barres céréalières et smoothies.",
  "profile_en": "Engineered hybrid polymer formed by esterifying natural inulin (65–95% w/w) with propionic anhydride (5–35% w/w), developed at Imperial College London. Designed to bypass upper GI absorption intact, it delivers propionate directly to the proximal colon upon microbial fermentation, targeting FFAR2/FFAR3 receptors (GLP-1, PYY) and gut-liver-brain metabolic pathways. Authorized in the EU as a novel food (Regulation 2026/1219) solely for cereal bars and fruit smoothies, not as standard OTC chicory inulin.",
  "dose_form_fr": "Les essais cliniques utilisent 10 g/jour (prévention pondérale à 6 et 12 mois) ou 20 g/jour (insulinosensibilité et NAFLD sur 42 jours), idéalement à ~27 % massique de propionate (IPE-27, plus actif qu'IPE-54). Pas de complément OTC pur disponible : la protection des données UE (jusqu'au 30 juin 2031) réserve la mise sur le marché à Imperial College Hammersmith Campus, avec plafonds alimentaires de 17 g/100 g (barres céréalières) et 3 g/100 ml (smoothies). Ne pas confondre avec l'inuline de chicorée classique.",
  "dose_form_en": "Clinical trials used 10 g/day (24-week and 12-month weight trials) or 20 g/day (42-day insulin sensitivity and NAFLD trials), with IPE-27 (~27 wt% propionate) outperforming IPE-54 on release and satiety. No standalone OTC powder or capsule is currently retailed. Under EU Regulation 2026/1219 (5-year data protection to 30 June 2031), authorized maxima are 17 g/100 g in cereal bars and 3 g/100 ml in fruit smoothies. Regular chicory inulin lacks esterified propionate.",
  "safety_fr": "L'EFSA (2025) juge l'IPE sûr pour la population générale aux usages proposés et bien toléré jusqu'à 20 g/j sur 12 mois (symptômes GI légers de type flatulences). Aucun UL numérique NIH ni DJA numérique EFSA n'est fixé (EFSA ANS 2014 n'a pas établi de DJA chiffrée pour E 280). Absent de LiverTox ; aucun cas d'hépatotoxicité. Point de vigilance : hausse glycémique modeste dans iPREVENT (+0,11 mmol/L) et effet diabétogène du propionate libre en bolus oral (Tirosh 2019). Prudence sur l'absorption de médicaments pris simultanément.",
  "safety_en": "EFSA (2025) concluded IPE is safe under proposed novel-food uses and generally well-tolerated up to 20 g/day for 12 months, with typical mild fermentable-fiber GI effects (e.g., flatulence). Neither NIH nor EFSA sets a numerical UL/ADI (EFSA ANS 2014 set no numerical ADI for propionic acid E 280). Not listed in LiverTox; no DILI reports. Caveats: +0.11 mmol/L glucose rise in iPREVENT and hyperglycemic/FABP4 responses to bolus free propionate (Tirosh 2019). Separate dosing from oral drugs theoretically as with fibers.",
  "human_evidence_fr": "Aucun essai de longévité ni méta-analyse. Preuves positives initiales : à 24 semaines (n=60, 10 g/j, Gut 2015), réduction de la prise de poids, de l'adiposité viscérale et des lipides hépatiques vs inuline. En croisé (n=12, 20 g/j, 42 j, Gut 2019), amélioration du HOMA2-IR vs cellulose mais sans différence vs inuline (p=0,272), avec baisse unique de l'IL-8. Dans la NAFLD (n=18), l'inuline a accru les lipides hépatiques (+5,9 pts, p=0,012) mais pas l'IPE (intergroupe p=0,082). Toutefois, iPREVENT (n=270, 12 mois, 2024) est négatif sur le poids (+1,02 kg, IC95 % -0,37 à 2,41, p=0,15).",
  "human_evidence_en": "No longevity trials or meta-analyses exist. Early positive RCTs: 24 weeks (n=60, 10 g/d, Gut 2015) reduced weight gain, visceral fat, and liver fat vs inulin. A 42-day crossover (n=12, 20 g/d, Gut 2019) improved HOMA2-IR vs cellulose identically to plain inulin (p=0.272), while uniquely lowering IL-8. In NAFLD (n=18), liver fat rose on inulin (p=0.012) but stabilized on IPE (between-group p=0.082). Crucially, the largest trial, iPREVENT (n=270, 12 months, 2024), missed its weight endpoint (+1.02 kg, 95% CI -0.37 to 2.41, p=0.15).",
  "pk_liver_fr": "Selon l'EFSA (2025), l'IPE n'est pas absorbé intact : il est hydrolysé et fermenté principalement dans le gros intestin en inuline et propionate. Avec le traceur 13C, IPE-27 génère une récupération respiratoire en 13CO2 bien supérieure à IPE-54 (64,9 % vs 24,9 %, p=0,001). Chez l'humain (Boets 2017, capsules coliques d'AGCC libres 13C, n=12), la biodisponibilité systémique du propionate colique est de 9 % (~91 % de clairance colique/splanchnique et hépatique de premier passage), dont ~6 % incorporés en glucose et <0,05 % excrétés dans l'urine.",
  "pk_liver_en": "Per EFSA (2025), IPE is not absorbed intact; it reaches the large intestine and is hydrolyzed/fermented into inulin and propionate. In 13C-tracer testing, IPE-27 achieved higher breath 13CO2 recovery than IPE-54 (64.9% vs 24.9%, p=0.001). For reference human kinetics (Boets 2017, 13C free-SCFA colon-delivery capsules, n=12), systemic availability of colonic propionate was 9% (~91% colonic/splanchnic and hepatic first-pass extraction), with ~6% incorporated into glucose, primary excretion via exhaled CO2, and <0.05% urinary loss.",
  "pmids": [
    "39391015",
    "25500202",
    "30971437",
    "30098126",
    "27464984",
    "27510655",
    "40708711",
    "31019023"
  ],
  "refs": [
    {
      "label": "Pugh et al., EClinicalMedicine 2024 (iPREVENT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39391015/"
    },
    {
      "label": "Chambers et al., Gut 2015 (24-wk RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25500202/"
    },
    {
      "label": "Chambers et al., Gut 2019 (crossover RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30971437/"
    },
    {
      "label": "Boets et al., J Physiol 2017 (13C colonic SCFA PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27510655/"
    },
    {
      "label": "EFSA NDA Panel, EFSA J 2025 (Novel Food Opinion)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40708711/"
    },
    {
      "label": "Tirosh et al., Sci Transl Med 2019 (free propionate)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31019023/"
    }
  ]
}
```