<!-- task_key=generics_evidence_audit:dapsone | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Evidence Audit — Dapsone

## Verdict: **TIER_4** (Rx-Only — Unfavorable Risk-Benefit for Longevity)

> **Doctor-Discussion Summary Only:** Oral dapsone is FDA-approved solely for leprosy (*Mycobacterium leprae*) and dermatitis herpetiformis (DailyMed). Longevity, anti-aging, and Alzheimer's disease (AD) uses are **strictly off-label**. No personal dosing or self-medication advice is provided.

## 1. Human Longevity & Neuroinflammation Evidence

Dapsone inhibits myeloperoxidase (MPO) and suppresses neutrophil-driven oxidative stress and innate neuroinflammation (NLRP3/cGAS-STING hypotheses). However, **no RCT has tested dapsone for human lifespan, healthspan, dementia prevention, or AD progression**.

- **Korean NHIS & Sorokdo Cohort (PMID 43130612, 2026, Lee JH):** Evaluated (a) Korean NHIS annual counts across 15 dementia drugs (2010–2021; 29.9M user-years), reporting declining *unadjusted* crude mortality trends for H2O2-scavenging/MPO-inhibitory drugs over 2010–2019 (galantamine RR 0.961/yr, fluoxetine 0.967/yr, aripiprazole 0.971/yr) vs. rising trends in haloperidol (1.050/yr), quetiapine (1.025/yr), and donepezil (1.018/yr) — **not direct dapsone mortality data** and unadjusted for age, sex, or indication; (b) the closed Sorokdo leprosy cohort (n=2,186; anchored to Lee et al., *iScience* 2022, PMID 35542045), where dapsone dispensing correlated with lower AD prevalence (pooled PR 0.34, 95% CI 0.29–0.40); and (c) an IRB-exempt retrospective case series (n=30, mean age 80) with cimetidine (+4.00 MMSE points within 1–3 mo in moderately impaired paired subset). Authors state these data **do not establish efficacy**.
- **Negative AD Study (PMID 10426143, 1999, Endoh et al.):** Found **no effect** of anti-leprosy drugs (dapsone, rifampicin, clofazimine, minomycin, ofloxacin) on AD prevention or *in vitro* amyloid-beta neurotoxicity.
- **AIDS Mortality RCT (PMID 7658056, 1995, Salmon-Ceron et al.):** Open RCT (n=196; observed regimens: dapsone 50 mg/day vs. aerosolized pentamidine 300 mg/month for secondary PCP prophylaxis). Halted early for **excess mortality** (39/93 [42%] vs. 22/103 [21%]; 18-mo 53.1% vs. 24.6%, p<0.003), negative zidovudine interaction (p<0.049), and possible oxidative/iron protoxalate confounding.
- **Autoimmune RCT (PMID 28494097, 2017, Sticherling et al.):** Open bullous pemphigoid RCT (n=54): methylprednisolone (0.5 mg/kg/d) + dapsone (1.5 mg/kg/d) vs. azathioprine (1.5–2.5 mg/kg/d); steroid stopped in 3 dapsone (median 81 d) vs. 5 AZA (median 251 d), cumulative dose 1.92 vs. 2.65 g (p=0.06). Not geroprotection evidence.

## 2. Pharmacokinetics & Observed Regimens

DailyMed lists oral 25 mg and 100 mg tablets (leprosy/dermatitis herpetiformis only; trial doses above are observed regimens only). Absorption is rapid and nearly complete (Tmax 4–8 h); steady state takes >=8 days; half-life spans **10–50 h (mean ~28 h)**; ~85% is excreted renally as water-soluble metabolites. Hepatic metabolism pits polymorphic **NAT2** N-acetylation (detoxifying) against CYP-mediated N-oxidation (mainly CYP2C19 with minor CYP2B6/2D6/3A4 in vitro, PMID 19998329; no CYP2C9/2C19/3A4 SCAR link in PMID 34017337), yielding **dapsone hydroxylamine (DDS-NHOH)** — the driver of hemolysis and methemoglobinemia.

## 3. Contraindications, Toxicity & Lab Monitoring

- **Contraindications (DailyMed):** Hypersensitivity to dapsone/derivatives/sulfones. Treat severe anemia beforehand; avoid/caution in severe G6PD deficiency or congenital/idiopathic methemoglobinemia.
- **Major Toxicities:** DHS (onset 2–8 wk) occurs in 1.4% (95% CI 1.2–1.7%) with **9.9% fatality** (PMID 22307940). **HLA-B*13:01** strongly predicts DHS/SCARs (Asian cADR OR 43.0, PMID 29541744; meta-analysis OR **61.86**, 95% CI 32.60–117.4, PMID 42594150), though 23.5% of Nepali cases were allele-negative (age 66 vs. 35.5 y, p=0.0018). US NPDS 2019–2025 (1,245 cases): dapsone was **#2 methemoglobinemia cause** (26%, 328 cases; PMID 42684203). Rare fatal agranulocytosis/aplastic anemia, hepatitis, and peripheral neuropathy are labeled risks.
- **Monitoring:** Baseline CBC, **G6PD**, LFTs, eGFR, CMP/K+, and **HLA-B*13:01** (Asian ancestry). FDA schedule: CBC **weekly (mo 1), monthly (mo 2–6), semi-annually thereafter**, plus co-oximetry methemoglobin, hemolysis labs, LFTs, and eGFR (no lipid signal on label). **HbA1c pitfall:** discordantly low HbA1c in **27/30 (90%)** oral dapsone users (15/16 DM, 12/14 non-DM; PMID 42158211) — use **fructosamine** or CGM.

## 4. Conclusion

Absent longevity/AD RCTs, conflicting observational data, AIDS RCT mortality harm, and severe hematologic/hypersensitivity toxicity place oral dapsone in **TIER_4** outside IRB-approved trials.

```json
{
  "id": "dapsone",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Dapsone",
  "name_en": "Dapsone",
  "subtitle_fr": "Sulfone anti-inflammatoire / inhibiteur MPO — hors AMM longévité (Rx)",
  "subtitle_en": "Anti-inflammatory sulfone / MPO inhibitor — off-label longevity (Rx)",
  "verdict_fr": "TIER 4 — Balance bénéfice-risque défavorable hors essai clinique : zéro ECR en longévité ou Alzheimer, données observationnelles contradictoires et toxicité hématologique/immunologique potentiellement mortelle.",
  "verdict_en": "TIER 4 — Unfavorable risk-benefit outside clinical trials: zero longevity or Alzheimer's RCTs, conflicting observational signals, and potentially fatal hematologic and hypersensitivity toxicity.",
  "profile_fr": "La dapsone (4,4'-diaminodiphénylsulfone) est une sulfone sur ordonnance (AMM FDA : lèpre et dermatite herpétiforme uniquement). En géroscience, elle est étudiée comme inhibiteur de la myéloperoxydase (MPO) et modulateur de la neuro-inflammation (inflammasome NLRP3, voie cGAS/STING). Cependant, tout usage en longévité, vieillissement ou prévention de la démence reste strictement hors AMM et expérimental. Fiche informative pour discussion médicale uniquement, sans aucune recommandation de prise personnelle.",
  "profile_en": "Dapsone (4,4'-diaminodiphenyl sulfone) is a prescription sulfone FDA-approved solely for leprosy and dermatitis herpetiformis. In geroscience, it is explored as a myeloperoxidase (MPO) inhibitor and modulator of innate neuroinflammation (NLRP3 inflammasome and cGAS/STING hypotheses). However, any longevity, anti-aging, or dementia-prevention use is strictly off-label and experimental. Provided solely as a physician-discussion evidence summary, never as personal dosing or self-medication advice.",
  "dose_form_fr": "Formulations orales homologuées (DailyMed) : comprimés de 25 mg et 100 mg (indications lèpre/dermatite herpétiforme uniquement). Schémas observés dans la littérature (à titre purement factuel, jamais prescriptif) : 1,5 mg/kg/j avec méthylprednisolone dans un ECR sur la pemphigoïde bulleuse (PMID 28494097) et 50 mg/j en prophylaxie du VIH/PCP (PMID 7658056, arrêté pour surmortalité). Aucun schéma posologique de longévité n'est validé chez l'humain.",
  "dose_form_en": "FDA-labeled oral forms (DailyMed): 25 mg and 100 mg tablets (leprosy and dermatitis herpetiformis only). Strictly observed published trial regimens (informational only, never dosing guidance): 1.5 mg/kg/day adjunctively in a bullous pemphigoid RCT (PMID 28494097) and 50 mg/day in an AIDS PCP prophylaxis RCT halted early for excess mortality (PMID 7658056). No validated longevity or neuroprotection regimen exists in humans.",
  "safety_fr": "Contre-indication FDA : hypersensibilité à la dapsone/sulfones. Précautions majeures : déficit en G6PD (hémolyse sévère), méthémoglobinémie congénitale ou acquise (2e cause NPDS US 2019-2025, 26 %, PMID 42684203), anémie sévère non traitée, agranulocytose/aplasie (cas mortels). Syndrome d'hypersensibilité (DHS/DRESS/SJS-TEN) : prévalence 1,4 %, létalité 9,9 % (PMID 22307940), fortement lié à HLA-B*13:01 (OR méta-analyse 61,86, PMID 42594150). Surveillance : NFS hebdomadaire (mois 1), mensuelle (mois 2-6), puis semestrielle ; G6PD, HLA-B*13:01 (ascendance asiatique), bilan hépatique, DFGe, K+ (ionogramme initial), méthémoglobinémie par co-oxymétrie. Piège majeur : HbA1c faussement basse chez 90 % (27/30) des patients (PMID 42158211) ; préférer la fructosamine. Pas de signal lipidique établi.",
  "safety_en": "FDA contraindication: hypersensitivity to dapsone or sulfones. Major warnings: G6PD deficiency (severe hemolysis), methemoglobinemia (#2 US NPDS cause 2019-2025, 26%, PMID 42684203), untreated severe anemia, and rare fatal agranulocytosis/aplastic anemia. Dapsone hypersensitivity syndrome (DHS/DRESS/SJS-TEN) occurs in 1.4% with 9.9% fatality (PMID 22307940), strongly linked to HLA-B*13:01 (meta-analysis OR 61.86, PMID 42594150; 23.5% allele-negative in older Nepali cases). Physician monitoring: baseline G6PD, HLA-B*13:01 (especially Asian ancestry), LFTs, eGFR, baseline CMP/K+, and CBC weekly (month 1), monthly (months 2-6), then semi-annually, plus co-oximetry methemoglobin. Major longevity pitfall: falsely low HbA1c in 90% (27/30) of users (PMID 42158211); use fructosamine or CGM instead. No established lipid signal on label.",
  "human_evidence_fr": "Aucun ECR ne démontre d'effet sur la longévité, la durée de vie en bonne santé ou Alzheimer. Une étude observationnelle récente (PMID 43130612, 2026) rapporte une prévalence réduite d'Alzheimer chez les résidents sous dapsone de la cohorte fermée de Sorokdo (n=2 186 ; PR poolé 0,34 ; IC95 % 0,29-0,40) et +4,00 points MMSE dans une série rétrospective (n=30, avec cimétidine), tout en soulignant que cela ne prouve pas l'efficacité (les tendances de mortalité NHIS concernent d'autres molécules, non ajustées). À l'inverse, une étude antérieure n'a trouvé aucun effet protecteur contre Alzheimer ni la neurotoxicité Aβ (PMID 10426143, 1999). De plus, un ECR VIH/SIDA (n=196) a été stoppé pour surmortalité (42 % vs 21 % ; à 18 mois 53,1 % vs 24,6 %, p<0,003 ; interaction négative zidovudine ; PMID 7658056).",
  "human_evidence_en": "No RCT has established efficacy for human lifespan, healthspan, or Alzheimer's disease (AD). A 2026 analysis (PMID 43130612) reports lower AD diagnosis prevalence among dapsone-dispensed residents in the closed Sorokdo leprosy cohort (n=2,186; pooled PR 0.34, 95% CI 0.29-0.40) and +4.00 MMSE points in a retrospective cimetidine-enabled case series (n=30), while explicitly noting these data do not establish efficacy (the NHIS mortality trends reflect other drugs and are unadjusted). Conversely, Endoh et al. (1999, PMID 10426143) found no protection against AD prevalence or Aβ neurotoxicity. Critically, an RCT in 196 AIDS patients halted early for excess mortality (42% vs. 21%; 18-mo 53.1% vs. 24.6%, p<0.003; negative zidovudine interaction; PMID 7658056).",
  "pk_liver_fr": "Absorption orale rapide et quasi complète (Tmax 4-8 h), état d'équilibre atteint après au moins 8 jours. Demi-vie d'élimination plasmatique très variable (10-50 h, moyenne ~28 h) ; excrétion urinaire ~85 % sous forme de métabolites hydrosolubles (DailyMed). Métabolisme hépatique dual : N-acétylation polymorphe par NAT2 (voie de détoxification) vs N-oxydation CYP-dépendante (prédominance CYP2C19 avec contribution mineure CYP2B6/2D6/3A4 in vitro ; CYP2C9/3A4 aussi évoqués) produisant la dapsone hydroxylamine (DDS-NHOH), responsable de la méthémoglobinémie et de l'hémolyse. L'hépatite idiosyncrasique (souvent liée au DHS) accroît nettement le risque létal (PMID 22307940) et impose un suivi des transaminases.",
  "pk_liver_en": "Rapid, nearly complete oral absorption (Tmax 4-8 h); steady state requires at least 8 daily doses. Plasma elimination half-life varies widely (10-50 h, mean ~28 h), with ~85% urinary recovery as water-soluble metabolites (DailyMed). Dual hepatic metabolism balances polymorphic NAT2 N-acetylation (detoxifying) against CYP-mediated N-oxidation (predominantly CYP2C19 with minor CYP2B6/2D6/3A4 contributions in human microsome-erythrocyte assays; CYP2C9/3A4 also cited in literature) forming dapsone hydroxylamine (DDS-NHOH), which drives methemoglobinemia and hemolysis. Idiosyncratic hepatitis (especially in DHS) increases fatality risk (PMID 22307940); monitor LFTs closely.",
  "pmids": [
    "43130612",
    "42594150",
    "42684203",
    "42158211",
    "29541744",
    "22307940",
    "10426143",
    "7658056"
  ],
  "refs": [
    {
      "label": "FDA/DailyMed — Dapsone Tablets (Oral Label)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=839d7440-ba0e-4c56-b648-d374b155cf03"
    },
    {
      "label": "PubMed 43130612 — Lee JH (2026) NHIS & Sorokdo Cohort",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43130612/"
    },
    {
      "label": "PubMed 42594150 — Rsjb Rana D (2026) HLA-B*13:01 Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42594150/"
    },
    {
      "label": "PubMed 42158211 — Chandran T (2026) Discordantly Low HbA1c",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42158211/"
    },
    {
      "label": "PubMed 22307940 — Lorenz M (2012) DHS Systematic Review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22307940/"
    },
    {
      "label": "PubMed 7658056 — Salmon-Ceron D (1995) AIDS PCP RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7658056/"
    }
  ]
}
```