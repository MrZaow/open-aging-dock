<!-- task_key=generics_evidence_audit:nicergoline_mild_to_moderate_dementia | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Nicergoline (Mild-to-Moderate Dementia) — Rx Only

**Verdict: TIER_3** — Restricted legacy symptomatic agent; unsupported for healthy longevity or primary dementia prevention. *Physician-discussion summary only — never personal dosing or self-medication advice.*

### 1. Landmark Human Clinical Evidence
- **Cochrane Review (PMID 11687175, Fioravanti & Flicker 2001):** 14 double-blind RCTs (completers-only analyses): SCAG (n=814) MD -5.18 [-8.03, -2.33] on a 133-pt scale; 12-mo MMSE (n=261) MD +2.86 [0.98, 4.74]; CGI (n=921) Peto OR 3.33 [2.50, 4.43]; AE odds (n=1,427) OR 1.51 [1.10, 2.07]. Critically, **ADAS-Cog in Alzheimer's disease (n=342) was non-significant**: -1.64 [-4.62, 1.34]. Caveats: outdated diagnostic criteria, attrition bias risk, underpowered AD subgroup, no modern MCI or cholinesterase-inhibitor combination trials.
- **Core RCTs:** Battaglia 1989 (PMID 2646350, n=315, 6 mo: SCAG diff 5.5 at 3 mo, 9.8 [7.8–11.8] at 6 mo); Saletu 1995 (PMID 7604138, n=112, 8 wk SDAT/MID: improved CGI/MMSE/SCAG); Herrmann 1997 (PMID 8997547, n=136 ITT, 6 mo multi-infarct dementia: SCAG/MMSE p<0.01); Nappi 1997 (PMID 27519492, n=108, 12 mo: SCAG improved, MMSE maintained, global p<0.001); Bès 1999 (PMID 10210912, n=72, 24 mo leukoaraiosis pilot: slower decline on memory/attention, unchanged CT Rezek score).
- **Recent & Counter-Evidence:** Dang 2024 Bayesian NMA (PMID 39239652, 194 VaD RCTs, 21 drugs) ranked nicergoline top-5 for ADL, not MMSE or AE safety. Takemoto 2020 / ODAP (PMID 32568205, n=33; n=9 nicergoline) found no significant improvement in AD depression (GDS) or apathy (AS). Perez 2025 (PMID 41155541) challenges α1A-AR blockade, arguing α1A-AR *activation* mediates neuroprotection. No healthy-adult longevity or prevention RCTs exist.

### 2. Observed Trial Regimens (Informational Only)
Landmark dementia and leukoaraiosis RCTs studied oral **30 mg twice daily (60 mg/day)** for 8 weeks to 24 months (PMID 2646350, 7604138, 8997547, 27519492, 10210912); ODAP observed mean **14.5 mg/day** over 3 months (PMID 32568205). Not personal dosing advice.

### 3. Pharmacokinetics & CYP2D6 Liability
PubChem CID 34040 (C24H26BrN3O3, MW 484.4 g/mol). In humans (Böttiger 1996, PMID 8971425, n=15, single oral 30 mg), nicergoline rapidly hydrolyzes to **MMDL**, then undergoes **CYP2D6**-mediated N-demethylation (not CYP2C19) to **MDL**. In CYP2D6 poor metabolizers (n=5 vs 10 extensive), MMDL Cmax increased ~6-fold (59 → 356 nmol/L) and AUC ~73-fold (144 → 10,512 nmol·h/L), with MDL undetectable. Strong CYP2D6 inhibitors or poor-metabolizer genotypes require physician caution; verify renal/hepatic adjustments in local SmPC.

### 4. Safety, Lab Monitoring & Contraindications
- **RCT Tolerability (Fioravanti 2014, PMID 25079927, 29 RCTs):** AE RR 1.05 (0.93–1.20), SAE RR 0.85 (0.50–1.45), withdrawal RR 0.92 (0.70–1.21), lower anxiety (p=0.01), non-significant trend toward hypotension/hot flushes, and zero fibrosis/ergotism reported inside those trials (duration limits rare-event capture).
- **Rare Serious Signals:** Chronic bibasilar pleural thickening/effusion in 4 long-term nicergoline patients, slowly improving post-withdrawal (Pfitzenmeyer 1996, PMID 8793465); Prescrire Int 2013 (PMID 24600729) includes nicergoline in ergot cardiac-valvulopathy vigilance (5-HT2B/β-arrestin nuance noted in Zajdel 2015, PMID 25712664); biopsy-proven acute interstitial nephritis (Kim 2002, PMID 12372954).
- **Monitoring:** Orthostatic BP, HR/ECG, eGFR/creatinine, electrolytes (K+), ESR/CRP, CBC/eosinophils if fever/rash, label-guided uric acid, plus chest imaging or echocardiography for cardiopulmonary symptoms/murmurs.
- **Contraindications (confirm local SmPC):** Ergot hypersensitivity, recent acute MI, acute hemorrhage, severe bradycardia, marked orthostatic hypotension, prior ergot fibrosis; interaction caution with antiplatelets/anticoagulants, antihypertensives, and strong CYP2D6 inhibitors.

### 5. Regulatory & Off-Label Status
- **US FDA:** Never approved (openFDA drugsfda query returned 404).
- **EU / EMA:** Ergot-derivatives class restriction over fibrosis/ergotism concerns (Saletu 2014, PMID 25243157; EMA referral active).
- **Off-Label Status:** Retained as Rx in selected national markets (Sermion/generics) for cognitive/vascular labels; off-label/unapproved worldwide for healthy longevity, primary prevention, or anti-aging cognition.

```json
{
  "id": "nicergoline_mild_to_moderate_dementia",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Nicergoline (démence légère à modérée)",
  "name_en": "Nicergoline (Mild-to-Moderate Dementia)",
  "subtitle_fr": "Dérivé d'ergot hors brevet — signal symptomatique ancien, usage restreint (Rx)",
  "subtitle_en": "Off-patent ergot derivative — legacy symptomatic signal, restricted use (Rx)",
  "verdict_fr": "TIERS 3 — Signal symptomatique ancien en démence vasculaire/mixte, mais ADAS-Cog non significatif en Alzheimer, restrictions EMA et aucun essai de longévité.",
  "verdict_en": "TIER 3 — Legacy symptomatic signal in vascular/mixed dementia, but non-significant ADAS-Cog in Alzheimer's, EMA restrictions, and zero longevity trials.",
  "profile_fr": "La nicergoline (Sermion, génériques hors brevet) est un dérivé semi-synthétique de l'ergot (acide d-lumilysergique, bromonicotinate) développé dans les années 1970. Son profil pharmacologique est multi-cibles : antagonisme des récepteurs α1-adrénergiques (vasodilatation), modulation cholinergique/catécholaminergique, inhibition de l'agrégation plaquettaire et effets métaboliques/antioxydants décrits en préclinique. Une revue mécanistique récente (2025) conteste toutefois le blocage α1A-AR comme cible de neuroprotection. Non approuvée par la FDA américaine et restreinte au niveau européen (saisine EMA sur les dérivés de l'ergot), elle n'a aucune indication validée en prévention ou en longévité saine. Synthèse destinée uniquement au dialogue médecin-patient.",
  "profile_en": "Nicergoline (Sermion, off-patent generics) is a semi-synthetic ergot derivative (d-lumilysergic acid bromonicotinate) introduced in the 1970s. It exhibits multi-target pharmacology: α1-adrenoceptor antagonism (vasodilation), cholinergic/catecholaminergic modulation, antiplatelet activity, and preclinical metabolic/antioxidant effects. However, a 2025 mechanistic review challenges α1A-AR blockade as a neuroprotective strategy. Never approved by the US FDA and restricted under the EMA ergot-derivatives referral, it holds no approved indication for healthy longevity, primary prevention, or normal cognitive aging. Strictly a physician-discussion summary—never personal dosing or self-medication advice.",
  "dose_form_fr": "Comprimés oraux Rx (génériques et Sermion dans les pays où l'AMM subsiste). Schémas observés uniquement dans les essais cliniques historiques publiés (aucune posologie personnelle recommandée) : 30 mg deux fois par jour (60 mg/jour) pendant 8 semaines à 24 mois dans les essais pivots de démence légère à modérée et de leucoaraïose ; moyenne de 14,5 mg/jour sur 3 mois dans l'essai japonais ODAP (apathie/dépression Alzheimer, négatif). Toute évaluation thérapeutique relève exclusivement d'un médecin prescripteur selon l'AMM et le RCP nationaux en vigueur.",
  "dose_form_en": "Rx oral tablets (Sermion and generics where national marketing authorization persists). Regimens strictly as observed in published clinical trials (not personal dosing advice): 30 mg twice daily (60 mg/day) for 8 weeks to 24 months in landmark mild-to-moderate dementia and leukoaraiosis trials; mean 14.5 mg/day for 3 months in the Japanese ODAP Alzheimer's apathy/depression study (negative). Any clinical consideration rests solely with a licensed physician consulting national prescribing labels (SmPC).",
  "safety_fr": "Contre-indications de classe et de RCP à vérifier : hypersensibilité aux dérivés de l'ergot, infarctus aigu récent, hémorragie aiguë, bradycardie sévère, hypotension orthostatique marquée, antécédent de fibrose sous ergot, interactions avec antiagrégants/anticoagulants, antihypertenseurs et inhibiteurs puissants du CYP2D6. La méta-analyse BMJ Open 2014 (29 ECR) montre une tolérance globale proche du placebo sans fibrose ni ergotisme signalés à court/moyen terme (légère hausse non significative d'hypotension/bouffées vasomotrices). Mais des risques rares graves existent : pleurésie/épaississement pleural chronique (4 cas sous nicergoline), vigilance valvulopathie (Prescrire 2013) et néphrite interstitielle aiguë (1 cas). Suivi médical : tension artérielle (orthostatique), ECG/FC, DFGe/créatinine, électrolytes (K+), VS/CRP, uricémie selon RCP, imagerie/échocardiographie si symptômes cardiopulmonaires.",
  "safety_en": "Class/label contraindications to verify against national SmPC: ergot hypersensitivity, recent acute MI, acute hemorrhage, severe bradycardia, marked orthostatic hypotension, prior ergot-related fibrosis, and interactions with antiplatelets/anticoagulants, antihypertensives, or strong CYP2D6 inhibitors. The 2014 BMJ Open meta-analysis (29 RCTs) found placebo-like short/medium-term tolerability with no fibrosis or ergotism reported (non-significant trend toward hypotension/hot flushes). However, rare serious signals persist: chronic pleural thickening/effusion (4 nicergoline cases), cardiac valvulopathy vigilance (Prescrire 2013), and biopsy-proven acute interstitial nephritis (1 case). Suggested physician-led monitoring: BP/orthostasis, HR/ECG, eGFR/creatinine, electrolytes (K+), ESR/CRP, label-directed uric acid, and chest imaging/echo if cardiopulmonary symptoms arise.",
  "human_evidence_fr": "Revue Cochrane 2001 (14 ECR en double aveugle, analyses sur compléteurs uniquement) : amélioration sur l'échelle SCAG (n=814 ; -5,18 pts [-8,03 ; -2,33]), le MMSE à 12 mois (n=261 ; +2,86 [+0,98 ; +4,74]) et l'impression clinique globale (n=921 ; Peto OR 3,33 [2,50 ; 4,43]), mais risque d'effets indésirables accru (n=1 427 ; OR 1,51 [1,10 ; 2,07]). En revanche, l'ADAS-Cog dans la maladie d'Alzheimer n'est pas significatif (n=342 ; -1,64 [-4,62 ; 1,34]). ECR pivots : Battaglia 1989 (n=315, 6 mois), Herrmann 1997 (n=136 ITT, démence multi-infarctus) et Nappi 1997 (n=108, 12 mois). Méta-analyse en réseau 2024 (194 ECR, démence vasculaire) : top 5 pour les activités quotidiennes (ADL), pas pour le MMSE ni la tolérance. Essai ODAP 2020 négatif sur dépression/apathie Alzheimer. Aucun essai moderne en TCL (MCI), en longévité ou en prévention primaire.",
  "human_evidence_en": "2001 Cochrane review (14 double-blind RCTs, completers-only analyses): improved SCAG (n=814; -5.18 pts [-8.03, -2.33]), 12-month MMSE (n=261; +2.86 [0.98, 4.74]), and global clinical impression (n=921; Peto OR 3.33 [2.50, 4.43]), alongside modestly higher AE risk (n=1,427; OR 1.51 [1.10, 2.07]). Critically, ADAS-Cog in Alzheimer's disease was non-significant (n=342; -1.64 [-4.62, 1.34]). Landmark RCTs include Battaglia 1989 (n=315, 6 mo), Herrmann 1997 (n=136 ITT, multi-infarct dementia), and Nappi 1997 (n=108, 12 mo). A 2024 Bayesian NMA (194 VaD RCTs) ranked nicergoline top-5 for ADL but not MMSE or safety. The 2020 ODAP study was negative for AD depression/apathy. No modern MCI, cholinesterase-inhibitor combination, prevention, or longevity trials exist.",
  "pk_liver_fr": "Molécule PubChem CID 34040 (C24H26BrN3O3 ; masse molaire 484,4 g/mol). Chez l'humain (Böttiger 1996, n=15, dose orale unique de 30 mg), la nicergoline est rapidement hydrolysée en MMDL (1-méthyl-10α-méthoxy-9,10-dihydrolysergol), puis N-déméthylée majoritairement par le CYP2D6 (non par le CYP2C19) en MDL (10α-méthoxy-9,10-dihydrolysergol). Le polymorphisme CYP2D6 modifie fortement l'exposition : chez les métaboliseurs lents (n=5 vs 10 métaboliseurs normaux), la Cmax de MMDL passe de 59 à 356 nmol/L (~6×) et l'ASC de 144 à 10 512 nmol·h/L (~73×), avec un MDL indétectable. Prudence face aux inhibiteurs puissants du CYP2D6 et vérification du RCP national pour l'insuffisance hépatique ou rénale sévère (constantes de demi-vie non extrapolées hors données sources vérifiées).",
  "pk_liver_en": "PubChem CID 34040 (C24H26BrN3O3; MW 484.4 g/mol). In humans (Böttiger 1996, n=15, single oral 30 mg dose), nicergoline undergoes rapid hydrolysis to MMDL (1-methyl-10α-methoxy-9,10-dihydrolysergol), followed by N-demethylation mediated mainly by CYP2D6 (not CYP2C19) to MDL (10α-methoxy-9,10-dihydrolysergol). CYP2D6 genetics dramatically alter exposure: in poor metabolizers (n=5 vs 10 extensive metabolizers), mean MMDL Cmax rose from 59 to 356 nmol/L (~6-fold) and AUC from 144 to 10,512 nmol·h/L (~73-fold), with MDL below quantitation. Strong CYP2D6 inhibitors warrant caution; clinicians should verify severe hepatic or renal impairment adjustments directly in national SmPC labels (half-life figures omitted where unverified from primary text fetched).",
  "pmids": [
    "11687175",
    "25079927",
    "2646350",
    "8997547",
    "27519492",
    "8971425",
    "8793465",
    "39239652"
  ],
  "refs": [
    {
      "label": "Cochrane Review — Fioravanti & Flicker 2001 (PMID 11687175)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11687175/"
    },
    {
      "label": "Safety Meta-Analysis — Fioravanti et al. 2014, BMJ Open (PMID 25079927)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25079927/"
    },
    {
      "label": "EMA Referral — Ergot Derivatives",
      "url": "https://www.ema.europa.eu/en/medicines/human/referrals/ergot-derivatives"
    },
    {
      "label": "VaD Bayesian NMA — Dang et al. 2024 (PMID 39239652)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39239652/"
    },
    {
      "label": "Human CYP2D6 PK — Böttiger et al. 1996 (PMID 8971425)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8971425/"
    },
    {
      "label": "PubChem CID 34040 — Nicergoline",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/34040"
    }
  ]
}
```