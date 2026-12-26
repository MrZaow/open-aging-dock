<!-- task_key=deep_red_team:cd38_BROAD_04290:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 6 Deep Red-Team Audit: Tecovirimat (`cd38_BROAD_04290`)

**Target:** Human CD38 (`CHEMBL4660`, ADP-ribosyl cyclase / cyclic ADP-ribose hydrolase 1)  
**Candidate:** Tecovirimat (TPOXX / ST-246; PubChem CID `16124688`; CAS `869572-92-9`, `816458-31-8`; `CHEMBL5315121` / `CHEMBL485653`)  
**In Silico Baseline:** Consensus docking `-10.576 kcal/mol`; MD verdict `STABLE_BINDER`  
**Final Verdict:** **`PATENT_BLOCK`** | **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY`**

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Search
- **Blocking Orange Book Portfolio (FTO Risk: HIGH):** Tecovirimat (SIGA Technologies; oral capsule **NDA 208627**, IV solution **NDA 214518**) is protected by multiple FDA Orange Book-listed patents covering composition of matter, polymorphic forms, cyclodextrin/liquid formulations, and methods of use (including US `7,737,168`, US `8,124,643`, US `9,339,466`, US `10,576,165`, and US `11,890,270`). Active exclusivity and patent expirations extend to **March 2031 – August 2032**, blocking generic entry and commercial repurposing of unmodified tecovirimat without a license.
- **PubMed & Literature Novelty:** Pre-fetched `pubmed_novelty` returned `0` hits and targeted web/literature searches found **no prior art** linking tecovirimat to **CD38**, **NAD+ metabolism**, **cellular senescence**, or **aging/longevity**. Mechanistic repurposing novelty is high, so a *method-of-use* patent for CD38 inhibition could theoretically be filed, but composition-of-matter patents still block commercial deployment until 2031–2032.

---

## 2. ChEMBL Selectivity, Close Analogs & Counter-Screen Requirements
- **ChEMBL Bioactivity Profile:**
  - `CHEMBL5315121` (Tecovirimat monohydrate, `max_phase = 4.0`): `0` curated bioactivities.
  - `CHEMBL485653` (parent SMILES): `3` curated records—potent antiviral activity against Vaccinia virus (`CHEMBL613493`, `IC50 = 10.0 nM`, `pChEMBL = 8.00`), low cytotoxicity in Vero cells (`CHEMBL391`, `CC50 = 1,276,000 nM`), and a selectivity ratio (`CHEMBL612545`) of `127,600`.
  - *Query limitation:* The ChEMBL `>= 0.70` Tanimoto SMILES similarity endpoint timed out during automated lookup; however, published ST-246 SAR confirms the tricyclic core, diacylhydrazine linker, and `4-CF3-benzoyl` moiety are tightly tuned for orthopoxvirus **VP37 (F13L)** inhibition.
- **Required Biochemical & Selectivity Counter-Screens:**
  1. Direct human **CD38 (`CHEMBL4660`)** enzymatic inhibition (`IC50` for both NAD+ glycohydrolase and ADP-ribosyl cyclase activities, plus jump-dilution reversibility).
  2. Host NAD+-consuming enzyme selectivity panel (**PARP1/2**, **SARM1**, **SIRT1–7**) to rule out non-specific nicotinamide-pocket or covalent/reactive hydrazide artifacts.
  3. If CD38 activity is confirmed, scaffold-hopping away from SIGA's Orange Book claims is mandatory to establish FTO.

---

## 3. Oral Bioavailability, Clinical PK & Dose Realism
- **Physicochemical & Absorption Profile:** MW `376.3`, XLogP `2.6`, `1` rotatable bond; practically insoluble in water. Human oral bioavailability is **`~48%`**, with strong food dependence: taking capsules within 30 minutes of a moderate/high-fat meal (~600 kcal, 25 g fat) increases `AUC` by **`~39%`** (`Tmax` median `6 h` [range 2–24 h]; steady-state `Tmax ~4 h`).
- **Metabolism & Clearance:** Cleared via **amide hydrolysis** and **UGT1A1 / UGT1A4 glucuronidation** (sensitive to UGT1A1 polymorphisms such as Gilbert's syndrome and UGT modulators). Terminal elimination `t1/2 ≈ 19 h` (CV `~29%`).
- **Clinical `Cmax` vs. Predicted Affinity:** At the standard adult oral dose (**600 mg BID** for <120 kg), steady-state total `Cmax` is **`2,159 ng/mL`** (`~5.74 µM`) and `AUC_0-24` is `29,816 hr·ng/mL`. With **`~80%` human plasma protein binding** (`fu ≈ 0.20`), estimated **unbound `Cmax` is `~1.15 µM` (`~432 ng/mL`)**.
- **Translational Realism:** While `~1.15 µM` unbound `Cmax` could engage a genuine sub-micromolar CD38 binder, 600 mg BID is a high-burden acute antiviral regimen (not an OTC/low-dose supplement), and actual CD38 potency is unverified.

---

## 4. Safety, Toxicity Flags (AMES / hERG / DILI) & Regimen Classification
- **hERG / QT:** Clean. In vitro hERG inhibition was only `~7%` at `30 µM` (well above clinical unbound `Cmax`), and the FDA label confirms no clinically relevant QTc prolongation.
- **AMES / Genotoxicity:** Clean. Parent compound tested negative in the Ames test, mouse lymphoma assay, and *in vivo* mouse micronucleus assay (regulatory monitoring applies only to trace synthesis impurities).
- **DILI / Hepatic:** Low clinical DILI signal; FDA label indicates no clinically significant PK changes in Child-Pugh A, B, or C hepatic impairment.
- **Chronic-Use Liabilities & Regimen Fit (`INTERMITTENT_PULSE_ONLY`):**
  1. **No carcinogenicity studies** have been conducted (blocking chronic daily longevity positioning).
  2. **Nonclinical CNS toxicity:** Repeat-dose dog studies showed tonic/clonic **convulsions and seizure EEG activity** at higher exposure multiples.
  3. **Clinically significant DDI risk:** Weak **CYP2C8 inhibitor** and weak **CYP3A4 inducer**; co-administration with repaglinide (2 mg) caused **mild-to-moderate hypoglycemia in 10/30 healthy subjects**.
  4. **Duration cap:** Standard approved course is 14 days; the longest completed safety trial (**`NCT04971109`**, Phase 3) covers only **28 days**—no multi-year chronic safety data exist.

---

## 5. Lab & OTC Access
- **Commercial / Regulatory Status:** Strictly **prescription-only** (`TPOXX`); **no generic equivalent exists**. Global supply is tightly constrained and primarily procured/distributed via government biodefense stockpiles (e.g., U.S. Strategic National Stockpile) for smallpox/orthopoxvirus countermeasures. (Note: recent RCTs such as STOMP/PALM007 showed lack of efficacy in typical mpox, and EMA advised against routine mpox use.)
- **Research Access:** Available as a research reagent (`ST-246`, CAS `869572-92-9` / `816458-31-8`) from chemical suppliers for *in vitro* CD38 enzymatic validation, but **unsuitable for OTC or off-label clinical longevity translation** before 2031–2032 patent expiry.