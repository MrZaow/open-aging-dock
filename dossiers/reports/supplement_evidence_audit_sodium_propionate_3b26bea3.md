<!-- task_key=supplement_evidence_audit:sodium_propionate | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Sodium Propionate (`sodium_propionate`)

**Verdict: `TIER_3` (tier 3) — Preliminary & Mixed Evidence; High Sodium Load** | **Category:** `inflammation`

## 1. Salt-Form Confounding
Sodium propionate (`C3H5NaO2`, MW 96.06, EU additive **E281**) is the sodium salt of propionic acid, an SCFA from colonic fiber fermentation. Crucially, the strongest LDL-lowering RCT (Haghikia 2022, `PMID 34597388`, *Eur Heart J*) used **calcium propionate** (500 mg BID), per ClinicalTrials.gov (`NCT03590496`), **not** sodium propionate. Likewise, Chambers 2019 (`PMID 30971437`, *Gut*) used **inulin-propionate ester**, and a 2025 Parkinson's RCT (`PMID 41350593`, n=72, 6 mo) combined propionic/butyric acid plus 2'-fucosyllactose. No meta-analyses of oral sodium propionate for aging exist in PubMed.

## 2. Human Clinical Evidence
**Direct sodium propionate studies:**
- **Venter 1990 (`PMID 2159696`)**: Double-blind paired trial (n=20 young women, 7.5 g/d, 7 wk). Total cholesterol unchanged; HDL +9.5% (p<0.05), **triglycerides +16.7% (p<0.02)**, lower fasting glucose/insulin peak. High sodium (~1,795 mg Na/d).
- **Chambers 2018 (`PMID 29134744`)**: Acute crossover RCT (n=18, 6,845 mg SP vs 4,164 mg NaCl, 180 min). REE +0.045 kcal/min (p=0.036) and lipid oxidation +0.012 g/min (p=0.048); no glucose/insulin change.
- **Brauckmann 2022 (`PMID 35176190`)**: Non-randomized study (n=32 PLHIV, 12 wk oral SP). Improved lipids/glucose and lower pro-inflammatory cytokines, yet **lower Tregs and IL-10**.
- **Naftali 2026 (`PMID 42578019`)**: Open-label pilot (n=14, 9 completers, 12 wk) of a **CBD + SP rectal enema** in ulcerative proctitis (Mayo 6.8 to 3.0, p<0.0001). Neither oral nor monotherapy.

**Adjacent forms & counter-evidence:**
- **Haghikia 2022 (`PMID 34597388`, `NCT03590496`)**: Double-blind RCT (n=62 enrolled), **calcium propionate** 1 g/d, 8 wk: LDL −15.9 mg/dL (−8.1% vs −0.5%, p=0.016), total −7.3% (p=0.014), non-HDL −9.1% (p=0.002).
- **Duscha 2020 (`PMID 32160527`, *Cell*) & 2022 (`PMID 35755968`)**: Open-label MS studies of propionic acid: higher Tregs, lower Th1/Th17, post-hoc lower relapse/atrophy at 3 yr, and favorable bone turnover markers (n=20, 14 d).
- **Tirosh 2019 (`PMID 31019023`, *Sci Transl Med*) — Risk Signal**: Randomized double-blind meal study found propionate raised postprandial **glucagon, FABP4, and norepinephrine**, causing **insulin resistance and hyperinsulinemia**. In DIRECT, plasma propionate fell with weight loss and predicted better insulin sensitivity.

## 3. Bioavailability & Gut–Liver First-Pass
- **Boets 2017 (`PMID 27510655`, *J Physiol*)**: 13C colon-delivery isotope study (n=12) showed systemic availability of colonic propionate is **9%** (acetate 36%, butyrate 2%); **6%** entered glucose (hepatic gluconeogenesis), most oxidized to CO2, **<0.05%** excreted unchanged in urine.
- **Bloemen 2009 (`PMID 19523724`, *Clin Nutr*)**: Intraoperative sampling (n=22) confirmed hepatic uptake (−5.6 µmol/kg/h, p=0.0002) balances gut release (net splanchnic release 1.2 µmol/kg/h, p=0.0038).
- **Bloemen 2010 (`PMID 19897285`, *Clin Nutr*)**: Stable cirrhosis with TIPSS (n=12) retains clearance (3.1 µmol/kg/h), though portosystemic shunting narrows safety margin against high oral loads.

## 4. Safety, EFSA/FDA Limits & LiverTox
- **EFSA 2014 (DOI `10.2903/j.efsa.2014.3779`)**: E280–E283 (incl. E281) showed no genotoxicity/carcinogenicity concern at authorized food levels (mean 0.7–21.1, P95 3.6–40.8 mg/kg bw/d). **No numerical ADI set** (JECFA: "not limited"; SCF: "not specified") due to reversible esophageal hyperplasia (contact irritation) in a 90-d dog study (NOAEL 0.3%, LOAEL 1% diet). Separately, **EFSA 2025 (`PMID 40708711`)** cleared **inulin-propionate ester** (Novel Food) up to 20 g/d for 12 mo.
- **FDA / NIH / LiverTox**: FDA GRAS (**21 CFR 184.1784**); no NIH UL; no dedicated LiverTox hepatotoxicity monograph. Contraindicated in propionic acidemia.
- **Sodium & Drugs**: 23.9% elemental Na (1 g ≈ 239 mg Na; 6.8–7.5 g/d ≈ 1,638–1,795 mg Na, 82–90% of WHO 2,000 mg/d limit). Caution in HTN, HF, CKD, and sodium-sensitive drugs (antihypertensives, diuretics, lithium, corticosteroids).

## 5. Practical Verdict
**`TIER_3`**: Promising gut-immune biology, zero longevity trials, contradictory direct SP data, an acute insulin-resistance signal, and avoidable sodium load. Prefer fermentable fiber (or calcium propionate if guided clinically) over chronic OTC sodium propionate.

```json
{
  "id": "sodium_propionate",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Propionate de sodium",
  "name_en": "Sodium Propionate",
  "subtitle_fr": "Acide gras à chaîne courte (E281) : preuves humaines préliminaires et contradictoires, fort apport en sodium",
  "subtitle_en": "Short-chain fatty acid salt (E281): preliminary, conflicting human data and substantial sodium load",
  "verdict_fr": "Preuves préliminaires et mitigées (Tier 3). Malgré des signaux immunomodulateurs et lipidiques intéressants, aucune méta-analyse ni aucun essai de longévité humain n'existe. Les essais oraux utilisant spécifiquement le propionate de sodium sont petits, courts ou non randomisés, avec des résultats métaboliques contradictoires (triglycérides +16,7 %, baisse paradoxale des Treg chez les patients VIH). Le meilleur essai randomisé sur le LDL (−8,1 %) utilisait du propionate de calcium et non de sodium, tandis qu'un essai croisé contrôlé a signalé une insulinorésistance aiguë postprandiale. Sa charge en sodium (23,9 % en masse) limite l'intérêt d'une supplémentation chronique face aux fibres fermentescibles.",
  "verdict_en": "Preliminary, mixed human evidence (Tier 3). Despite intriguing immunomodulatory and lipid signals, no human meta-analyses or aging/longevity trials exist. Oral trials using sodium propionate itself are small, short, or non-randomized, with conflicting metabolic findings (+16.7% triglycerides in young women; paradoxically lower Treg and IL-10 in PLHIV). The strongest LDL-lowering RCT (−8.1%) actually administered calcium propionate rather than sodium propionate, and a double-blind meal RCT reported postprandial increases in glucagon, FABP4, norepinephrine, and insulin resistance. Combined with its 23.9% elemental sodium load, free sodium propionate is not favored for chronic anti-aging use over dietary fiber or calcium-salt formulations.",
  "profile_fr": "Sel sodique de l'acide propionique (C3H5NaO2, masse molaire 96,06 g/mol, additif alimentaire E281), un acide gras à chaîne courte (AGCC) produit physiologiquement par la fermentation colique des fibres alimentaires. Il agit comme ligand de récepteurs métaboliques et module l'équilibre immunitaire intestinal (Treg, IL-10, Th17) ainsi que le métabolisme lipidique et glucidique hépatique. Contrairement aux esters ciblant le côlon (ester d'inuline-propionate) ou au propionate de calcium, la forme sodique apporte environ 239 mg de sodium élémentaire par gramme.",
  "profile_en": "Sodium salt of propionic acid (C3H5NaO2, MW 96.06 g/mol, food additive E281), a short-chain fatty acid (SCFA) endogenously generated by colonic fermentation of dietary fiber. It acts via metabolic and immune signaling axes to influence intestinal Treg/IL-10/Th17 balance, cholesterol absorption, and hepatic glucose/lipid turnover. Unlike colon-targeted inulin-propionate ester or calcium propionate, the sodium salt delivers ~239 mg of elemental sodium per gram.",
  "dose_form_fr": "Aucune posologie officielle anti-âge n'est validée. Les études humaines ont testé des gélules orales de 500 mg 2×/jour (1 000 mg/j) avec du propionate de calcium (NCT03590496), ou des doses plus élevées de propionate de sodium en recherche : 6 845 mg en prise aiguë (~1 638 mg Na) et 7 500 mg/j pendant 7 semaines (~1 795 mg Na, soit ~90 % du seuil OMS de 2 000 mg Na/j). La libération gastrique/intestinale haute expose à une irritation muqueuse. Privilégier les fibres fermentescibles pour une production colique physiologique sans surcharge sodique.",
  "dose_form_en": "No validated anti-aging dose exists. Clinical trials have used 500 mg twice daily (1,000 mg/day) in capsules with calcium propionate (NCT03590496), whereas sodium propionate research doses reached 6,845 mg acutely (~1,638 mg Na) and 7,500 mg/day for 7 weeks (~1,795 mg Na, ~90% of the WHO 2,000 mg/day sodium limit). Free oral salts absorb proximally rather than selectively in the colon and carry higher site-of-contact irritation potential. Fermentable dietary fiber achieves physiologic colonic propionate without extra sodium.",
  "safety_fr": "Aucune limite supérieure (UL) NIH spécifique aux compléments. L'EFSA (2014, E280–E283) n'a pas relevé de génotoxicité ni de cancérogénicité et juge les usages alimentaires autorisés sûrs (expo. moyenne 0,7–21,1 mg/kg/j ; P95 3,6–40,8 mg/kg/j), mais n'a pas fixé de DJA numérique en raison d'hyperplasies œsophagiennes réversibles de contact chez le chien (NOAEL 0,3 %, LOAEL 1 % de la ration). GRAS aux États-Unis (21 CFR 184.1784). Aucune monographie d'hépatotoxicité dédiée dans NIH LiverTox. Précautions : charge sodique (HTA, insuffisance cardiaque ou rénale, traitements sensibles au sodium tels que diurétiques, antihypertenseurs, lithium ou corticoïdes), signal d'insulinorésistance postprandiale (Tirosh 2019), et contre-indication absolue en cas d'acidémie propionique.",
  "safety_en": "No NIH supplemental Tolerable Upper Intake Level (UL) is established. EFSA (2014, E280–E283) found no genotoxicity or carcinogenicity concern and no safety concern at authorized food-additive levels (mean intake 0.7–21.1 mg/kg/day; P95 3.6–40.8 mg/kg/day), but declined to set a numerical ADI due to reversible esophageal epithelial hyperplasia (site-of-contact irritation) in a 90-day dog study (NOAEL 0.3%, LOAEL 1% diet). US FDA-affirmed GRAS as an antimicrobial preservative (21 CFR 184.1784). No dedicated NIH LiverTox hepatotoxicity entry exists. Key caveats: sodium load (23.9% Na — caution in hypertension, heart failure, CKD, and sodium-sensitive drugs such as diuretics, antihypertensives, lithium, or corticosteroids), acute insulin resistance signal (Tirosh 2019), and strict contraindication in propionic acidemia.",
  "human_evidence_fr": "Aucune méta-analyse sur le vieillissement. Essais directs au propionate de sodium : Venter 1990 (n=20 jeunes femmes, 7,5 g/j, 7 sem., double aveugle) : cholestérol total inchangé, HDL +9,5 %, mais triglycérides +16,7 % (p<0,02) et baisse modeste de glycémie/insuline. Chambers 2018 (n=18, aigu, 6 845 mg vs NaCl) : hausse minime de la dépense énergétique de repos (+0,045 kcal/min, p=0,036) et de l'oxydation lipidique sans effet glycémique. Brauckmann 2022 (n=32 VIH+, non randomisé, 12 sem.) : amélioration lipides/glycémie, baisse de cytokines, mais diminution des Treg et IL-10. Preuves indirectes d'autres formes : Haghikia 2022 (RCT NCT03590496, n=62, propionate de calcium 1 g/j, 8 sem.) : LDL −8,1 % (p=0,016) ; Duscha 2020 (SEP, ouvert) : hausse des Treg ; Tirosh 2019 (RCT repas) : hausse glucagon, FABP4, noradrénaline et insulinorésistance.",
  "human_evidence_en": "No human aging meta-analyses exist. Direct oral sodium propionate studies: Venter 1990 (double-blind, n=20 young women, 7.5 g/day, 7 wk) found no total cholesterol drop, HDL +9.5% (p<0.05), triglycerides +16.7% (p<0.02), and lower fasting glucose/insulin peak. Chambers 2018 (acute crossover RCT, n=18, 6,845 mg vs NaCl) showed modest resting energy expenditure (+0.045 kcal/min, p=0.036) and lipid oxidation (+0.012 g/min, p=0.048) without glucose/insulin changes. Brauckmann 2022 (non-randomized, n=32 PLHIV, 12 wk) noted improved lipids/glycemic markers and lower pro-inflammatory cytokines, yet decreased Tregs and IL-10. Distinct forms: Haghikia 2022 (RCT NCT03590496, n=62, calcium propionate 1 g/day, 8 wk) cut LDL −8.1% (p=0.016); Duscha 2020 (open-label MS) raised Tregs; Tirosh 2019 (meal RCT) elevated glucagon, FABP4, norepinephrine, and insulin resistance.",
  "pk_liver_fr": "Le propionate colique subit un très fort effet de premier passage hépatique. Dans l'étude isotopique de Boets 2017 (n=12 sujets sains, gélules à libération colique marquées au 13C), la biodisponibilité systémique du propionate n'est que de 9 % (contre 36 % pour l'acétate et 2 % pour le butyrate) ; 6 % sont incorporés dans le glucose (néoglucogenèse hépatique), la majorité est oxydée en CO2 expiré et <0,05 % est excrétée inchangée dans les urines. Chez l'humain opéré (Bloemen 2009, n=22), la captation hépatique (−5,6 µmol/kg/h, p=0,0002) équilibre la libération intestinale, ne laissant qu'un faible passage splanchnique net (1,2 µmol/kg/h). En cirrhose stable avec shunt TIPSS (Bloemen 2010, n=12), le foie conserve une clairance notable (3,1 µmol/kg/h), mais la marge de sécurité face à des doses orales élevées est réduite.",
  "pk_liver_en": "Colonic propionate undergoes extensive hepatic first-pass extraction. In a 13C stable-isotope colon-delivery study (Boets 2017, n=12 healthy adults), systemic availability of propionate was only 9% (vs 36% acetate, 2% butyrate); 6% was incorporated into glucose via hepatic gluconeogenesis, most was oxidized to exhaled CO2, and <0.05% appeared unchanged in urine. Intraoperative human splanchnic measurements (Bloemen 2009, n=22) confirmed hepatic uptake (−5.6 µmol/kg/h, p=0.0002) matched gut release, yielding minor net splanchnic release (1.2 µmol/kg/h). In stable cirrhosis with TIPSS (Bloemen 2010, n=12), hepatic propionate uptake persisted (3.1 µmol/kg/h), though shunting reduces clearance reserve against supraphysiologic oral boluses. Free oral salts absorb faster proximally than colonic fermentation.",
  "pmids": [
    "34597388",
    "32160527",
    "31019023",
    "29134744",
    "2159696",
    "35176190",
    "27510655",
    "19523724"
  ],
  "refs": [
    {
      "label": "Haghikia et al., 2022 — Eur Heart J (RCT LDL)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34597388/"
    },
    {
      "label": "Tirosh et al., 2019 — Sci Transl Med (insulin resistance)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31019023/"
    },
    {
      "label": "Boets et al., 2017 — J Physiol (9% bioavailability)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27510655/"
    },
    {
      "label": "EFSA ANS Panel, 2014 — E 280–E 283 Re-evaluation",
      "url": "https://doi.org/10.2903/j.efsa.2014.3779"
    },
    {
      "label": "ClinicalTrials.gov — NCT03590496 (calcium propionate)",
      "url": "https://clinicaltrials.gov/study/NCT03590496"
    },
    {
      "label": "EFSA NDA Panel, 2025 — Inulin-propionate ester NF",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40708711/"
    }
  ]
}
```