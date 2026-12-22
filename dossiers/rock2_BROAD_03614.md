# Tier 1 Primary Audit: Pruvanserin (`BROAD_03614`) vs. ROCK2 (`CHEMBL2973`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional; not cleared for chronic daily geroprotective dosing without experimental ROCK2 validation, kinome selectivity, hERG/QT data, and human PK disclosure)*

---

## 1. Compound Identity & Commercial / Regulatory Status
- **Name / Codes:** Pruvanserin (`CHEMBL1215661`, free base; `CHEMBL2104980`, HCl salt); developmental aliases **EMD 281014** (Merck KGaA) and **LY2422347** (Eli Lilly).
- **Identifiers:** `CAS:443144-26-1`; PubChem `CID:6433122`; SMILES: `N#Cc1c[nH]c2c(C(=O)N3CCN(CCc4ccc(F)cc4)CC3)cccc12`.
- **Physicochemical Profile:** MW `376.4` Da, XLogP `3.1`, `4` rotatable bonds, QED `0.7607`, `max_tanimoto = 0.2159` vs. known ROCK2 binders.
- **Regulatory / OTC Availability:** **Discontinued Phase 2 investigational small molecule** (`NCT00259311` completed for primary insomnia; no FDA/EMA approval and **not available OTC**). Commercial availability is restricted to research-grade chemical reagents.

---

## 2. Docking Pose & PubMed Novelty Assessment
- **Docking Summary (`ROCK2`, `CHEMBL2973`, `UniProt:O75116`):** Consensus score `-10.354 kcal/mol` (`conf1 = -10.376`, `conf2 = -10.331`) with `12` total contacts and only `1` polar contact.
- **Binding-Site Verification:** All 10 contacted residues map directly to the canonical human ROCK2 (`UniProt:O75116`, 1388 aa) ATP-binding cleft within the kinase domain (`92–354`): P-loop (`ILE98`, `ARG100`, `GLY101`), `ALA119`, catalytic `LYS121`, `LEU123`, `PHE136`, gatekeeper `MET169`, `LEU221`, and DFG aspartate `ASP232`. However, having only `1` polar contact warrants caution regarding true ATP-hinge hydrogen-bond engagement.
- **PubMed / Literature Novelty:** **High novelty for ROCK2** — `0` publications in PubMed/EuropePMC or ChEMBL link pruvanserin (`EMD 281014` / `LY2422347`) to `ROCK2` (`CHEMBL2973`), `ROCK1`, or Rho-kinase signaling. In aging-related literature, pruvanserin has only been studied as a 5-HT2A antagonist: improving delayed matching-to-sample working memory in young and aged rhesus monkeys (`0.1–10 mg/kg p.o.`, `PMID:15619109`), blocking DOI-induced head-twitch response during aging in mice (`PMID:36631757`), and reducing L-DOPA-induced dyskinesia and psychosis-like behavior in MPTP marmosets (`0.03–0.1 mg/kg`, `PMID:29969592`). No lifespan, senolytic, or ROCK2-mediated anti-fibrotic studies exist.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Validated Primary Target (`CHEMBL224`, 5-HT2A Receptor):** Pruvanserin is an ultra-potent, highly selective 5-HT2A antagonist/inverse agonist (`Ki = 0.48 nM`, `pChEMBL = 9.32`; `IC50 = 0.35 nM` human 5-HT2A; `IC50 = 1 nM` rat 5-HT2A; `[35S]GTPgammaS` functional `IC50 = 9.3 nM`; `PMID:12892843`).
- **Selectivity Profile:** Weak affinity at 5-HT2C (`CHEMBL225`, `Ki = 645.0 nM`, `pChEMBL = 6.19`; `IC50 = 1334 nM`; `PMID:12892843`). No kinome-wide screening, ROCK2 IC50/Ki, or hERG assay data exist in ChEMBL (`CHEMBL1215661`).
- **Selectivity Mismatch Risk:** Any systemic exposure high enough to engage a hypothetical micromolar or even mid-nanomolar off-target kinase pocket on ROCK2 would **fully saturate central and peripheral 5-HT2A receptors (`Ki = 0.48 nM`)**, causing potent serotonergic blockade (altered slow-wave sleep architecture, CNS sedation/somnolence).

---

## 4. Human PK, Bioavailability & Unbound Cmax vs. Affinity
- **Oral Exposure & CNS Penetration:** Preclinical oral activity is robust (`ID50 = 0.4 mg/kg p.o.` for rat frontal cortex EEDQ displacement and `0.06 mg/kg p.o.` for mouse DOI head-twitch inhibition; `PMID:12892843`). In humans, pruvanserin was dosed orally in an 8-week Phase 2 primary insomnia trial (`NCT00259311`, `LY2422347`, evaluating WASO and PSG slow-wave sleep; `HAS_RESULTS: False`). Secondary summaries indicate low-mg oral dosing with rapid absorption (`Tmax ~2–3 h`) and moderate elimination (`t1/2 ~8.6–9.5 h`).
- **Critical PK Data Gap:** **Peer-reviewed human absolute oral bioavailability (`%F`), plasma protein binding (`fu`), and quantitative human total/unbound `Cmax` (`nM`) are unpublished** in PubMed, ChEMBL, and ClinicalTrials.gov (`NCT00259311` has no posted results). Because marmoset studies (`PMID:29969592`) matched "clinically-relevant plasma levels" at just `0.03–0.1 mg/kg`, human unbound `Cmax` at clinical doses is likely in the **low-nanomolar range**—sufficient for sub-nanomolar 5-HT2A occupancy (`Ki = 0.48 nM`), but unverified against hypothetical ROCK2 affinity.

---

## 5. Clinical Safety & Next-Step Requirements
- **Safety Signals:** No black-box warnings, DILI, carcinogenicity, or industrial-chemical flags were identified; it is a clinical-stage drug well tolerated across 8-week Phase 2 dosing (`NCT00259311`) and up to `10 mg/kg p.o.` in aged rhesus monkeys (`PMID:15619109`). However, clinical development of 5-HT2A antagonists for insomnia stalled due to an insufficient benefit-to-risk ratio (`PMID:23616706`), and detailed human hERG/QTc, hepatotoxicity, and AE tables from `NCT00259311` remain unpublished.
- **Required Gating Experiments:** (1) Biochemical `ROCK2` (`CHEMBL2973`) and `ROCK1` `IC50`/`Ki` assay + kinome selectivity panel; (2) hERG (`IC50`) and HepG2 cytotoxicity check; (3) verification of unbound human `Cmax` relative to measured ROCK2 `IC50` vs. 5-HT2A (`0.48 nM`) CNS saturation.