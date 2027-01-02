<!-- task_key=generics_red_team:tacrolimus | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

# Red-Team Review — `tacrolimus` (Tier 4, Rx)

**Verdict:** `APPROVE` (Tier 4 retained; recommended label-backed editorial refinements prior to final publication)  
**Independence:** Conducted independently of `exclude_node` (`agent-57cc8c`). No repository files edited, no git commands run, no direct database submission performed.

## 1. Tier Calibration & Longevity Evidence
- **Proposed Tier 4 (`rx: true`) is accurate.** Tacrolimus is a narrow-therapeutic-index calcineurin inhibitor carrying FDA Boxed Warnings (malignancies and serious/opportunistic infections) with **zero human longevity or anti-aging clinical trials**.
- A targeted NCBI PubMed query (`tacrolimus AND (longevity OR aging OR healthspan OR lifespan) AND (randomized OR clinical trial)`) returned 19 records; inspecting the top 10 confirmed only elderly transplant-recipient studies, adherence trials, or unrelated papers—no anti-aging or healthspan intervention trials.
- Cross-check with NIA ITP / pharmacology: tacrolimus binds FKBP12 like rapamycin (sirolimus) **but inhibits calcineurin, not mTORC1**, and is not an ITP lifespan-extending compound. Adding a 1-sentence FR/EN distinction prevents lay confusion with rapamycin.
- Do **not** upgrade to Tier 2 or Tier 3 (`DOWNGRADE_TIER_2` / `DOWNGRADE_TIER_3` would be unsafe and unsupported).

## 2. PubMed Verification (`esummary.fcgi` / `efetch.fcgi`)
All three staged PMIDs are valid, exact, and faithfully summarized without fabricated effect sizes:

| PMID | Verified Citation | Staged Claim Audit |
| :--- | :--- | :--- |
| **18094377** | *N Engl J Med* 2007;357(25):2562-75 (Ekberg et al., ELITE-Symphony, NCT00231764) | **Exact.** 1645 kidney-transplant recipients; 12-mo mean GFR 65.4 vs 56.7–59.4 mL/min; BPAR 12.3% vs 25.8% (standard-dose cyclosporine); graft survival 94.2% (vs 93.1% low-dose CsA, 89.3% standard CsA & low-dose sirolimus; P=0.02). Minor note: GFR was **Cockcroft-Gault calculated** (not measured); sirolimus arm had 37.2% BPAR and 53.2% SAEs (vs 43.4–44.3%). |
| **25299636** | *Am J Ther* 2016;23(3):e810-24 (Liu et al.) | **Exact.** 27 RCTs, 6137 renal-transplant patients; qualitative directions match abstract (lower mortality, graft loss, acute rejection, hypercholesterolemia vs cyclosporine, but **higher new-onset diabetes**). Staged text properly avoids inventing RR/CI figures absent from the abstract. |
| **24628478** | *Curr Med Res Opin* 2014;30(8):1473-87 (Goring et al.) | **Exact.** 28 RCTs (tacrolimus vs CsA) + 3 (belatacept vs CsA); comparable graft and patient survival; belatacept GFR advantage vs tacrolimus clinically meaningful but non-significant; highlights CNI nephrotoxicity. Suggest adding journal name and trial counts in `refs`. |

Recent pre-fetched PubMed reviews independently verified (`efetch.fcgi`) further support narrow-therapeutic-index variability concerns: **PMID 43260531** (*Front Pharmacol* 2026) and **PMID 43237251** (*Ther Drug Monit* 2026; 47 studies) link high tacrolimus intra-patient variability (IPV) to rejection, de novo DSA, graft loss, and mortality in kidney/liver transplantation.

## 3. Clinical Framing & Safety/Monitoring Audit
- **Doctor-discussion framing:** **PASS.** Both FR and EN texts enforce `rx: true`, explicitly forbid personal dosing, and direct discussion to a physician.
- **Label gaps to harden before publish (verified against FDA Prograf prescribing information):**
  1. **Remove `"(mémoire, non vérifié)"` / `"(memory, not verified)"`** in `safety` and `pk_liver`: CYP3A4/CYP3A5 hepatic & gut-wall metabolism, reduced clearance/prolonged half-life in severe hepatic impairment (Child-Pugh >= 10), hypersensitivity contraindication (plus HCO-60 for IV formulation), and Boxed Warnings (lymphoma/skin malignancy; serious bacterial/viral/fungal/protozoal opportunistic infections; prescribing restricted to experienced transplant/immunosuppression specialists) are confirmed. Add an official regulatory label citation (FDA Prograf / EMA SmPC) to `refs`.
  2. **Expand blood-test & clinical monitoring:** keep trough levels, eGFR, glucose/HbA1c, K+, lipids, BP; **add** serum **magnesium** (hypomagnesemia), **neurotoxicity / PRES** monitoring, **ECG / QT/QTc prolongation** caution (avoid in congenital long QT), **liver function** in hepatic impairment, and **thrombotic microangiopathy (TMA)** risk (notably with sirolimus).
  3. **Add critical interaction/formulation warnings:** avoid **grapefruit/grapefruit juice** and **live vaccines**; highlight strong **CYP3A4 inhibitors** (e.g., voriconazole, posaconazole, ketoconazole, ritonavir, clarithromycin) and **inducers** (e.g., rifampin, carbamazepine, St. John's wort); state **immediate-release and extended-release products are NOT interchangeable** (medication-error risk of rejection or toxicity).
  4. **Scope polish:** in `subtitle_fr/en`, specify **systemic (oral/IV)** tacrolimus to distinguish it from topical dermatologic use and rare off-label autoimmune settings (e.g., nephrotic syndrome, pre-fetched **PMID 43263826**).

**Bottom line:** Zero hallucinated PMIDs or figures, exact Tier 4 calibration, and strict Rx doctor-only framing justify `APPROVE`, with the targeted FDA-label and monitoring refinements above recommended before final release.