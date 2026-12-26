<!-- task_key=pk_cmax_audit:ephx2_BROAD_03466 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: Piperidolate (`ephx2_BROAD_03466`)

## 1. Candidate & Regulatory Overview
- **Candidate:** Piperidolate (piperidolate hydrochloride; brand name **Dactil** / Japan **Dactil 50 mg** [ダクチル錠50mg], Kissei Pharmaceutical)
- **Identifiers:** PubChem CID `4839` | CAS `82-98-4` | ChEMBL `CHEMBL1623992` (free base) / `CHEMBL1511957` (HCl) | DrugBank `DB13351` | DrugCentral `2190`
- **Physicochemical Properties:** MW `323.4 g/mol` (free base; `359.90 g/mol` HCl), `XLogP = 4.4` (ChEMBL ALogP `3.85`), `PSA = 29.54 Å²`, `HBD = 0`, `HBA = 3`, `Rotatable Bonds = 6`, `0` Lipinski Ro5 violations.
- **Primary Mechanism & Regulatory Status:** Legacy (1950s) synthetic tertiary-amine **antimuscarinic / anticholinergic** GI smooth-muscle antispasmodic. **Discontinued in the US**; still marketed in Japan (PMDA-regulated) for GI spasm/hypermotility.
- **Target & Docking Score:** Soluble epoxide hydrolase (`sEH` / `EPHX2`, ChEMBL `CHEMBL2409`); consensus docking score `-8.725 kcal/mol`.

---

## 2. Human Dosing & Clinical Pharmacokinetics
| Parameter | Value / Status | Source / Notes |
| :--- | :--- | :--- |
| **Clinical Oral Regimen** | **150–200 mg/day** (50 mg TID–QID, Japan PMDA/Kissei label); historically **100 mg TID–QID** (300–400 mg/day, US Dactil) | Kissei / PMDA package insert; historical US compendia |
| **Oral Bioavailability (`%F`)** | **Not established** in humans | PMDA/Kissei Interview Form explicitly states *"no applicable data"* (drug predates modern PK profiling); rapid duodenal absorption in rats |
| **Human Total `Cmax`** | **Not established** | `0` human PK studies in PubMed / EuropePMC (`39` total piperidolate hits, none clinical PK). Rat `14C`-oral reference: `14 µg eq./mL` (~`43.3 µM` total radioactivity eq.) at `Tmax = 30 min` (Kissei IF) |
| **Plasma Protein Binding (`fu`) & Unbound `Cmax`** | **Not established** | High lipophilicity (`XLogP = 4.4`) predicts substantial plasma protein binding (low `fu`), so unbound human `Cmax` cannot be verified |
| **Half-life (`t1/2`)** | **Not established** in humans | Rat `14C` reference `t1/2 ≈ 3 h` (Kissei IF); TID–QID human dosing reflects short functional duration |
| **BBB Penetration** | **Likely CNS-penetrant** (no experimental human CSF `Kp,uu`) | Tertiary amine with `MW 323.4`, `XLogP 4.4`, `PSA 29.54 Å²`, `0 HBD`; central anticholinergic liability and in silico CNS AD repurposing flags (PMID `35386099`, `37240740`) |

---

## 3. Target Potency Comparison (`EPHX2`) & ClinicalTrials.gov
- **Experimental `EPHX2` Potency:** ChEMBL contains **0 bioactivity measurements** (`IC50`, `Ki`, or inhibition %) for piperidolate (`CHEMBL1623992` / `CHEMBL1511957`) against human `EPHX2` (`CHEMBL2409`). The `-8.725 kcal/mol` consensus docking score is purely computational and unvalidated in vitro.
- **Unbound `Cmax` vs. Potency:** Because human `%F`, total `Cmax`, and `fu` are unknown—and `EPHX2` `IC50` is unmeasured—therapeutic target coverage cannot be established. Even if oral absorption is moderate, high lipophilicity (`XLogP 4.4`) likely limits free systemic concentration (`Cmax,u`), while off-target qHTS screens (`CHEMBL1201862`, `CHEMBL3039007`) show micromolar `CYP2D6` (`1.58 µM`), `CYP3A4` (`10–15.8 µM`), potent `CYP1A2` (`AC50 = 1.259 nM`), and `OATP1B1/1B3` (`65.6%`/`96.0%`) inhibition liabilities.
- **ClinicalTrials.gov:** **0 registered trials** (`clinical_trials_count = 0`) for piperidolate across all indications, including aging and age-related diseases. Only computational Alzheimer's disease network-repurposing papers appear in literature (PMID `35386099`, PMID `37240740`).

---

## 4. Safety Assessment & Verdict: `PK_SAFETY_BLOCK`
- **Chronic Aging Safety Block:** Piperidolate is a systemically active, BBB-penetrant **anticholinergic (muscarinic receptor antagonist)** whose clinical dosing (150–400 mg/day) directly drives strong peripheral and central **anticholinergic burden**.
- **Geriatric & Organ-System Contraindications:** Anticholinergics are flagged under the **AGS Beers Criteria** as Potentially Inappropriate Medications (PIMs) in older adults due to elevated risk of cognitive decline, delirium, falls, blurred vision, constipation, and urinary retention. The PMDA/Kissei label explicitly contraindicates piperidolate in **angle-closure glaucoma**, **prostatic hyperplasia with urinary obstruction**, **serious cardiac disease**, and **paralytic ileus**.
- **Conclusion:** Coupled with unestablished human PK (`%F`, `Cmax`, `fu` unknown), US market discontinuation, DDI liabilities (`CYP1A2`/`CYP2D6`/`OATP1B3`), and zero experimental `EPHX2` activity data, piperidolate's antimuscarinic and CNS safety profile **blocks chronic administration** in an aging population (**`PK_SAFETY_BLOCK`**).