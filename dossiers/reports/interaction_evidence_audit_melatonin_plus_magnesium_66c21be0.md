<!-- task_key=interaction_evidence_audit:melatonin_plus_magnesium | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Melatonin + Magnesium

**Verdict:** `SYNERGY` | **Severity:** `1` (mild / benign complementary profile in healthy adults)

### 1. Pharmacokinetic (PK) Interaction Check
No clinically relevant adverse PK interaction between oral melatonin and magnesium is documented in humans.
- **Metabolism:** Exogenous melatonin has extensive hepatic first-pass clearance (oral bioavailability ~15% [9–33%], immediate-release Tmax ~50 min, T1/2 ~45 min; Harpsøe et al., 2015, PMID `26008214`). Exposure is influenced by age, feeding, smoking, caffeine, oral contraceptives, and CYP1A2 inhibition (notably fluvoxamine). Magnesium ions are not CYP1A2/CYP2C19 substrates or inhibitors.
- **Absorption & chelation:** Melatonin is an uncharged lipophilic indoleamine lacking a classic divalent-cation chelation motif (unlike tetracyclines, fluoroquinolones, bisphosphonates, or levothyroxine), with no documented chelation penalty when co-administered with magnesium.

### 2. Pharmacodynamic (PD) Mechanisms
The combination engages non-overlapping sleep-regulating pathways:
- **Circadian signaling (Melatonin):** Suprachiasmatic MT1/MT2 receptor agonism shortens sleep-onset latency (SOL) and reinforces dark-phase timing.
- **Neural excitability (Magnesium):** Physiological NMDA receptor antagonism and GABAergic modulation dampen CNS/neuromuscular excitability. In elderly primary insomnia, oral magnesium (500 mg/day, 8 weeks) raised endogenous serum melatonin (p = 0.007) and lowered serum cortisol (p = 0.008; Abbasi et al., 2012, PMID `23853635`).

### 3. Human Clinical Evidence
- **Direct dual-active RCT:** Carlos et al. (2024, *Chronobiol Int*, PMID `38745424`) conducted a double-blind crossover RCT (n = 35; 4 weeks, 7-day washout) using **1.9 mg melatonin + 200 mg elemental Mg** in coffee pods vs placebo before sleep. Sleep efficiency, latency, total sleep time, awakening time, movement index, and PSQI favored the supplement (p < 0.05), though average final PSQI stayed > 5 (still poor sleep quality) and the coffee-pod matrix limits generalizability.
- **Multi-ingredient RCTs (confounded by co-actives):**
  - Rondanelli et al. (2011, *J Am Geriatr Soc*, PMID `21226679`): n = 43 older adults (78.3 ± 3.9 yr), 8 weeks, **5 mg melatonin + 225 mg Mg + 11.25 mg Zn** vs placebo. ΔPSQI between-group diff was 6.8 (95% CI 5.4–8.3, p < 0.001), with gains across all 4 LSEQ domains (p ≤ 0.005), SDQ, TST (p < 0.001), and SF-36 physical (p = 0.006).
  - Djokic et al. (2019, *Open Access Maced J Med Sci*, PMID `31850132`): n = 60 insomnia patients, 3 months, **1 mg melatonin + 175 mg liposomal MgO + B6/B12/folate** vs control. AIS improved from 14.93 ± 3.78 to 10.50 ± 4.21 vs 15.13 in controls (p = 0.000).
- **Stand-alone anchor evidence:**
  - *Melatonin:* PR melatonin meta-analysis (22 studies, n = 4,875; Maruani et al., 2023, PMID `37434463`) showed small-to-medium gains on sSOL (-6.30 min, p = 0.031), oSOL (-5.05 min, p < 0.001), and oSE (+1.91%, p = 0.043; ≥ 55 yr: +2.95%, p < 0.001).
  - *Magnesium:* Mah & Pitre (2021, PMID `33865376`; 3 RCTs, n = 151) found SOL -17.36 min (p = 0.0006), TST +16.06 min (NS), low-to-very-low certainty. Schuster et al. (2025, PMID `40918053`; n = 155, 250 mg elemental Mg bisglycinate) showed a modest ISI drop (-3.9 vs -2.3, p = 0.049, d = 0.2). Crucially, Lopresti (2026, *J Diet Suppl*, PMID `42661485`; 12 stand-alone RCTs) rated evidence inconsistent and low-to-very-low certainty, advising against routine insomnia use.
- **Evidence gap:** **No 2×2 factorial RCT** compares melatonin, magnesium, both together, and placebo; true *supra-additive* synergy remains unproven.

### 4. Safety, Limits & Rx Precautions (Physician/Pharmacist Discussion Only)
- **Tolerability:** Controlled reviews report mostly mild, short-lived melatonin AEs—drowsiness, headache, dizziness (Menczel Schrire et al., 2022, PMID `34923676`, ≥ 10 mg, 4 low-RoB RCTs: AEs RR 1.40, p < 0.001; SAEs NS RR 0.88; Foley & Steel, 2019, PMID `30670284`). Avoid driving within 5 h of melatonin. Supplemental Mg can cause osmotic GI effects (diarrhea, cramping) above ULs: **250 mg/day** (EU SCF/EFSA) and **350 mg/day** (NIH ODS adults; dietary Mg excluded).
- **EU claim benchmark:** Authorized claim for melatonin covers **1 mg** near bedtime for sleep onset (0.5 mg for jet lag); long-term safety data remain limited (NIH NCCIH).
- **Consult a physician or pharmacist before use** in renal impairment (hypermagnesemia risk), pregnancy/breastfeeding, autoimmune disorders, pediatric use, or with any **Rx medication**—anticoagulants/antiplatelets, CNS depressants, antihypertensives, hypoglycemics, immunosuppressants, anticonvulsants, CYP1A2 inhibitors (e.g., fluvoxamine), or Mg-chelated drugs (levothyroxine, fluoroquinolones, tetracyclines, bisphosphonates).

```json
{
  "id": "melatonin_plus_magnesium",
  "pair_a": "Melatonin",
  "pair_b": "Magnesium",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Mélatonine + Magnésium",
  "name_en": "Melatonin + Magnesium",
  "subtitle_fr": "Duo OTC complémentaire pour le sommeil, sans interaction PK défavorable connue (preuve factorielle absente).",
  "subtitle_en": "Complementary OTC sleep pairing with no known adverse PK interaction (factorial synergy trial still lacking).",
  "verdict_fr": "Synergie fonctionnelle plausible (sévérité 1, risque faible). Aucune interaction pharmacocinétique défavorable (CYP, P-gp, UGT ou chélation) n'est documentée entre la mélatonine et le magnésium. Trois essais randomisés associant les deux actifs (dont deux avec zinc ou vitamines B) rapportent des améliorations subjectives du sommeil par rapport au placebo ou au témoin, mais aucun essai factoriel 2×2 ne prouve une synergie supra-additive. La certitude globale des preuves pour le magnésium seul reste faible à très faible.",
  "verdict_en": "Plausible complementary synergy (severity 1, benign profile). No adverse pharmacokinetic interaction (CYP, P-gp, UGT, or chelation) is documented between melatonin and magnesium. Three randomized trials combining both agents (two including zinc or B-vitamins) report improved subjective sleep outcomes versus placebo or control, yet no 2×2 factorial trial confirms supra-additive synergy. Overall certainty for stand-alone oral magnesium in insomnia remains low to very low.",
  "mechanism_fr": "Mécanismes pharmacodynamiques distincts et complémentaires. La mélatonine exogène active les récepteurs circadiens MT1/MT2 du noyau suprachiasmatique et raccourcit la latence d'endormissement (biodisponibilité orale ~15 %, Tmax ~50 min, T1/2 ~45 min ; PMID 26008214). Le magnésium (Mg²⁺) agit comme antagoniste physiologique des récepteurs NMDA et modulateur GABAergique, réduisant l'excitabilité neuronale ; chez le sujet âgé, il a été associé à une hausse de la mélatonine sérique (p=0,007) et une baisse du cortisol (p=0,008 ; PMID 23853635). Aucune chélation ni compétition métabolique CYP1A2/CYP2C19 notable n'est établie entre les deux molécules.",
  "mechanism_en": "Distinct, complementary pharmacodynamic pathways. Exogenous melatonin activates suprachiasmatic MT1/MT2 circadian receptors to shorten sleep-onset latency (oral bioavailability ~15%, Tmax ~50 min, T1/2 ~45 min; PMID 26008214). Magnesium (Mg²⁺) acts as a physiological NMDA receptor antagonist and GABAergic modulator dampening neural excitability; in older adults, supplementation was linked to higher serum melatonin (p=0.007) and lower cortisol (p=0.008; PMID 23853635). No clinically relevant chelation or CYP1A2/CYP2C19 metabolic competition between the two agents is established.",
  "clinical_evidence_fr": "En association directe, un essai croisé en double aveugle (n=35, 4 sem., 1,9 mg mélatonine + 200 mg Mg élémentaire en dosettes café vs placebo) a amélioré le PSQI, l'efficacité et la latence (p<0,05), bien que le PSQI moyen soit resté >5 (PMID 38745424). Deux essais multi-ingrédients montrent aussi des gains : 5 mg mélatonine + 225 mg Mg + 11,25 mg Zn (8 sem., n=43 âgés ; écart PSQI 6,8, p<0,001 ; PMID 21226679) et 1 mg mélatonine + 175 mg MgO liposomal + vitamines B (3 mois, n=60 ; AIS 10,50 vs 15,13, p=0,000 ; PMID 31850132). En monothérapie, la mélatonine LP a un effet faible à modéré (latence -6,3 min ; PMID 37434463) ; pour le magnésium, la latence baisse (-17,4 min, n=151 ; PMID 33865376) mais la revue 2026 (12 ECR) juge la preuve incohérente et de faible certitude (PMID 42661485).",
  "clinical_evidence_en": "In a direct double-blind crossover RCT (n=35, 4 wk, 1.9 mg melatonin + 200 mg elemental Mg via coffee pods vs placebo), PSQI, efficiency, and latency improved (p<0.05), though mean PSQI stayed >5 (PMID 38745424). Two multi-ingredient trials also showed gains: 5 mg melatonin + 225 mg Mg + 11.25 mg Zn (8 wk, n=43 elderly; PSQI diff 6.8, p<0.001; PMID 21226679) and 1 mg melatonin + 175 mg liposomal MgO + B-vitamins (3 mo, n=60; AIS 10.50 vs 15.13, p=0.000; PMID 31850132). Alone, PR melatonin yields small-to-medium effects (sSOL -6.30 min; PMID 37434463), while Mg cuts SOL (-17.36 min, n=151; PMID 33865376) yet a 2026 review of 12 RCTs rates evidence inconsistent and low certainty (PMID 42661485).",
  "guidance_fr": "Tolérance globalement favorable chez l'adulte sain à court terme : effets mineurs possibles liés à la mélatonine (somnolence, céphalées, vertiges ; éviter la conduite dans les 5 h) et digestifs pour le magnésium au-delà des limites d'apports supplémentaires (UL SCF/EFSA : 250 mg/j ; UL NIH ODS adulte : 350 mg/j). La mélatonine bénéficie dans l'UE d'une allégation autorisée à 1 mg au coucher pour l'endormissement, mais les données au long cours restent limitées. Consulter un médecin ou pharmacien avant usage en cas d'insuffisance rénale (risque d'hypermagnésémie), de grossesse/allaitement, de maladie auto-immune, ou de traitement sur ordonnance (anticoagulants, sédatifs SNC, antihypertenseurs, antidiabétiques, immunosuppresseurs, antiépileptiques, inhibiteurs CYP1A2 dont fluvoxamine, ou médicaments chélatés par le magnésium comme lévothyroxine/antibiotiques).",
  "guidance_en": "Short-term tolerability is generally favorable in healthy adults: possible mild melatonin effects (drowsiness, headache, dizziness; avoid driving for 5 h) and osmotic GI effects if supplemental magnesium exceeds established upper limits (SCF/EFSA UL: 250 mg/day; NIH ODS adult UL: 350 mg/day). In the EU, melatonin holds an authorized health claim at 1 mg near bedtime for sleep onset, though long-term safety data remain limited. Discuss with a physician or pharmacist before use in renal impairment (hypermagnesemia risk), pregnancy/breastfeeding, autoimmune disease, or alongside prescription drugs (anticoagulants, CNS depressants, antihypertensives, diabetes agents, immunosuppressants, anticonvulsants, CYP1A2 inhibitors such as fluvoxamine, or Mg-chelated drugs like levothyroxine/antibiotics).",
  "pmids": [
    "38745424",
    "21226679",
    "31850132",
    "23853635",
    "33865376",
    "42661485",
    "37434463",
    "26008214"
  ],
  "refs": [
    {
      "label": "Carlos et al. (2024) Chronobiol Int — Melatonin + Mg crossover RCT (PMID 38745424)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38745424/"
    },
    {
      "label": "Rondanelli et al. (2011) J Am Geriatr Soc — Melatonin + Mg + Zn RCT (PMID 21226679)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21226679/"
    },
    {
      "label": "Mah & Pitre (2021) BMC Complement Med Ther — Mg insomnia meta-analysis (PMID 33865376)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33865376/"
    },
    {
      "label": "Lopresti (2026) J Diet Suppl — Oral Mg sleep RCT systematic review (PMID 42661485)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42661485/"
    },
    {
      "label": "Maruani et al. (2023) J Sleep Res — PR melatonin insomnia meta-analysis (PMID 37434463)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37434463/"
    },
    {
      "label": "NIH NCCIH — Melatonin: What You Need To Know",
      "url": "https://www.nccih.nih.gov/health/melatonin-what-you-need-to-know"
    }
  ]
}
```