<!-- task_key=supplement_red_team:dmae_pyroglutamate | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Audit — `dmae_pyroglutamate` (Staged Tier 4)

**Verdict: `REJECT` current staged text for factual revision — retain Tier 4 classification.**

Tier 4 (insufficient / unfavorable human evidence) is the **right evidence tier** for DMAE pyroglutamate, and all 8 staged PMIDs are valid on NCBI PubMed. However, the staged entry should not be published as written because it contains (1) a major false negative claim that omits the largest human RCT of DMAE pyroglutamate itself, (2) a direct mischaracterization of PMID 35959800, (3) unresolved "not verified / not consulted" placeholders for EFSA, NIH, and LiverTox, and (4) minor citation/consistency gaps.

## 1. Major Findings Requiring Revision

1. **False "single human study / no older-adult trial" claim — omits PMID 22330824 (V0191)**
   - The staged `verdict_en`/`fr` and `human_evidence_en`/`fr` claim there is *"a single human study"* and *"no randomized trial on aging, cognition in older adults"*.
   - **Verified live on PubMed (`esummary` + `efetch`)**: **PMID 22330824** — Dubois B et al., 2012, *J Alzheimers Dis*, *"Effect of six months of treatment with V0191 in patients with suspected prodromal Alzheimer's disease"*. V0191 is **DMAE pyroglutamate** (confirmed via secondary clinical/manufacturer documentation).
   - Design & result: multicenter RCT of **242 patients** with suspected prodromal AD randomized ~1:1 to **1,500 mg once daily** vs placebo for **24 weeks**. **No statistically significant differences** in cognitive function (ADAS-cog responder rate primary outcome, memory, executive function, attention, function, or apathy) were observed vs placebo (despite trends at week 12 and conversion rates).
   - Impact: This directly contradicts the staged entry's core summary, supplies the key missing clinical dose (`1,500 mg/day` for 24 weeks), and further reinforces **Tier 4**.

2. **Misrepresentation of PMID 35959800 (Cohen et al., 2022)**
   - Staged `safety_fr`/`safety_en` states US cognitive supplements contained **"undeclared or mislabelled centrophenoxine"** (*"non déclarée ou mal dosée"*).
   - Actual PubMed abstract: inclusion criteria explicitly required that products list **`"centrophenoxine" as a declared ingredient`**. All 7 products contained centrophenoxine (79–251 mg/serving; 237–752 mg/day at max label intake), and only **1 of 7 (14%)** was within ±10% of the labelled amount. It is **FDA-unapproved, declared, and misdosed** — not "undeclared". It also tested centrophenoxine (meclofenoxate), a related prodrug, rather than DMAE pyroglutamate products specifically.

3. **Unresolved regulatory & LiverTox placeholders**
   - The staged entry leaves EFSA/NIH upper limits and LiverTox as *"not verified / not consulted"*. Red-team verification found:
     - **EFSA**: No Tolerable Upper Intake Level (UL) or formal oral supplement safety threshold exists for DMAE. An EU Article 13(1) health-claim dossier for 2-dimethylaminoethanol hydrogentartrate ("mental energy") was **non-authorised** (causal relationship not established).
     - **NIH / ODS / FDA**: No official UL established. Prescription *Deaner* (deanol p-acetamidobenzoate) was voluntarily withdrawn from the US market in 1983.
     - **LiverTox (NCBI Bookshelf NBK547852)**: **No dedicated monograph** exists for DMAE, deanol, or DMAE pyroglutamate (absence of a monograph ≠ proven zero hepatotoxicity).
     - **Developmental toxicity context**: NTP evaluated DMAE bitartrate prenatally in rats (high doses showed no major overt malformations, only minor skeletal variations), while earlier in vitro work raised concerns about embryonic choline-pathway disruption — supporting the pregnancy caution.

## 2. Verification of Staged PMIDs (`esummary` + `efetch`)

| PMID | PubMed Status & Key Check |
| :--- | :--- |
| **19756528** | Valid (Blin et al., Dec 2009, *Psychopharmacology (Berl)*, RCT). Rat + healthy young males, IV scopolamine; positive Buschke test and slight significant choice reaction time. Dose is omitted from the abstract. |
| **7020434** | Valid (Fisman et al., Jul 1981, *Am J Psychiatry*). 27 AD patients; 6/13 drug-arm withdrawals in first 5 weeks (drowsiness, retardation, increased confusion, mild BP rise); no significant benefit. |
| **29553158** | Valid (Tammenmaa-Aho et al., Mar 2018, *Cochrane Database Syst Rev*). 14 small trials (5–60 people); very low-quality evidence (RR 0.89, 95% CI 0.65–1.23; 4 RCTs, n=27); little place in routine practice. Covers cholinergic drugs broadly. |
| **6942835** | Valid (George et al., Mar 1981, *Aust N Z J Psychiatry*, RCT). 33 patients, 1 g or 2 g deanol/day vs placebo × 30 days; reduction at 2 g/day (n=11, 6 substantial); authors judge further studies at this dose unwarranted. |
| **31100288** | Valid (Shipkowski et al., Sep 2019, *Toxicol Appl Pharmacol*). Rat/mouse ADME accurately summarized; also notes **N,N-dimethylnitrosamine was not detected** (worth adding for balance). Contrast briefly with rat microdialysis increases in **19756528**. |
| **35959800** | Valid, **text inaccurate** (see Finding #2: declared & unapproved, not undeclared). |
| **37735938** | Valid (Krug et al., Nov–Dec 2023, *Drug Test Anal*). Accurate Cmax (100–250 µg/mL at 2–5 h after 130 mg oral deanol, n=6). Worth noting overlap with **meclofenoxate** (WADA-prohibited stimulant). |
| **1756771** | Valid (Haug & Holzgraefe, 1991, *Eur Neurol*, Case Report). 10-year deanol use → orofacial/respiratory dyskinesia, partial remission post-stop. |

## 3. Additional Fixes Required

- **`refs` list mismatch**: `pmids` contains 8 IDs, but `refs` lists only 6 (`37735938` and `1756771` are missing). Add both plus **22330824** upon revision.
- **Clinical framing**: Keep Tier 4 and non-directive phrasing, add **22330824** (V0191 1,500 mg/day × 24 weeks, null outcome), and verify full-text adverse events from **22330824** if available before resubmission.
- **Minor EU/athlete note**: Clarify that DMAE lacks broad EU food-supplement authorization/claims and flag the WADA meclofenoxate metabolite overlap noted in **37735938**.