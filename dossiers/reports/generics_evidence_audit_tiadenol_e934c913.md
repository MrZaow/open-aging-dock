<!-- task_key=generics_evidence_audit:tiadenol | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Tiadenol — Clinical & Translational Evidence Audit (`TIER_4`)

> **Doctor-Discussion Summary Only (`rx: true`).** Tiadenol is an obsolete, withdrawn legacy prescription lipid-lowering agent. Strictly informational — **no personal dosing or self-medication advice**.

## 1. Identity & Regulatory Status
- **INN / Legacy Brands:** Tiadenol (`Fonlipol`, France; `Eulip`, Italy); ATC `C10AX03`.
- **Chemistry:** 1,10-bis(hydroxyethylthio)decane, CAS `6964-20-1`, PubChem CID `23403`, DrugBank `DB13348`, `C14H30O2S2`, MW `294.5 g/mol`. Sulfur-containing non-fibrate peroxisome proliferator (PPAR-alpha pathway).
- **Regulatory Status:** France's HAS rated *Fonlipol* **SMR insufficient** (no proven CV morbidity/mortality benefit); delisted and withdrawn in late 2011 (Sept 2011 order). No active centralized EMA authorization and no FDA approval.

## 2. Human Clinical Trial Audit
PubMed indexes **77 total records**, with **zero human clinical trials after 1990**, zero meta-analyses, zero CV outcome trials (CVOTs), and **zero aging, healthspan, or all-cause mortality trials**.

| Year | PMID | Design & Population | Surrogate Findings | Limitations |
| --- | --- | --- | --- | --- |
| 1990 | `2139833` | Controlled trial (*Clin Ter*), `n=40` (20 vs simvastatin), 30d placebo + 30d active | Lower TC, VLDL, LDL, ApoB; marked TG drop; relative HDL rise | Tiny 30d trial; blinding/randomization unspecified; no outcomes |
| 1983 | `6365105` | Sequential trial (*Atherosclerosis*), `n=27` (vs clofibrate) | Type IIa LDL-C `-17.6%`; HDL-C up in IIb; no platelet change | Small, short-term; inactive overall in IIb |
| 1983 | `6338419` | Clinical study (*Minerva Med*, *Eulip*), mixed dyslipidemia | TG drop (IV/IIb), smaller TC drop (IIa/IIb); tolerated with anticoagulants | Uncontrolled; no effect sizes in abstract |
| 1981 | `7332603` | Type IV hypertriglyceridemia (*Atherosclerosis*) | `-42%` fructose-induced TG in responders; `-45%` VLDL-TG longer term | Ineffective in diet-refractory patients |
| 1977 | `858465` | Comparative study (*G Ital Cardiol*), `n=38` vs clofibrate | Cholesterol/TG reduced; no side effects reported | Legacy surrogate study |

Indexed without abstracts: `7009295` (1980, diabetes), `336442` (1977), and `785682` (1975, type IIa–IIb).

## 3. Historical Regimens & Lab Monitoring
- **Observed historical regimens (NOT personal advice):** *Fonlipol* **400 mg** oral tablets, historically cited at **1,200–2,400 mg/day** divided. Plasma assay sampled healthy volunteers after a single **800 mg** oral dose (`PMID 16867535`).
- **Lab monitoring context:** For physicians evaluating lipid therapy: fasting lipid panel (TC, LDL-C, HDL-C, TG, ApoB), AST/ALT, bilirubin, creatinine/eGFR, and CK if myalgia occurs. No tiadenol longevity protocol exists.

## 4. Pharmacokinetics & Metabolism
- **Human & rat (`PMID 3718595`):** Complete oral absorption; extensive hepatic CYP450-dependent S-oxidation (8 urinary metabolites: 75% S-oxidized/sulfoxidized carboxylic, 20% conjugates). **>95%** renally excreted as metabolites in 48 h (~1% unchanged; negligible fecal).
- **PK gap (`PMID 3816878`):** Explicitly notes **no published human PK parameters** (t1/2, AUC, Cmax). Rabbit biodistribution showed kidney/liver accumulation and extrapolated 10–15 day clearance.
- **Enzyme induction (`PMID 8518741`):** Induces bilirubin UGT, CYP4A1, and cytosolic epoxide hydrolase in rodents (potentially humans), suggesting theoretical DDI risk.

## 5. Safety, Preclinical Signals & Contraindications
- **Historical contraindications (*Fonlipol*):** Hepatic or renal impairment, pregnancy, breastfeeding, and pediatric use (except exceptional severe primary hypercholesterolemia).
- **Preclinical flags:** Rodent hepatomegaly, peroxisome proliferation, and CYP450/catalase induction (`PMID 3663266`, `6840792`; dissociated with tiadenol-disulfoxide at hypolipidemic doses). Induced morphological transformation in SHE cells (`PMID 2334865`) and cited as carcinogenic in vivo in rodents (`PMID 2864317`); conversely, `PMID 3941024` saw no direct C3H/10T1/2 carcinogenicity/promotion despite TPA-like adipocyte differentiation. Human sensitivity to rodent PPAR-alpha hepatocarcinogenesis is lower, yet **zero long-term human carcinogenicity or CV safety trials exist**.

## 6. Off-Label Status & Verdict (`TIER_4`)
Tiadenol has **no approved or defensible off-label longevity indication**. Withdrawn and lacking modern PK, outcome, or safety evidence, it is superseded by statins, ezetimibe, PCSK9 inhibitors, and bempedoic acid.

```json
{
  "id": "tiadenol",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Tiadénol",
  "name_en": "Tiadenol",
  "subtitle_fr": "Hypolipémiant ancien (Fonlipol / Eulip) — retiré, sans preuve cardiovasculaire ni longévité",
  "subtitle_en": "Legacy hypolipidemic (Fonlipol / Eulip) — withdrawn, no CV outcome or longevity evidence",
  "verdict_fr": "TIER 4 — Molécule obsolète, retirée en France (SMR insuffisant), aucune preuve de longévité ni d'événements CV.",
  "verdict_en": "TIER 4 — Obsolete agent, withdrawn in France (insufficient SMR), no CV outcome or longevity evidence.",
  "profile_fr": "Le tiadénol (CAS 6964-20-1, PubChem CID 23403, ATC C10AX03) est un hypolipémiant synthétique soufré (bis-[hydroxyéthylthio]-1,10-décane) des années 1970-1980, anciennement commercialisé sous les noms Fonlipol (France) et Eulip (Italie). Non apparenté chimiquement aux statines ni aux fibrates, il agit comme proliférateur de peroxysomes et modifie la synthèse lipidique hépatique. En France, la HAS a jugé son SMR insuffisant faute de bénéfice démontré sur la morbi-mortalité cardiovasculaire, entraînant son déremboursement et l'arrêt de commercialisation fin 2011. Il n'est pas approuvé par la FDA ni sous AMM européenne centralisée. Fiche strictement informative pour discussion médicale (aucune automédication).",
  "profile_en": "Tiadenol (CAS 6964-20-1, PubChem CID 23403, ATC C10AX03) is a synthetic sulfur-containing hypolipidemic (1,10-bis[hydroxyethylthio]decane) from the 1970s-1980s, formerly sold as Fonlipol (France) and Eulip (Italy). Chemically distinct from statins and fibrates, it acts as a peroxisome proliferator altering hepatic lipid metabolism. In France, the HAS rated its medical benefit (SMR) insufficient due to absent evidence on cardiovascular morbidity or mortality, leading to delisting and commercial withdrawal in late 2011. It lacks FDA approval and centralized EU authorization. Informational doctor-discussion summary only — not a longevity therapy or self-medication recommendation.",
  "dose_form_fr": "Schémas historiques observés uniquement (produit retiré — aucune posologie personnelle recommandée) : comprimés oraux de 400 mg (Fonlipol), historiquement administrés à 1 200 à 2 400 mg/j en doses fractionnées dans les dyslipidémies. Une étude analytique chez des volontaires sains a évalué une prise orale unique de 800 mg (PMID 16867535). En l'absence de commercialisation active et d'essais modernes, aucune utilisation hors AMM en longévité n'est justifiée. Suivi biologique théorique (bilan lipidique, ASAT/ALAT, créatinine/DFGe, bilirubine, CK si symptômes musculaires) si un médecin devait évaluer un équivalent hypolipémiant moderne.",
  "dose_form_en": "Historical observed regimens only (withdrawn product — no personal dosing advice): oral 400 mg tablets (Fonlipol), historically cited at 1,200 to 2,400 mg/day in divided doses for dyslipidemia. An analytical healthy-volunteer study sampled after a single 800 mg oral dose (PMID 16867535). Given withdrawal and lack of modern trials, no off-label longevity use is warranted. For discussion with a physician evaluating lipid therapy, modern standard-of-care agents apply with routine lab monitoring (lipid panel, AST/ALT, eGFR/creatinine, bilirubin, CK if myalgia).",
  "safety_fr": "Contre-indications historiques (Fonlipol) : insuffisance hépatique ou rénale, grossesse, allaitement et enfant (sauf hypercholestérolémie essentielle sévère exceptionnelle). Signaux précliniques préoccupants : prolifération peroxysomale hépatique, hépatomégalie et induction enzymatique chez le rongeur (PMID 3663266, 6840792), transformation morphologique des cellules embryonnaires de hamster syrien (PMID 2334865) et statut de cancérogène in vivo chez le rongeur décrit pour la classe (PMID 2864317), même si la pertinence humaine de l'hépatocancérogenèse PPARα du rongeur est inférieure. Aucune donnée de sécurité cancérogène ou cardiovasculaire à long terme chez l'humain. Les statines et autres hypolipémiants modernes disposent d'un rapport bénéfice/risque démontré.",
  "safety_en": "Historical contraindications (Fonlipol): hepatic or renal impairment, pregnancy, breastfeeding, and pediatric use (except rare severe primary hypercholesterolemia). Preclinical red flags: rodent hepatic peroxisome proliferation, hepatomegaly, and enzyme induction (PMID 3663266, 6840792), morphological transformation in Syrian hamster embryo cells (PMID 2334865), and in vivo rodent carcinogenicity reported for the class (PMID 2864317), noting lower human sensitivity to rodent PPARα hepatocarcinogenesis. Note PMID 3941024 saw no direct C3H/10T1/2 transformation. No long-term human carcinogenicity or CV safety trials exist; modern lipid-lowering drugs supersede tiadenol.",
  "human_evidence_fr": "Base PubMed limitée à 77 publications, sans aucun essai clinique humain publié après 1990, sans méta-analyse, sans essai de morbi-mortalité cardiovasculaire ni étude sur la longévité. Essais anciens de substitution lipidique uniquement : n=40 en 1990 contre simvastatine sur 30 jours après run-in placebo (PMID 2139833 : baisse LDL, ApoB et TG, hausse relative HDL) ; n=27 en 1983 en séquentiel contre clofibrate (PMID 6365105 : LDL-C -17,6 % dans le type IIa, hausse HDL-C dans le IIb, sans effet plaquettaire) ; étude mixte sous Eulip rapportant une baisse des TG en types IV/IIb (PMID 6338419) ; type IV en 1981 montrant -42 % des TG induits par fructose chez les répondeurs au régime et -45 % des VLDL-TG à plus long terme, sans effet chez les réfractaires (PMID 7332603). Aucun critère clinique dur.",
  "human_evidence_en": "PubMed contains only 77 total records, with zero human clinical trials after 1990, no meta-analyses, no cardiovascular outcome trials (CVOTs), and no aging or longevity studies. Only small, short-term legacy lipid-surrogate trials exist: n=40 in 1990 vs simvastatin for 30 days after placebo run-in (PMID 2139833: reduced TC, VLDL, LDL, ApoB, marked TG reduction, relative HDL rise); n=27 in 1983 sequential trial vs clofibrate (PMID 6365105: type IIa LDL-C -17.6%, type IIb HDL-C rise, no platelet effect); mixed dyslipidemia Eulip study reporting TG reductions in types IV/IIb (PMID 6338419); type IV study showing -42% fructose-induced TG in diet responders and -45% VLDL-TG longer term, ineffective in diet-refractory patients (PMID 7332603). Zero hard clinical endpoints.",
  "pk_liver_fr": "Chez l'humain et le rat (PMID 3718595), le tiadénol oral est complètement absorbé et massivement métabolisé par le foie via S-oxydation catalysée par les monooxygénases microsomales CYP450, générant 8 métabolites urinaires (75 % S-oxydés ou sulfoxy-carboxyliques, 20 % conjugués S-oxydés). Plus de 95 % de la dose est éliminée par voie rénale sous forme métabolisée en 48 h (~1 % inchangé dans l'urine, excrétion fécale négligeable). Aucun paramètre pharmacocinétique humain formel (t1/2, AUC, Cmax) n'a été publié (PMID 3816878) ; chez le lapin, l'élimination totale extrapolée atteint 10 à 15 jours avec accumulation rénale et hépatique. L'induction de l'UGT de la bilirubine et du CYP4A1 chez le rongeur (PMID 8518741) fait craindre des interactions métaboliques.",
  "pk_liver_en": "In humans and rats (PMID 3718595), oral tiadenol is completely absorbed and extensively metabolized in the liver via CYP450-dependent microsomal S-oxidation into 8 urinary metabolites (75% S-oxidized/sulfoxidized carboxylic, 20% S-oxidized conjugates). Over 95% of the dose is renally excreted as metabolites within 48 h (~1% unchanged in urine; negligible fecal excretion). No formal human PK parameters (t1/2, AUC, Cmax) are published (PMID 3816878); rabbit studies show kidney/liver accumulation and extrapolated 10-15 day total clearance. Rodent induction of bilirubin UGT and CYP4A1 (PMID 8518741) signals potential metabolic drug-interaction liability, and renal impairment warrants avoidance given predominant urinary metabolite clearance.",
  "pmids": [
    "6338419",
    "2139833",
    "6365105",
    "7332603",
    "3718595",
    "3816878",
    "3663266",
    "2334865"
  ],
  "refs": [
    {
      "label": "PubMed — Simvastatin vs tiadenol trial (Clin Ter 1990)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2139833/"
    },
    {
      "label": "PubMed — Clofibrate vs tiadenol trial (Atherosclerosis 1983)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6365105/"
    },
    {
      "label": "PubMed — Clinical study of tiadenol/Eulip (Minerva Med 1983)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6338419/"
    },
    {
      "label": "PubMed — Tiadenol metabolism in man and rat (1986)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3718595/"
    },
    {
      "label": "PubMed — SHE cell transformation assay (1990)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2334865/"
    },
    {
      "label": "PubChem — Tiadenol (CID 23403)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/23403"
    }
  ]
}
```