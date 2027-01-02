<!-- task_key=generics_evidence_audit:piracétam_déclin_cognitif_après_pontage_coronarien | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Audit clinique : Piracétam (post-pontage coronarien)

> **Cadre (`rx: true`)** — Synthèse strictement destinée à la **discussion avec un médecin** (cardiologue, chirurgien cardiaque, anesthésiste ou neurologue). Aucun conseil de posologie ni d'automédication. Indication **hors AMM** en pontage aorto-coronarien (PAC) ; **non approuvé par la FDA**.

## Verdict : `TIER_3` (signal préliminaire, preuves insuffisantes)

Le piracétam (dérivé cyclique du GABA, ATC `N06BX03`) montre des signaux précoces favorables après PAC isolé sous CEC, mais les données restent **limitées, anciennes (2003–2011), centrées sur une seule équipe et sans critère fonctionnel à long terme**.

## 1. Essais cliniques vérifiés (NCBI PubMed)

| Étude (PMID) | Protocole observé | Résultats clés | Limites |
| :--- | :--- | :--- | :--- |
| **Uebelhack 2003** (`12806565`) | PAC isolé, n=64 hommes. **12 g IV** unique avant chirurgie vs NaCl. | J3 : moindre déclin global (`z = -0,46 ± 0,58` vs `-1,19 ± 0,72`, `p < 0,001`). | Cohorte masculine réduite, suivi J3. |
| **Szalma 2006** (`16996947`) | PAC, n=98 (50/48). **150 mg/kg/j IV** (300 mg/kg J0) J−1 à J+6, puis **12 g/j PO** jusqu'à S6. | 12 tests à S6 : **per-protocol `p = 0,041`** (`1,848`), **ITT non significatif `p = 0,064`** (`1,624`). | Échec en ITT, suivi 6 semaines. |
| **Holinski 2008** (`18971883`) | PAC isolé, n=120. **12 g IV** unique en début d'intervention. | 6 sous-tests SKT/ADAS à J3 : déclin moindre (`+0,06 → -0,65` vs `-0,06 → -1,38`, `p < 0,0005`). | Même équipe, suivi J3. |
| **Fang 2014** (`24396419`) | Méta-analyse de 2 ECR PAC (**n=184**, SKT). | 5 sous-tests améliorés à court terme (rappel images `WMD 0,91`/`0,74`, reconnaissance `0,82`, rappel verbal `0,87`, interférence `IC 95 % -5,69 à -1,23`, `p = 0,002`). | 2 petits essais courts seulement. |
| **Holinski 2011** (`21597409`) | Chirurgie **valvulaire** (n=88, CEC 110 min). **12 g IV** unique. | Même batterie SKT/ADAS à J3 : déclin identique (`p = 0,955`). | **Effet nul** hors PAC isolé. |

**Contexte élargi :**
- **Démence / cognition** (Cochrane `11405971`) : seule l'impression globale (CGIC) est positive (OR fixe `3,55`, IC 95 % `2,45–5,16`, `chi² = 20,8`), sans bénéfice cognitif spécifique (données non publiées et essais croisés). Une méta-analyse liée à l'industrie (Waegemans 2002, `12006732`) concluait positivement sur le CGIC.
- **AVC ischémique aigu** (Cochrane `22972044`, n=1002 ; PASS De Deyn 1997, `9412612`, n=927) : pas de gain fonctionnel démontré ; tendance non significative à une surmortalité précoce (`+31 %`, IC 95 % `-5 % à +81 %`), liée au déséquilibre initial de sévérité.
- **Revue CNS** (Malykh & Sadaie 2010, `20166767`) : aucun bénéfice durable dans le MCI ; signal péri-opératoire noté en PAC.

## 2. PK, surveillance biologique et sécurité

- **PK** : biodisponibilité orale ~100 % (Tmax 0,5–1 h à jeun), liaison protéique <10 %, demi-vie 4–6 h (prolongée chez le sujet âgé / insuffisant rénal). **Métabolisme hépatique négligeable** (pas d'interaction CYP attendue) ; élimination **rénale inchangée (>90–98 %)**.
- **Schémas étudiés (descriptifs)** : 12 g IV unique (`12806565`, `18971883`) ou 150 mg/kg/j IV (300 mg/kg J0) J−1 à J+6 puis 12 g/j PO jusqu'à S6 (`16996947`). Non validés en routine ni en prévention chronique.
- **Contre-indications (RCP UE)** : hypersensibilité aux pyrrolidones, **insuffisance rénale sévère (`ClCr < 20 mL/min`)**, **hémorragie cérébrale**, **chorée de Huntington**. Adaptation médicale dès `ClCr < 80 mL/min`.
- **Risque hémorragique** : inhibition plaquettaire (voie thromboxane A2) et baisse de 30–40 % du fibrinogène/vWF à fortes doses (4,8–9,6 g, `8457235`). Prudence en **chirurgie lourde** et sous **aspirine, P2Y12 ou anticoagulants** (systématiques après PAC).
- **Biologie à discuter** : **créatinine/DFG (ClCr)** régulier, **NFS/plaquettes**, **INR/TCA** si anticoagulation, bilan standard (ionogramme, transaminases) selon le terrain.

## 3. Statut réglementaire

- **UE (FR / BE)** : Rx (`rx: true`), indiqué surtout dans les **myoclonies corticales**. HAS (FR) : SMR **insuffisant** dans les troubles cognitifs mineurs liés à l'âge ; CBIP (BE) : preuves insuffisantes. **Hors AMM en PAC.**
- **États-Unis (FDA)** : **non approuvé** ; vente comme complément alimentaire **illégale**.
- **Conclusion** : sans confirmation multicentrique en ITT, avec un échec en chirurgie valvulaire et des précautions rénales/antiplaquettaires, classement **`TIER_3`**.

```json
{
  "id": "pirac_tam_d_clin_cognitif_apr_s_pontage_coronari",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Piracétam (post-pontage coronarien)",
  "name_en": "Piracetam (post-CABG cognition)",
  "subtitle_fr": "Dérivé cyclique du GABA (hors AMM en chirurgie cardiaque)",
  "subtitle_en": "Cyclic GABA derivative (off-label in cardiac surgery)",
  "verdict_fr": "Tier 3 — Signal précoce isolé, non confirmé à long terme",
  "verdict_en": "Tier 3 — Early isolated signal, unconfirmed long-term",
  "profile_fr": "Nootropique de prescription (ATC N06BX03) agissant sur la fluidité membranaire, la neurotransmission glutamatergique/cholinergique et la rhéologie microcirculatoire (déformabilité érythrocytaire). Évalué hors AMM pour atténuer le déclin cognitif postopératoire après pontage coronarien (PAC) sous CEC. En Europe, ses indications reconnues concernent surtout les myoclonies corticales (SMR insuffisant en France dans les troubles cognitifs liés à l'âge). Aux États-Unis, non approuvé par la FDA et illégal comme complément alimentaire. Synthèse strictement destinée à la discussion médicale.",
  "profile_en": "Prescription nootropic (ATC N06BX03) thought to modulate membrane fluidity, glutamatergic/cholinergic neurotransmission, and microvascular rheology (red-cell deformability). Studied off-label to attenuate postoperative cognitive decline after on-pump CABG. In Europe, approved clinical utility is centered on cortical myoclonus (French HAS rated minor age-related cognitive symptoms insufficient SMR). In the US, unapproved by the FDA and illegal to market as a dietary supplement. Strictly a doctor-discussion summary, not longevity advice.",
  "dose_form_fr": "Formes Rx (UE) : comprimés, solutions buvables et solutions injectables IV (hors AMM en PAC, non approuvé FDA). Schémas observés dans les essais uniquement — aucune recommandation posologique personnelle : perfusion IV unique de 12 g avant ou au début du PAC (Uebelhack 2003, Holinski 2008) ; ou IV 150 mg/kg/j (300 mg/kg à J0) de J−1 à J+6 suivie de 12 g/j PO jusqu'à S6 (Szalma 2006). Ces schémas hospitaliers élevés ne sont pas validés en routine ni en prévention chronique ; toute décision relève exclusivement d'une équipe médicale et d'un suivi de la fonction rénale.",
  "dose_form_en": "EU Rx formulations: oral tablets, oral solutions, and IV injectable solutions (off-label for CABG; not FDA-approved). Observed trial regimens ONLY — no personal dosing advice: single 12 g IV infusion prior to or at start of CABG (Uebelhack 2003, Holinski 2008); or 150 mg/kg/day IV (300 mg/kg on surgery day) from day −1 to day +6, followed by 12 g/day oral up to week 6 (Szalma 2006). These high-dose hospital protocols are unvalidated for routine care or long-term longevity use; any discussion belongs strictly with a prescribing physician.",
  "safety_fr": "Contre-indications formelles (RCP UE) : insuffisance rénale sévère (ClCr < 20 mL/min / stade terminal), hémorragie cérébrale, chorée de Huntington, hypersensibilité aux pyrrolidones. Prudence majeure en chirurgie lourde et sous antiagrégants/anticoagulants (aspirine, inhibiteurs P2Y12 après PAC) : effet antiagrégant plaquettaire et baisse de fibrinogène/vWF observés à fortes doses (4,8–9,6 g). Effets indésirables possibles : nervosité, insomnie, agitation, prise de poids, troubles digestifs. Surveillance biologique à discuter : DFG/ClCr régulier (sujet âgé), NFS/plaquettes et INR/TCA si anticoagulation associée.",
  "safety_en": "Formal contraindications (EU SmPCs): severe renal impairment (CrCl < 20 mL/min / ESRD), cerebral hemorrhage, Huntington's chorea, hypersensitivity to pyrrolidones. Major caution in major surgery and with antiplatelets/anticoagulants (aspirin, P2Y12 inhibitors post-CABG): platelet-inhibiting activity and reduced fibrinogen/vWF occur at high doses (4.8–9.6 g). Potential adverse effects: nervousness, insomnia, agitation, weight gain, GI upset. Lab monitoring to discuss with clinician: baseline/periodic eGFR/CrCl (especially elderly), CBC/platelets, and INR/aPTT if anticoagulated.",
  "human_evidence_fr": "En PAC isolé sous CEC, 3 petits ECR en double aveugle (n=64 à n=120) ont montré un moindre déclin cognitif précoce : à J3 après 12 g IV (Uebelhack 2003 : z -0,46 vs -1,19, p<0,001 ; Holinski 2008 : score combiné p<0,0005) et à S6 (Szalma 2006, n=98 : per-protocol p=0,041 mais ITT non significatif p=0,064). Une méta-analyse de 2 ECR PAC (Fang 2014, n=184) montre un avantage court terme sur 5 sous-tests SKT. Toutefois, un ECR valvulaire sous CEC est négatif (Holinski 2011, n=88, p=0,955). Les revues Cochrane restent non concluantes en démence (CD001011) et en AVC aigu (CD000419, mortalité précoce +31 % NS).",
  "human_evidence_en": "In isolated on-pump CABG, 3 small double-blind RCTs (n=64 to 120) reported less early cognitive decline: day 3 after 12 g IV (Uebelhack 2003: z -0.46 vs -1.19, p<0.001; Holinski 2008: combined score p<0.0005) and week 6 (Szalma 2006, n=98: per-protocol p=0.041, but ITT non-significant p=0.064). A 2-RCT CABG meta-analysis (Fang 2014, n=184) found short-term gains on 5 SKT subtests. However, an open-heart valve RCT was completely null (Holinski 2011, n=88, p=0.955). Cochrane reviews remain inconclusive in dementia (CD001011) and acute stroke (CD000419, non-significant +31% early death).",
  "pk_liver_fr": "Absorption orale rapide et quasi complète (biodisponibilité ~100 %, Tmax 0,5–1 h à jeun ; alimentation retarde Tmax sans réduire l'ASC). Liaison aux protéines plasmatiques négligeable (<10 %). Demi-vie plasmatique de 4–6 h chez l'adulte sain, prolongée chez le sujet âgé et l'insuffisant rénal. Aucun métabolisme hépatique significatif (pas d'interaction CYP connue). Élimination rénale quasi exclusive sous forme inchangée (>90–98 % par filtration glomérulaire), exigeant une adaptation médicale stricte selon la ClCr (2/3 dose entre 50–79, 1/3 entre 30–49, 1/6 <30 mL/min ; contre-indiqué <20 mL/min).",
  "pk_liver_en": "Rapid and nearly complete oral absorption (bioavailability ~100%, fasting Tmax 0.5–1 h; food slightly delays Tmax without altering AUC). Negligible plasma protein binding (<10%). Plasma half-life is ~4–6 h in healthy adults, prolonged in older adults and renal impairment. Virtually no hepatic metabolism (minimal CYP interaction risk). Eliminated almost exclusively unchanged in urine (>90–98% via glomerular filtration), requiring strict clinician-directed adjustment by CrCl (2/3 dose at 50–79, 1/3 at 30–49, 1/6 at <30 mL/min; contraindicated <20 mL/min).",
  "pmids": [
    "24396419",
    "16996947",
    "18971883",
    "12806565",
    "21597409",
    "11405971",
    "22972044",
    "20166767"
  ],
  "refs": [
    {
      "label": "Fang et al. 2014 — CABG meta-analysis (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24396419/"
    },
    {
      "label": "Szalma et al. 2006 — CABG 6-week RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16996947/"
    },
    {
      "label": "Holinski et al. 2008 — CABG RCT n=120 (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18971883/"
    },
    {
      "label": "Holinski et al. 2011 — Open-heart/valve null RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21597409/"
    },
    {
      "label": "Flicker & Grimley Evans — Cochrane dementia review (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11405971/"
    },
    {
      "label": "Ricci et al. 2012 — Cochrane acute stroke review (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22972044/"
    }
  ]
}
```