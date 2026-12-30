<!-- task_key=supplement_evidence_audit:gamma_glutamylcysteine_ggc | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Gamma-Glutamylcysteine (GGC)

## Verdict: TIER_3 — Emerging Precursor, Insufficient Clinical Proof

Gamma-glutamylcysteine (γ-GC / GGC; sodium salt marketed as Glyteine®) is the immediate dipeptide precursor to glutathione (GSH). By supplying γ-GC directly, it bypasses glutamate-cysteine ligase (GCL), the rate-limiting step often down-regulated with age and chronic oxidative stress. Acute human target engagement is real, yet clinical evidence remains well below Tier 1/2 standards.

## 1. Human Clinical Evidence

- **Sole direct isolated-GGC trial (PMID 28131081):** Zarka & Bridge (*Redox Biol*, 2017; ACTRN12612000952842) ran a single-dose, non-fasting pilot in healthy adults using γ-GC sodium salt (500 mg capsules supplied by Biospecialties International). A 2 g dose raised lymphocyte GSH by 53 ± 47% at 90 min (p < 0.01; n = 14 in abstract). In the randomized 2 g vs 4 g crossover (n = 9 in abstract; glucose only matched capsule count, no placebo-only arm), GSH peaked near ~3 h at ~2× (2 g) to ~3× (4 g) baseline (~0.4 nmol/10⁶ lymphocytes), returning near baseline by ~5 h.
- **Key limits:** Acute single-dose design, tiny healthy cohort, surrogate endpoint only (no clinical, inflammatory, cognitive, or aging outcomes), no independent replication, and supplier-affiliated authors.
- **Indirect multi-ingredient RCT (PMID 39333704):** Sakuma et al. (*Sci Rep*, 2024; UMIN000050157; n = 90, 5 weeks, double-blind placebo-controlled) tested Torula yeast extract HITHION YH-15 (48 mg/day mixed cysteine peptides: GSH, GSSG, γ-Glu-Cys, Cys-Gly). It increased UV-B minimal erythema dose (p = 0.019) and suppressed pigmentation (ΔL*, p < 0.0001), but effects cannot be isolated to γ-GC.
- **Reviews & ongoing trials:** Zero meta-analyses or systematic reviews exist. Commentary (Pressman et al., 2022; PMID 33307893) and an editorial (Mandal et al., 2026; PMID 42593278) highlight MCI/Alzheimer's rationale. Registered trials test chronic oral GGC in MCI (NCT07583251; 400, 800, or 1,200 mg/day, 3 months) and early Parkinson's (NCT07064005), with no published outcomes yet.
- **Preclinical support:** Mouse/cell models show reduced sepsis lethality (*Redox Biol*, 2019; PMID 30326393), lower amyloid burden and improved spatial memory in APP/PS1 mice (PMID 33276023; 2025 corrigendum issued), and attenuated ethanol liver injury in mice/L02 cells (PMID 35822930).

## 2. Oral Bioavailability, PK & First-Pass Metabolism

The atypical γ-glutamyl bond resists routine digestive peptidases better than α-linked dipeptides, supporting intact uptake and conversion to GSH via glutathione synthetase + glycine. Major human PK gaps persist:

- Plasma γ-GC Cmax, oral bioavailability (F%), gut/liver first-pass extraction, clearance, and exact membrane transporter identity were **not measured** in PMID 28131081.
- Lymphocyte PD kinetics showed tmax ~3 h, apparent GSH half-life ~2–3 h, and incremental AUC of 0.7 (2 g) and 1.8 (4 g) nmol·h/10⁶ lymphocytes.
- **Dose disconnect:** Commercial OTC doses (400–800 mg/day) are 2.5× to 10× below the acute 2–4 g doses tested; no published human trial confirms sustained GSH elevation or efficacy at 400–800 mg/day.

## 3. Regulatory Limits, Toxicology & LiverTox

- **EFSA / NIH limits:** No Tolerable Upper Intake Level (UL) or dietary reference intake is established by EFSA or NIH ODS. The US sodium salt uses self-affirmed GRAS (no FDA "no questions" letter identified); no standalone EU Novel Food authorization with a defined limit was found.
- **OECD toxicology (PMID 22698997):** In Wistar rats, GGC sodium salt showed no acute toxicity at 2,000 mg/kg oral gavage and a 90-day NOAEL ≥1,000 mg/kg/day (28-day recovery) across hematology, chemistry, neurobehavior, urinalysis, and necropsy.
- **LiverTox & human safety:** **Not indexed** in NIH LiverTox (0 entries). Zero adverse events occurred over 7 days post-dose (2–4 g single doses; PMID 28131081), but chronic (>3-month), hepatic, renal, and pregnancy/lactation safety remain unestablished.
- **Drug interactions:** No human DDI studies exist. Theoretically, boosting intracellular GSH could blunt oxidative cytotoxicity of platinum chemotherapy (cisplatin/carboplatin) or radiotherapy—avoid unsupervised use during active oncology care. Sodium load is minor at 400–800 mg/day but merits caution at multi-gram intakes in sodium-restricted patients.

## Bottom Line

Rational GSH precursor with clean rat toxicology and acute human proof-of-mechanism at 2–4 g. Until NCT07583251, NCT07064005, and independent multi-month RCTs report clinical outcomes at OTC doses, GGC remains **TIER_3**.

```json
{
  "id": "gamma_glutamylcysteine_ggc",
  "tier": 3,
  "category": "cells",
  "name_fr": "Gamma-Glutamylcystéine (GGC)",
  "name_en": "Gamma-Glutamylcysteine (GGC)",
  "subtitle_fr": "Précurseur immédiat du glutathion : hausse aiguë prouvée dans un pilote (2–4 g), sans essai clinique chronique validé.",
  "subtitle_en": "Immediate glutathione precursor: acute GSH rise in one 2–4 g pilot trial, lacking chronic clinical-endpoint RCTs.",
  "verdict_fr": "Preuve Tier 3 (émergente) : un seul essai pilote humain sur le GGC isolé montre une hausse transitoire du glutathion (GSH) intracellulaire lymphocytaire après 2–4 g. Aucune méta-analyse ni RCT chronique indépendant ne démontre encore un bénéfice clinique sur le vieillissement ou la santé.",
  "verdict_en": "Tier 3 (emerging): only one small human pilot trial on isolated GGC demonstrates transient elevation of intracellular lymphocyte glutathione (GSH) after 2–4 g oral dosing. No meta-analyses or independent chronic RCTs yet establish meaningful aging or clinical health outcomes.",
  "profile_fr": "La gamma-glutamylcystéine (γ-GC / GGC, sel sodique commercialisé sous Glyteine®) est un dipeptide naturel composé d'acide glutamique et de cystéine. Précurseur direct du glutathion (GSH), elle court-circuite l'enzyme limitante glutamate-cystéine ligase (GCL), souvent affaiblie avec l'âge et le stress oxydatif. Elle est convertie en GSH intracellulaire par la glutathion synthétase avec ajout de glycine. Des travaux précliniques suggèrent des effets antioxydants, anti-inflammatoires et neuroprotecteurs (modèles murins de sepsis, Alzheimer et toxicité hépatique alcoolique).",
  "profile_en": "Gamma-glutamylcysteine (γ-GC / GGC; sodium salt marketed as Glyteine®) is a natural dipeptide of glutamate and cysteine. As the immediate precursor to glutathione (GSH), it bypasses glutamate-cysteine ligase (GCL), the rate-limiting step frequently down-regulated during aging and chronic oxidative stress. Inside cells, glutathione synthetase couples γ-GC with glycine to form GSH. Preclinical models indicate antioxidant, anti-inflammatory, and neuroprotective activity across sepsis, Alzheimer's, and ethanol liver-injury paradigms.",
  "dose_form_fr": "Forme commerciale principale : sel sodique de γ-GC en gélules ou poudre (souvent 400 mg à 800 mg/jour en prise fractionnée). Attention à l'écart posologique : l'unique essai pharmacodynamique humain (PMID 28131081) a utilisé des doses uniques aiguës de 2 g ou 4 g, soit 2,5 à 10 fois supérieures aux doses OTC habituelles. Aucune limite maximale (UL) EFSA ni NIH n'existe. Aucun protocole chronique n'est cliniquement validé ; l'essai NCT07583251 teste 400 à 1 200 mg/jour sur 3 mois.",
  "dose_form_en": "Primary commercial form: γ-GC sodium salt in capsules or powder (typically 400–800 mg/day, often split). Important dosing gap: the sole isolated human PD trial (PMID 28131081) tested single acute doses of 2 g or 4 g—2.5× to 10× higher than standard OTC servings. Neither EFSA nor NIH has established a Tolerable Upper Intake Level (UL), and no chronic dosing regimen is clinically proven. Ongoing trial NCT07583251 evaluates 400–1,200 mg/day over 3 months.",
  "safety_fr": "Aucune fiche n'est indexée dans NIH LiverTox (0 résultat). En préclinique (PMID 22698997, protocoles OECD chez le rat Wistar), aucun décès ni toxicité aiguë à 2 000 mg/kg et une NOAEL d'au moins 1 000 mg/kg/jour sur 90 jours (récupération 28 jours) sans anomalie hématologique ou biochimique. Chez l'humain (PMID 28131081), aucun effet indésirable sur 7 jours après 2–4 g uniques, mais la tolérance chronique (>3 mois), rénale, hépatique et grossesse/allaitement n'est pas établie. Aucune étude d'interaction médicamenteuse humaine : prudence théorique en chimiothérapie au platine ou radiothérapie (risque de chimiorésistance liée au GSH). Aux États-Unis : statut GRAS auto-affirmé ; pas d'autorisation Novel Food UE dédiée identifiée.",
  "safety_en": "Not indexed in NIH LiverTox (0 entries). Preclinical OECD toxicology in Wistar rats (PMID 22698997) showed no acute toxicity at 2,000 mg/kg and a 90-day repeated-dose NOAEL ≥1,000 mg/kg/day (28-day recovery), with clean hematology, chemistry, and necropsy. In humans (PMID 28131081), zero adverse events occurred within 7 days of single 2–4 g doses, though chronic (>3-month), hepatic, renal, and pregnancy/lactation safety remain unproven. No human drug-interaction trials exist; theoretically, elevated intracellular GSH may attenuate platinum chemotherapy or radiotherapy cytotoxicity—avoid unsupervised oncology use. US market relies on self-affirmed GRAS; no standalone EU Novel Food authorization with a defined limit was found.",
  "human_evidence_fr": "Preuve directe très limitée : Zarka & Bridge (2017, PMID 28131081, ACTRN12612000952842) est le seul essai randomisé sur le GGC isolé. Chez des adultes sains non à jeun, 2 g ont accru le GSH lymphocytaire de 53 ± 47 % à 90 min (p < 0,01 ; n = 14) ; le croisement 2 g vs 4 g (n = 9, sans bras placebo pur) a montré un pic ×2 à ×3 vers 3 h sans critère clinique mesuré et avec lien commercial avec le fournisseur. Un autre RCT (Sakuma et al., 2024, PMID 39333704 ; n = 90, 5 semaines) sur un extrait de levure contenant plusieurs peptides soufrés (GSH, GSSG, γ-Glu-Cys, Cys-Gly ; 48 mg/j) réduit l'érythème UV-B (p = 0,019) mais ne permet pas d'isoler l'effet du GGC. Deux essais enregistrés (NCT07583251 dans le MCI, NCT07064005 dans Parkinson) sont en attente de résultats.",
  "human_evidence_en": "Direct human evidence is scarce: Zarka & Bridge (2017, PMID 28131081; ACTRN12612000952842) is the sole randomized trial of isolated GGC. In healthy non-fasting adults, single 2 g dosing raised lymphocyte GSH by 53 ± 47% at 90 min (p < 0.01; n = 14), and a 2 g vs 4 g crossover (n = 9; glucose used as filler, no placebo-only arm) peaked 2–3× baseline at ~3 h, lacking clinical endpoints and linked to the material supplier. A separate RCT (Sakuma et al., 2024, PMID 39333704; n = 90, 5 weeks) using mixed yeast cysteine peptides (GSH, GSSG, γ-Glu-Cys, Cys-Gly; 48 mg/day) attenuated UV-B erythema (p = 0.019) and pigmentation (p < 0.0001), but cannot attribute efficacy specifically to GGC. Two registered trials (NCT07583251 in MCI; NCT07064005 in early Parkinson's) await results.",
  "pk_liver_fr": "Sa liaison peptidique γ-glutamyle atypique résiste mieux aux protéases classiques que les dipeptides α, mais le mécanisme exact de transport cellulaire intact reste non élucidé chez l'humain. Limite PK majeure : l'essai pilote (PMID 28131081) n'a pas mesuré le GGC plasmatique, la biodisponibilité orale absolue (F %) ni l'effet de premier passage intestinal et hépatique. Seul le marqueur pharmacodynamique lymphocytaire a été suivi : tmax ≈ 3 h, retour proche du basal vers 5 h, demi-vie apparente du GSH de 2–3 h, et ASC incrémentale de 0,7 (2 g) et 1,8 (4 g) nmol·h/10⁶ lymphocytes. Sur le plan hépatique, aucune hépatotoxicité n'est décrite (modèle murin alcoolique même protecteur, PMID 35822930), mais la pharmacocinétique hépatique humaine reste inconnue.",
  "pk_liver_en": "Its atypical γ-glutamyl peptide bond resists routine digestive peptidases better than standard α-linked dipeptides, yet the exact human transporter mediating intact cellular uptake remains uncharacterized. Key PK gap: PMID 28131081 did not quantify plasma γ-GC, absolute oral bioavailability (F%), or gut/liver first-pass extraction. Only intracellular lymphocyte GSH served as a pharmacodynamic proxy: tmax ~3 h, decline toward baseline by ~5 h, apparent GSH half-life 2–3 h, and incremental AUC of 0.7 (2 g) and 1.8 (4 g) nmol·h/10⁶ lymphocytes. Preclinically, GGC reduced ethanol-induced AST/ALT elevations in mice (PMID 35822930); however, human hepatic clearance, GGT handling, and steady-state PK during chronic dosing remain unmeasured.",
  "pmids": [
    "28131081",
    "22698997",
    "33307893",
    "39333704",
    "30326393",
    "33276023",
    "35822930",
    "42593278"
  ],
  "refs": [
    {
      "label": "PubMed — Zarka & Bridge (2017) Human Pilot RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28131081/"
    },
    {
      "label": "PubMed — Chandler et al. (2012) OECD Toxicology & NOAEL",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22698997/"
    },
    {
      "label": "PubMed — Sakuma et al. (2024) Cysteine Peptides RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39333704/"
    },
    {
      "label": "PubMed — Mandal et al. (2026) J Alzheimers Dis Editorial",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42593278/"
    },
    {
      "label": "ClinicalTrials.gov — NCT07583251 (MCI-GSH Safety Trial)",
      "url": "https://clinicaltrials.gov/study/NCT07583251"
    },
    {
      "label": "ClinicalTrials.gov — NCT07064005 (Parkinson's GSH Pilot)",
      "url": "https://clinicaltrials.gov/study/NCT07064005"
    }
  ]
}
```