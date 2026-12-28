<!-- task_key=interaction_evidence_audit:milk_thistle_silymarin_plus_atorvastatin | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Assessment

- **Pair:** Milk Thistle (*Silybum marianum*, standardized silymarin flavonolignans) × Atorvastatin (Rx HMG-CoA reductase inhibitor)
- **Classification:** **CAUTION** (`severity: 2 / 4` — mild-to-moderate precaution)
- **Evidence Gap:** No dedicated randomized human pharmacokinetic (PK) drug–drug interaction (DDI) study has directly measured atorvastatin plasma exposure (AUC/Cmax) or myopathy/CK outcomes with versus without silymarin co-administration.

### Pharmacokinetic & Transporter Mechanisms

Atorvastatin is a substrate of **CYP3A4** as well as the membrane transporters **OATP1B1**, **OATP1B3**, **P-glycoprotein (P-gp)**, and **BCRP**. Clinically significant inhibition of these clearance and efflux pathways elevates systemic atorvastatin exposure and increases the risk of dose-dependent statin-associated muscle symptoms (myalgia, myopathy, rarely rhabdomyolysis).

1. **CYP3A4 & CYP2C9 (Low Clinical Risk at Standard Doses):** Although isolated flavonolignans inhibit CYP isoforms in vitro, a 14-day human cocktail study in 9 healthy volunteers (Kawaguchi-Suzuki et al., 2014; PMID:25028567) found **no significant effect** of standardized milk thistle extract (TID) on CYP1A2, CYP2C9, CYP2D6, or CYP3A4/5 probes (including midazolam). Likewise, a PBPK-guided proof-of-concept clinical trial using high-dose semipurified silibinin (1,650 mg/day × 7 days; Brantley et al., 2014; PMID:24670388) showed only minimal increases in midazolam (+9% AUC) and (S)-warfarin (+13% AUC).
2. **OATP1B1 / OATP1B3 / OATP2B1 / BCRP (Formulation- and Dose-Dependent Uncertainty):** In vitro, silymarin strongly inhibits OATP1B1, OATP1B3, and OATP2B1 (IC50 1.3, 2.2, and 0.3 µM, respectively; Köck et al., 2013; PMID:23401473). However, unbound portal-vein Cmax/IC50 modeling predicted low hepatic uptake DDI risk at customary 140 mg TID dosing, matching a small healthy-volunteer study (n=8; Deng et al., 2008; PMID:18236139) where silymarin 140 mg TID × 5 days did not alter rosuvastatin (OATP1B1/BCRP substrate) AUC, t1/2, or CL/F. Notably, Köck et al. caution that **higher doses or bioavailability-enhanced formulations** could elevate portal exposure and shift OATP-mediated risk. In humanized OATP1B transgenic mice (Bechtold et al., 2024; PMID:38529622), silymarin did not change pitavastatin or pravastatin AUC, but raised pitavastatin Cmax 2.7-fold and pravastatin Cmax 1.9-fold.
3. **P-glycoprotein (P-gp) Signal (Key Human Caution):** In a randomized single-blind crossover trial in 18 healthy male volunteers (Han et al., 2009; PMID:19555315), silymarin 140 mg TID × 14 days significantly increased oral exposure to the P-gp probe talinolol (Cmax increased, p=0.007; AUC0–36 +36.2%; AUC0–∞ +36.5%; CL/F −23.1%, p<0.001). Because atorvastatin is also transported by intestinal/hepatic P-gp, this represents the most credible human PK precaution signal relevant to the pair.
4. **Preclinical Direct Atorvastatin Data:** In streptozotocin-diabetic rats (Malekinejad et al., 2014; PMID:24346850), diabetes induced hepatic microsomal testosterone 6β-hydroxylation and lowered atorvastatin AUC/Cmax; silymarin lowered Vmax and partially restored atorvastatin exposure. Interspecies differences preclude direct numerical extrapolation to humans.

### Clinical Outcome & Hepatoprotection Context

In a 9-month prospective clinical trial in 120 adults with type 2 diabetes receiving background standard of care (metformin 2,000 mg/d, pioglitazone 30 mg/d, dapagliflozin 10 mg/d, and **atorvastatin 20 mg/d in patients aged >40 years**), add-on silymarin 480 mg/d improved hepatic steatosis on FibroScan, modestly reduced AST (52.5 vs 56.5 U/L) and ALT (58.2 vs 59.9 U/L; p<0.05), and improved the lipid profile without altering fibrosis stage or renal markers (Alssaty et al., 2026; PMID:43148556). While reassuring for hepatic tolerability, this design cannot confirm silymarin–atorvastatin clinical synergy or rule out altered atorvastatin PK/CK elevations because atorvastatin was background therapy alongside multiple antidiabetic drugs and neither plasma drug concentrations nor myopathy endpoints were reported.

### Regulatory Context & Clinical Guidance

The EMA European Union herbal monograph for *Silybum marianum* fructus lists no formally reported medicinal interactions under Section 4.5. Nevertheless, given OTC supplement variability, the human P-gp inhibition signal, and lack of a dedicated atorvastatin PK trial, **physician or pharmacist discussion is recommended** before co-administering milk thistle with atorvastatin—particularly with higher statin intensities, enhanced-bioavailability silymarin extracts, polypharmacy, or liver/kidney disease. Never alter prescribed atorvastatin dosing without clinician oversight; report unexplained muscle pain, tenderness, weakness, or dark urine promptly.

```json
{
  "id": "milk_thistle_silymarin_plus_atorvastatin",
  "pair_a": "Milk Thistle (Silymarin)",
  "pair_b": "Atorvastatin",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Chardon-Marie (Silymarine) + Atorvastatine",
  "name_en": "Milk Thistle (Silymarin) + Atorvastatin",
  "subtitle_fr": "Interaction pharmacocinétique faible à modérée via P-gp/OATP1B1 ; aucune étude PK dédiée chez l'humain.",
  "subtitle_en": "Low-to-moderate PK precaution via P-gp/OATP1B1 overlap; no dedicated human atorvastatin DDI trial.",
  "verdict_fr": "Précaution légère à modérée (niveau 2/4). Aux doses standards de silymarine (ex. 140 mg 3×/j), le risque d'interaction majeure via CYP3A4 ou OATP1B1 semble faible chez l'humain. Toutefois, en l'absence d'essai pharmacocinétique (PK) dédié avec l'atorvastatine, face à un signal clinique d'inhibition de la P-gp (+36,5 % d'exposition au talinolol) et au potentiel accru des fortes doses ou extraits à biodisponibilité optimisée, la prudence et un avis médical ou pharmaceutique restent recommandés.",
  "verdict_en": "Mild-to-moderate caution (severity 2/4). At standard silymarin doses (e.g., 140 mg TID), clinically major CYP3A4 or OATP1B1 inhibition appears unlikely in humans. However, because no dedicated human pharmacokinetic (PK) trial evaluates silymarin plus atorvastatin—and given a human P-gp inhibition signal (+36.5% talinolol AUC) plus higher predicted risk with high-dose or bioenhanced extracts—physician or pharmacist review and symptom vigilance are warranted.",
  "mechanism_fr": "L'atorvastatine est un substrat du CYP3A4 et des transporteurs OATP1B1, OATP1B3, P-gp et BCRP ; leur inhibition peut augmenter son exposition systémique et le risque musculaire. In vitro, les flavonolignanes de la silymarine inhibent OATP1B1, OATP1B3 et OATP2B1 (CI50 : 1,3, 2,2 et 0,3 µM), mais les concentrations portales libres aux doses usuelles suggèrent un risque limité, contrairement aux fortes doses ou formes à biodisponibilité améliorée. Chez l'humain, l'inhibition du CYP3A4 est minime, tandis qu'une inhibition de la P-gp intestinale est documentée. Sur le plan pharmacodynamique, la silymarine exerce des effets antioxydants et hépatoprotecteurs sans toxicité hépatique additive démontrée.",
  "mechanism_en": "Atorvastatin is a substrate of CYP3A4 and the hepatic/intestinal transporters OATP1B1, OATP1B3, P-gp, and BCRP; inhibiting these pathways can raise systemic exposure and myopathy risk. In vitro, silymarin flavonolignans inhibit OATP1B1, OATP1B3, and OATP2B1 (IC50: 1.3, 2.2, and 0.3 µM), yet unbound portal concentrations at customary doses indicate low hepatic uptake risk—whereas higher doses or bioavailability-enhanced extracts may raise interaction potential. In humans, CYP3A4 inhibition is minimal, whereas intestinal P-gp inhibition is clinically demonstrated. Pharmacodynamically, silymarin shows antioxidant and hepatoprotective actions without additive hepatotoxicity.",
  "clinical_evidence_fr": "Aucun essai PK humain dédié n'évalue l'association silymarine + atorvastatine. Dans un essai prospectif chez 120 adultes diabétiques de type 2 (atorvastatine 20 mg/j en traitement de fond chez les >40 ans), l'ajout de 480 mg/j de silymarine pendant 9 mois a amélioré la stéatose hépatique, réduit légèrement AST/ALT (p<0,05) et amélioré le profil lipidique sans donnée PK ni suivi de CK (PMID:43148556). Les sondes humaines montrent l'absence d'effet significatif sur la rosuvastatine (n=8, PMID:18236139) ou les CYP1A2/2C9/2D6/3A4/5 (n=9, PMID:25028567), et une hausse minime de l'ASC du midazolam (+9 %) sous silybinine haute dose (PMID:24670388). En revanche, la silymarine a augmenté l'ASC du talinolol (P-gp) de 36,5 % (n=18, PMID:19555315). Chez le rat diabétique, elle a augmenté l'ASC de l'atorvastatine (PMID:24346850).",
  "clinical_evidence_en": "No dedicated human PK trial tests silymarin plus atorvastatin. In a 9-month prospective trial in 120 adults with type 2 diabetes receiving standard-of-care therapy (including atorvastatin 20 mg/d in patients >40 y), add-on silymarin 480 mg/d improved steatosis, modestly lowered AST/ALT (p<0.05), and improved lipids, though PK levels and CK/myopathy were not assessed (PMID:43148556). Human probe studies show no significant change in rosuvastatin PK (n=8, PMID:18236139) or CYP1A2/2C9/2D6/3A4/5 activity (n=9, PMID:25028567), and only +9% midazolam AUC with high-dose silibinin (PMID:24670388). Conversely, silymarin raised talinolol (P-gp) AUC by 36.5% (n=18, PMID:19555315), and restored diabetes-lowered atorvastatin AUC in rats (PMID:24346850).",
  "guidance_fr": "Information générale uniquement, ne remplaçant pas un avis médical : parlez à votre médecin ou pharmacien avant d'associer le chardon-Marie (silymarine) à l'atorvastatine, surtout en cas de forte posologie de statine, d'extraits concentrés ou à biodisponibilité améliorée, ou d'insuffisance hépatique/rénale. Ne modifiez jamais la dose d'atorvastatine sans avis médical. Signalez rapidement toute douleur musculaire inexpliquée, sensibilité, faiblesse ou urine foncée, et discutez d'un suivi biologique (transaminases, CK) si un complément est introduit ou arrêté. Évitez l'automédication prolongée avec des extraits non standardisés.",
  "guidance_en": "General information for discussion with a physician or pharmacist only—not personal dosing advice. Consult your prescriber or pharmacist before combining milk thistle (silymarin) with atorvastatin, especially when using higher statin intensities, concentrated or bioenhanced formulations, polypharmacy, or liver/kidney impairment. Never adjust atorvastatin without medical supervision. Promptly report unexplained muscle pain, tenderness, weakness, or dark urine, and ask your clinician whether liver enzymes or creatine kinase monitoring is appropriate when starting or stopping a supplement. Avoid unstandardized high-dose botanical products.",
  "pmids": [
    "43148556",
    "18236139",
    "25028567",
    "24670388",
    "19555315",
    "23401473",
    "38529622",
    "24346850"
  ],
  "refs": [
    {
      "label": "Alssaty et al. (2026) — Silymarin add-on trial in T2DM (atorvastatin background)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43148556/"
    },
    {
      "label": "Deng et al. (2008) — Silymarin and rosuvastatin OATP1B1/BCRP PK study",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18236139/"
    },
    {
      "label": "Han et al. (2009) — Silymarin and talinolol P-gp crossover PK trial",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19555315/"
    },
    {
      "label": "Kawaguchi-Suzuki et al. (2014) — Milk thistle human CYP450 cocktail study",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25028567/"
    },
    {
      "label": "Köck et al. (2013) — Silymarin flavonolignans and OATP1B1/1B3/2B1 inhibition",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23401473/"
    },
    {
      "label": "EMA EU Herbal Monograph — Silybum marianum (L.) Gaertn., fructus",
      "url": "https://www.ema.europa.eu/en/medicines/herbal/silybi-mariani-fructus"
    }
  ]
}
```