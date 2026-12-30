<!-- task_key=generics_evidence_audit:dipyridamole | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Dipyridamole (`TIER_3` — Targeted Rx Only, Unvalidated for Longevity)

> **Doctor-Discussion Summary Only (`rx: true`)**: Informational synthesis of published trials, labeled uses, PK, and safety monitoring for physician review. **Never** personal dosing or self-medication advice.

### 1. Regulatory & Off-Label Status
- **FDA-approved**: (1) oral **dipyridamole tablets** (adjunct to coumarin anticoagulants after cardiac valve replacement; standalone stroke use is off-label); (2) fixed-dose **ER dipyridamole 200 mg / aspirin 25 mg** (secondary prevention of ischemic stroke or TIA); (3) **IV dipyridamole** (myocardial perfusion stress imaging).
- **Off-label**: healthy aging/longevity, restless legs syndrome (RLS), chronic heart failure (CHF), and COVID-19. Zero human aging RCTs exist, and no NIA ITP mammalian lifespan benefit is established.

### 2. Landmark Human RCTs & Meta-Analyses
| Study / Review | Design & n | Observed Trial Regimen | Key Verified Outcome |
| :--- | :--- | :--- | :--- |
| **ESPS-2** (1996, PMID 8981292) | DB 2×2 RCT, n=6,602, stroke/TIA, 2 yr | ER-DP 200 mg BID ± ASA 25 mg BID vs placebo | Stroke −37% (combo, p<0.001), −16% (ER-DP, p=0.039), −18% (ASA, p=0.013). **No significant effect on death alone.** |
| **ESPRIT** (2006, PMID 16714187) | Open RCT, blinded audit, n=2,739, 3.5 yr | ASA 30–325 mg/d (median 75) ± DP 200 mg BID (83% ER) | Composite (vascular death/stroke/MI/major bleed): 13% vs 16% (**HR 0.80**, 0.66–0.98; ARR 1.0%/yr). Dropouts: 470 vs 184 (headache). |
| **Halkes IPD** (2008, PMID 18535024) | 5 RCTs, n=7,612, TIA/stroke | ASA+DP vs ASA alone | Composite **HR 0.82** (0.72–0.92); recurrent stroke **HR 0.78** (0.68–0.90) across risk strata. |
| **Cochrane** (2007, PMID 17636684) | 29 trials, n=23,019 | DP ± antiplatelet vs control | Vascular events **RR 0.88** (0.81–0.95; cerebral ischemia only). **Vascular death RR 0.99 (0.87–1.12) — null.** |
| **PRoFESS** (2008, PMID 18753638) | DB RCT, n=20,332, stroke, 2.5 yr | ASA 25/ER-DP 200 mg BID vs clopidogrel 75 mg/d | Recurrent stroke 9.0% vs 8.8% (**HR 1.01**, 0.92–1.11; non-inferiority missed). Major bleed 4.1% vs 3.6% (**HR 1.15**, 1.00–1.32); ICH **HR 1.42** (1.11–1.83). |

### 3. Exploratory Off-Label Trials
- **RLS** (2021, PMID 34137476): 2-wk DB crossover RCT (n=28), up to 300 mg/d (mean 217.8 ± 33.1 mg/d). IRLS 24.1→11.1 vs 23.7→18.7 placebo (p<0.001); PLM index 8.2 vs 28.1 (open pilot: PMID 29680437).
- **CHF** (2007, PMID 18049022): 1-yr open RCT (n=28, NYHA II–III), 75 or 300 mg/d; improved EF, LVSD, VO2max, and BNP dose-dependently — small, unreplicated.
- **Impaired LV** (2008, PMID 18758087): propensity analysis (n=254, EF <50%, 12 yr) found lower all-cause (HR 0.54, p=0.005) and cardiac mortality (HR 0.42, p=0.010); confounded observational data.
- **COVID-19** (2023, PMID 36716303): Aggrenox RCT (n=98) was **null** on severity and 28-d mortality (6.1% vs 10.2%, p=0.44).

### 4. PK, Hepatic Clearance & PPI Trap
Highly protein-bound; metabolized hepatically via glucuronidation (~80% parent / 20% monoglucuronide in plasma for ER capsules), with ~95% biliary/fecal excretion and partial enterohepatic recirculation; renal excretion is minimal (PMID 474151). Terminal half-life: ~10 h (IR tablets) and ~15.5 h (λz phase, ER-DP/ASA). Solubility is pH-dependent: under lansoprazole 30 mg/d (pH >4.0; n=20), IR tablets lost **53% bioavailability** and **57% Cmax** vs tartaric-acid-buffered ER capsules (PMID 15951475). **Formulations are not interchangeable.**

### 5. Contraindications & Physician Monitoring
- **Contraindications**: dipyridamole hypersensitivity; for **ASA/ER-DP**, also NSAID allergy and asthma/rhinitis/nasal polyps triad. Avoid ASA/ER-DP in **severe hepatic or renal insufficiency**.
- **Risks**: coronary steal/angina in severe CAD, unstable angina, or recent MI; hypotension; bleeding (higher ICH vs clopidogrel); vasodilatory headache; rare hepatitis/hepatic failure. Hold **48 h before** IV dipyridamole/adenosine stress testing.
- **Monitoring** (approved use): BP/HR, angina/bleeding symptoms, **CBC/Hb/platelets**, **LFTs**, **eGFR/creatinine**, **INR** (if on warfarin), plus standard vascular-risk **lipids and HbA1c** in stroke prevention.

### 6. `TIER_3` Verdict Rationale
Proven adjunct benefit for secondary stroke prevention (with aspirin) and plausible ENT1/ENT2 adenosinergic biology (RLS). However, **zero healthy-aging RCTs**, **null vascular death (Cochrane RR 0.99, n=23,019)**, missed non-inferiority vs clopidogrel with higher ICH (PRoFESS), and headache/coronary-steal risks preclude primary longevity use.

```json
{
  "id": "dipyridamole",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Dipyridamole",
  "name_en": "Dipyridamole",
  "subtitle_fr": "Antiagrégant ENT1/ENT2 & PDE — prévention secondaire AVC, hors-AMM longévité",
  "subtitle_en": "ENT1/ENT2 & PDE antiplatelet — secondary stroke prevention, off-label longevity",
  "verdict_fr": "Palier 3 — Rx ciblé (AVC/TIA), non validé pour la longévité",
  "verdict_en": "Tier 3 — Targeted Rx (stroke/TIA), unvalidated for longevity",
  "profile_fr": "Médicament sur ordonnance (Rx) agissant par inhibition de la recapture cellulaire d'adénosine (ENT1/ENT2) et inhibition des phosphodiestérases (AMPc/GMPc), produisant une action antiagrégante et vasodilatatrice coronaire. FDA : comprimés seuls en adjuvant des antivitamines K après remplacement valvulaire cardiaque ; forme IV pour scintigraphie de stress ; association fixe aspirine 25 mg / dipyridamole LP 200 mg pour la prévention secondaire de l'AVC ischémique ou AIT. Aucun essai clinique de longévité chez l'adulte sain ; l'usage géroscience, syndrome des jambes sans repos (SJSR) et insuffisance cardiaque est strictement hors-AMM (synthèse pour discussion médicale uniquement).",
  "profile_en": "Prescription (Rx) agent inhibiting cellular adenosine reuptake (ENT1/ENT2) and phosphodiesterases (cAMP/cGMP), producing antiplatelet and coronary vasodilator effects. FDA-approved uses: oral tablets as adjunct to coumarin anticoagulants after cardiac valve replacement; IV form for myocardial perfusion stress imaging; fixed-dose aspirin 25 mg / ER dipyridamole 200 mg for secondary prevention of ischemic stroke or TIA. Zero longevity RCTs in healthy adults; geroscience, restless legs syndrome (RLS), and heart failure uses are strictly off-label. Provided strictly as a doctor-discussion summary, not medical or dosing advice.",
  "dose_form_fr": "Schémas observés dans les essais cliniques et RCP (à titre informatif uniquement, jamais de conseil posologique personnel) : dipyridamole à libération prolongée (LP) 200 mg 2×/j avec aspirine 25 mg 2×/j (ESPS-2, PRoFESS) ou aspirine 30–325 mg/j (ESPRIT, médiane 75 mg/j). Dans les essais exploratoires SJSR (PMID 34137476), titration jusqu'à 300 mg/j (dose efficace moyenne 217,8 ± 33,1 mg/j). Dans l'essai pilote IC chronique (PMID 18049022), 75 ou 300 mg/j. Les gélules LP acidifiées (acide tartrique) ne sont pas interchangeables avec les comprimés standards à libération immédiate (perte de biodisponibilité de 53 % sous IPP, PMID 15951475).",
  "dose_form_en": "Observed clinical trial and labeled regimens (informational only — never personal dosing advice): extended-release (ER) dipyridamole 200 mg twice daily plus aspirin 25 mg twice daily (ESPS-2, PRoFESS) or aspirin 30–325 mg/day (ESPRIT, median 75 mg/day). Exploratory RLS crossover RCT (PMID 34137476) titrated up to 300 mg/day (mean effective dose 217.8 ± 33.1 mg/day). Small chronic HF RCT (PMID 18049022) tested 75 or 300 mg/day. Tartaric-acid-buffered ER capsules are NOT interchangeable with generic immediate-release tablets, whose bioavailability drops 53% under gastric acid suppression (PMID 15951475).",
  "safety_fr": "Contre-indications : hypersensibilité au dipyridamole (et pour l'association avec aspirine : allergie aux AINS, triade asthme/rhinite/polypose nasale). Précautions majeures : coronaropathie sévère, angor instable ou infarctus récent (risque de vol coronaire), hypotension artérielle, insuffisance hépatique ou rénale sévère (à éviter pour l'association). Risque hémorragique accru avec aspirine/anticoagulants (PRoFESS : hémorragies intracrâniennes HR 1,42 vs clopidogrel) et arrêts fréquents pour céphalées (ESPRIT : 470 vs 184). Élévations enzymatiques hépatiques/rare insuffisance hépatique rapportées. Suspendre 48 h avant test de stress à l'adénosine/dipyridamole IV. Suivi : TA, clinique angine/saignements, NFS/Hb, DFGe/créatinine, bilan hépatique, INR si AVK.",
  "safety_en": "Contraindications: hypersensitivity to dipyridamole (plus NSAID allergy and asthma/rhinitis/nasal polyps triad for fixed-dose aspirin/ER dipyridamole). Major cautions: severe coronary artery disease, unstable angina, or recent MI (coronary steal risk), hypotension, and avoiding ASA/ER-DP in severe hepatic or renal insufficiency. Bleeding risk rises with aspirin/anticoagulants (PRoFESS intracranial hemorrhage HR 1.42 vs clopidogrel), and vasodilatory headache drives discontinuations (ESPRIT: 470 vs 184). Hepatic enzyme elevations and rare hepatic failure reported. Hold 48 h before IV dipyridamole/adenosine stress testing. Monitoring: BP, bleeding/angina symptoms, CBC/Hb, eGFR/creatinine, LFTs, and INR if co-prescribed with warfarin.",
  "human_evidence_fr": "Aucun essai clinique humain sur le vieillissement ou la longévité en population saine. En prévention secondaire de l'AVC/AIT : ESPS-2 (n=6 602, PMID 8981292) réduit l'AVC de 37 % (LP-DP + aspirine) et 16 % (LP-DP seul) vs placebo, sans effet significatif sur la mortalité seule. ESPRIT (n=2 739, PMID 16714187) réduit le composite vasculaire (HR 0,80 ; IC 95 % 0,66–0,98) ; méta-analyse IPD (n=7 612, PMID 18535024) HR 0,82 (0,72–0,92). Revue Cochrane (29 essais, n=23 019, PMID 17636684) : aucun effet net sur la mortalité vasculaire (RR 0,99 ; 0,87–1,12). PRoFESS (n=20 332, PMID 18753638) : non-infériorité non atteinte vs clopidogrel (HR 1,01 ; 0,92–1,11), plus d'hémorragies majeures (4,1 % vs 3,6 %). Essais hors-AMM préliminaires : SJSR positif (n=28, PMID 34137476), IC chronique (n=28, PMID 18049022), COVID-19 négatif (n=98).",
  "human_evidence_en": "No human aging or lifespan RCTs exist in healthy adults. Secondary stroke/TIA prevention: ESPS-2 (n=6,602, PMID 8981292) lowered stroke risk by 37% (ASA+ER-DP) and 16% (ER-DP alone) vs placebo, with no significant effect on death alone. ESPRIT (n=2,739, PMID 16714187) lowered composite vascular events (HR 0.80, 95% CI 0.66–0.98); IPD meta-analysis (n=7,612, PMID 18535024) confirmed HR 0.82 (0.72–0.92). Cochrane review (29 trials, n=23,019, PMID 17636684) found no clear vascular death benefit (RR 0.99, 0.87–1.12). PRoFESS (n=20,332, PMID 18753638) missed non-inferiority vs clopidogrel (HR 1.01, 0.92–1.11) with more major bleeding (4.1% vs 3.6%). Small off-label trials: positive RLS crossover (n=28, PMID 34137476), pilot CHF (n=28, PMID 18049022), null COVID-19.",
  "pk_liver_fr": "Très forte liaison aux protéines plasmatiques. Métabolisme principalement hépatique par glucuronoconjugaison en monoglucuronide à faible activité (en plasma ~80 % molécule mère, 20 % glucuronide pour la forme LP). Excrétion quasi exclusivement biliaire et fécale (~95 % du métabolite glucuronoconjugué) avec cycle entéro-hépatique partiel ; élimination rénale négligeable. Cinétique multi-compartimentale : demi-vie terminale d'environ 10 h (comprimés standards) et phase terminale λz d'environ 15,5 h (gélule LP avec aspirine). Solubilité pH-dépendante : sous lansoprazole 30 mg/j (pH > 4,0), la biodisponibilité des comprimés classiques chute de 53 % et la Cmax de 57 % vs gélule LP tamponnée (PMID 15951475). Prudence hépatique : rares cas d'hépatite, ictère ou insuffisance hépatique.",
  "pk_liver_en": "Highly bound to plasma proteins. Primarily metabolized in the liver via glucuronidation to a low-activity monoglucuronide (in plasma for ER formulation: ~80% parent drug, 20% monoglucuronide). Excreted almost exclusively via bile into feces (~95% of glucuronide metabolite) with partial enterohepatic recirculation; renal excretion of unchanged drug is minimal. Multi-compartment elimination: terminal beta half-life ~10 h (oral IR tablets) and prolonged λz terminal phase ~15.5 h (ER-DP/ASA capsule). Absorption is pH-dependent: lansoprazole 30 mg/day (gastric pH >4.0) cut conventional IR tablet bioavailability by 53% and Cmax by 57% vs tartaric-acid-buffered ER capsule (PMID 15951475). Rare hepatic enzyme elevations, jaundice, hepatitis, and hepatic failure have been reported.",
  "pmids": [
    "8981292",
    "16714187",
    "18753638",
    "18535024",
    "17636684",
    "34137476",
    "18049022",
    "15951475"
  ],
  "refs": [
    {
      "label": "DailyMed — Dipyridamole Tablets (FDA Label)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=226099e2-70bb-4b9b-bb52-c20fbca2aec5"
    },
    {
      "label": "DailyMed — Aspirin / ER Dipyridamole 25/200 mg (FDA Label)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=111a4f6a-c3e4-43e2-8f0e-8c72f71cddb2"
    },
    {
      "label": "NCBI StatPearls — Dipyridamole (NBK554455)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK554455/"
    },
    {
      "label": "PubMed — ESPRIT RCT (PMID 16714187)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16714187/"
    },
    {
      "label": "PubMed — PRoFESS RCT (PMID 18753638)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18753638/"
    },
    {
      "label": "PubMed — Cochrane Review (PMID 17636684)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17636684/"
    }
  ]
}
```