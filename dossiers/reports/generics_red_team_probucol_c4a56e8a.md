<!-- task_key=generics_red_team:probucol | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Review: `probucol` (Proposed Tier 4, Rx)

## Verdict: `REJECT` (staged draft blocked from verbatim publication; Tier 4 appropriate once revised)

**Bottom line:** Every staged PMID is genuine and accurately summarized, `rx: true` is set, and doctor-discussion framing is strict (no personal dosing advice). Zero human longevity evidence exists, making Tier 4 the right eventual classification. However, the staged copy cannot ship verbatim because it contains **unresolved draft placeholders (`"mémoire, non vérifié"` / `"from memory, not verified"`)** in 3 FR/EN fields (6 occurrences total), omits explicit cardiac contraindications and magnesium monitoring for a drug with cumulative QT-prolongation / torsades de pointes (TdP) risk, drops `24211675` from `refs`, and omits a major comparator caveat in `25898372`.

---

## 1. PMID Verification (Live NCBI PubMed `efetch` / `esummary`)

All **7 staged PMIDs** passed live verification against PubMed abstracts:

- **PMID 32336695** (*J Atheroscler Thromb*, 2021 — PROSPECTIVE): n=876 Japanese CHD patients (438 vs 438), probucol 500 mg/day + lipid-lowering therapy vs lipid-lowering therapy alone, >3 years. Trend toward fewer composite CV/cerebrovascular events despite marked HDL-C reduction; **not statistically significant**. *Accurate.*
- **PMID 33867420** (*J Atheroscler Thromb*, 2022 — PROSPECTIVE + IMPACT integrated analysis): n=1,025 Japanese/Korean/Chinese CAD patients. Adjusted HR 0.67 (95% CI 0.44–1.03); no carotid IMT difference; subgroup with HDL-C drop ≥6.25 mg/dL had fewer events (p=0.024); no excess severe ventricular arrhythmias. *Accurate.* (Nuance: 876 + 281 = 1,157 across parent trials vs 1,025 integrated; worth flagging briefly.)
- **PMID 32336696** (*J Atheroscler Thromb*, 2021 — IMPACT): n=281, 3 arms (statin alone, statin+probucol, statin+probucol+cilostazol), open-label blinded-endpoint (PROBE), 3 years. No significant difference in mean carotid IMT (−0.12 vs −0.11 vs −0.16 mm); MACCE 10.8% vs 4.4% vs 6.9% (p=0.35). *Accurate.* (Note: open-label design not mentioned.)
- **PMID 25898372** (*PLoS One*, 2015 — PCI restenosis meta-analysis): 15 RCTs, n=859; binary restenosis RR 0.52 (0.40–0.68) per patient, RR 0.59 (0.43–0.80) per vessel, MACE RR 0.69 (0.51–0.93). **Missing caveat:** control patients received **no lipid-lowering therapy**, limiting applicability to contemporary statin + drug-eluting stent care.
- **PMID 36930109** (*Medicine (Baltimore)*, 2023 — CI-AKI meta-analysis): 14 RCTs, n=3,306; probucol + hydration vs hydration alone, OR 0.33 (0.25–0.44). *Accurate*, though heavily draws on Chinese databases and authors call for larger multicenter RCTs. Minor FR/EN mismatch: `verdict_fr` says *"qualité limitée"* while `verdict_en` says *"small trials"*.
- **PMID 27493100** (*Arterioscler Thromb Vasc Biol*, 2016 — NCT01726816): 16-week double-blind RCT in albuminuric T2DM on RAS blockade (250 mg/d n=44, 500 mg/d n=41, placebo n=41; total n=126). Failed to lower UACR. QT prolongation occurred in 2 subjects (250 mg/d) and 1 (placebo). *Accurate.* (Minor: add total n=126 and 0 events reported in 500 mg/d.)
- **PMID 24211675** (*Eur J Pharmacol*, 2013 — conscious dogs): Indirect hERG expression/trafficking inhibitor (not direct channel blocker). Repeated oral dosing markedly augmented QTc prolongation time-dependently without rising plasma concentration; additive with moxifloxacin. *Accurate*, **but missing from `refs` array (6 refs vs 7 pmids).**

**Additional integrity / safety context verified:**
- **Retracted renal literature (NOT cited by staged entry — good):** *Redox Biol* issued Oct 2026 retraction notices for its 2017 probucol diabetic-nephropathy paper (**PMID 42660800**) and 2019 corrigendum (**PMID 42660801**). Keep excluded.
- **hERG trafficking mechanism context:** **PMID 26926294** (*Curr Cardiol Rev*, 2016), **PMID 20676275** (*Curr Cardiol Rev*, 2009), **PMID 17956279** (*Biochem Soc Trans*, 2007) corroborate drug-induced hERG trafficking disruption, QT prolongation, and fatal arrhythmias.

---

## 2. Clinical Framing & Blocking Defects

**Passing:**
- `rx: true`, explicit prescription requirement, no personal dosing advice, trial doses clearly framed as study regimens only.
- Off-label / unsupported anti-aging status clearly stated; no longevity claims.

**Required Fixes Before Approval (Blocking):**
1. **Remove all 6 `"mémoire, non vérifié"` / `"from memory, not verified"` placeholders** in `profile_fr/en`, `safety_fr/en`, and `pk_liver_fr/en`.
2. **Regulatory status (`profile_fr/en`):** State verified status — brand *Lorelco* was voluntarily discontinued/withdrawn from the US market (~1995; FDA Orange Book Discontinued list); no central EMA authorization (national phasing out in most of Western Europe); remains approved/marketed in Japan, South Korea, and China.
3. **Explicit contraindications & monitoring (`safety_fr/en`):**
   - Add explicit contraindications/major warnings: congenital or acquired long QT syndrome, baseline QTc prolongation, history of TdP or severe ventricular arrhythmias, severe heart failure/electrical instability, and concomitant QT-prolonging drugs (e.g., fluoroquinolones, macrolides, Class IA/III antiarrhythmics, antipsychotics).
   - Add **serum magnesium (magnésémie)** alongside potassium, lipid panel (marked HDL-C drop), liver enzymes, and **serial ECG/QTc monitoring after repeated dosing** (given delayed cumulative hERG downregulation in `24211675`). Note pregnancy/breastfeeding discussion with physician.
4. **PK & hepatic profile (`pk_liver_fr/en`):** Replace the placeholder with verified reference PK: extremely lipophilic, slow/erratic GI absorption enhanced by meals, extensive adipose/plaque accumulation, initial plasma half-life ~50–62 h with multi-compartment terminal elimination extending over months (~120+ days), mainly biliary/fecal excretion (~84%) and minimal renal clearance (<2%). Note that LiverTox does not classify probucol as a prominent cause of clinically apparent acute DILI (small studies even explored antioxidant effects on transaminases).
5. **Evidence caveats & ref parity:** Add `https://pubmed.ncbi.nlm.nih.gov/24211675/` to `refs`; note `"no lipid-lowering drug"` comparator in `25898372`; align FR/EN phrasing on `36930109` quality; note open-label PROBE design of `32336696`.

---

## 3. Conclusion

No safety misrepresentation or hallucination was found, and **Tier 4** is appropriate given negative primary CV/IMT/albuminuria endpoints, lack of human longevity data, and TdP/QT-prolongation risk. Rejecting the **current staged text** prevents shipping unfinished `"from memory, not verified"` clinical safety copy; resubmit after applying fixes 1–5 for Tier 4 approval.