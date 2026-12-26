<!-- task_key=red_team_audit:nlrp3_NLRP3_W3_12 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit Summary: `NLRP3_W3_12` (`nlrp3_NLRP3_W3_12`)

**Verdict: `DOWNGRADE_RISK`** — Do **not** allocate additional GPU MD compute to this exact structure before medicinal-chemistry scaffold hopping. While `NLRP3_W3_12` (`Cc1oc(-c2nn[nH]n2)cc1C(=O)Nc1ccc2c(c1)CCC(C)(C)O2`; InChIKey `XJRISCARSSLKKB-UHFFFAOYSA-N`; `C18H19N5O3`, MW `353.38`) removes the sulfonylurea and hexahydro-*s*-indacene motifs of MCC950, it **retains MCC950's primary hepatotoxicity structural alert (a 2,5-disubstituted furan)** alongside a masked electron-rich aniline, shows only borderline in-silico potency confidence (`53.7%` Boltz-2 probability, ~334 nM), and faces severe unbound-exposure and CNS-penetration hurdles.

---

### 1. Challenge to `prior_verdict` (`PROMISING_NOVEL`) & `prior_reason`
* **The "sans soufre / *s*-indacène" framing misses the furan DILI alert:** Replacing the sulfonylurea with a 5-substituted *1H*-tetrazole does not rescue the core metabolic liability of MCC950 (`PMID: 31036962`). `NLRP3_W3_12` embeds a **2-methyl-5-(tetrazolyl)furan-3-carboxamide** ring with an unsubstituted C4 position and a 2-methyl substituent—classic structural alerts for CYP-mediated epoxidation/ring-opening to reactive *cis*-enedial electrophiles (`PMID: 42159738`, `PMID: 37794747`).
* **Boltz-2 (`53.7%`, ~334 nM, ipTM `0.927`) is weak potency evidence:** A `53.7%` binary binder probability is barely above chance (50%). High `ipTM` (`0.927`) reflects global fold/interface confidence of the protein-ADP-ligand complex rather than reliable ΔG ranking, and `consensus_kcal = -9.16 kcal/mol` (~190 nM theoretical) ignores the large desolvation penalty (~10–15 kcal/mol) of burying an anionic tetrazolate inside the NLRP3 NACHT pocket (`PMID: 43111954`).
* **5 ns explicit-water MD (`1.48 Å` vs MCC950 `2.44 Å`) is non-discriminative:** Five nanoseconds is 1–2 orders of magnitude too short to sample NACHT subdomain breathing, water-network rearrangement, or unbinding kinetics, and lacks protonation-state sensitivity checks (neutral *1H*-tetrazole vs physiological tetrazolate mono-anion) and RBFE/FEP ΔΔG validation.

---

### 2. Novelty, Literature & Vendor / CAS Access
* **Novelty verified across public databases:**
  * Pre-fetched PubMed novelty (`0`), PubMed PK/safety (`0`), and candidate ClinicalTrials (`0`) returned empty.
  * Independent **UniChem** lookup for `XJRISCARSSLKKB-UHFFFAOYSA-N`: **not found** across indexed public/patent chemistry sources.
  * Independent **ChEMBL** 2D similarity search (`>= 70%` Tanimoto): **0 hits**.
  * **NCI Cactus** IUPAC lookup returned `404 Not Found` (unregistered in Cactus name tables).
  * *Caveat:* Both pre-fetch and live **PubChem** API lookups returned `HTTP 429 Too Many Requests`, and CAS SciFinder was not queried directly; therefore, PubChem `CID 0` and absence of a CAS Registry Number are strongly consistent with UniChem/ChEMBL emptiness but remain formally unverified by PubChem/CAS directly.
* **Vendor access:** No catalog/make-on-demand record was identified in UniChem/ChEMBL; procurement requires custom synthesis (amide coupling of 2-methyl-5-(*1H*-tetrazol-5-yl)furan-3-carboxylic acid with 2,2-dimethylchroman-6-amine).

---

### 3. Oral %F, Unbound Plasma Cmax vs ~334 nM IC50, and BBB Realism
* **Physicochemical & ionization profile:** `C18H19N5O3`, MW `353.38`, HBD `2` (tetrazole NH + amide NH), heavy-atom N+O `8`, rotatable bonds `3`, calculated **TPSA `~105.9 Å²`** (furan O `13.1`, tetrazole `54.5`, amide `29.1`, chroman O `9.2`). Because 5-substituted *1H*-tetrazoles have pKa ~4.5–5.0, the molecule is **>99% mono-anionic at pH 7.4**.
* **Oral %F & unbound Cmax vs ~334 nM potency:**
  * Mono-anionic tetrazole-amides (`TPSA ~106 Å²`) commonly experience limited passive permeability, active efflux (P-gp/BCRP), and Phase II UGT *N*-glucuronidation. Simultaneously, the lipophilic 2,2-dimethylchroman core provides multiple CYP3A4 oxidation soft spots (aliphatic C3/C4 CH2 and gem-dimethyl groups).
  * Anionic acids typically exhibit high plasma protein binding (`fu,p` ~0.01–0.05). Even at an optimistic human total plasma Cmax of `1–3 µM`, **unbound `Cmax,u` would be only ~10–150 nM**, failing to reach even the predicted `~334 nM` IC50 (and far below `IC90` ~3 µM unbound). Achieving whole-blood target coverage would force high daily doses (similar to GDC-2394's 150–1800 mg Phase I dosing, `PMID: 37350225`), compounding metabolic and DDI liabilities (`PMID: 38811156`).
* **BBB penetration:** Formal `-1` charge at pH 7.4 and `TPSA ~106 Å²` strongly disfavor passive BBB transit (`Kp,uu << 0.1`). Unlike CNS-penetrant ester prodrugs such as `NT-0796` (`PMID: 41586719`, `PMID: 40792655`), `NLRP3_W3_12` would be peripherally restricted and ill-suited for CNS/neuroinflammatory aging indications.

---

### 4. Chronic vs Pulse Regimen Safety (DILI, hERG, On-Target Pharmacology)
* **DILI (High Risk — Red Flag for Chronic Dosing):**
  1. **2,5-disubstituted furan bioactivation:** CYP-mediated oxidation of alkyl/substituted furans yields reactive epoxides and *cis*-enedials (`PMID: 42159738`, `PMID: 37794747`), the same mechanism underlying MCC950's Phase II transaminase/DILI failure.
  2. **Masked electron-rich aniline:** Amide hydrolysis (or CYP ring oxidation) can liberate `2,2-dimethylchroman-6-amine`, an electron-rich *para*-alkoxy-aniline susceptible to reactive quinoneimine/nitroso formation.
* **hERG:** Acidic tetrazolates generally show attenuated hERG blockade relative to basic amines, though the lipophilic chroman-amide still requires patch-clamp verification.
* **On-target primary pharmacology:** Chronic systemic NLRP3/IL-1β suppression carries infection risk (highlighted by fatal infection elevations with canakinumab IL-1β blockade, `PMID: 43107063`, and NLRP3 roles in fungal host defense such as *Aspergillus* and *Candida*, `PMID: 31722890`, `PMID: 34964702`). Selective NLRP3 small-molecule inhibition (`NCT05186051` ZYIL1, `NCT04731324`) preserves NLRC4/AIM2, making **intermittent/pulse dosing** safer than continuous chronic administration if DILI alerts are engineered out.

---

### 5. Recommended Next Steps (Before Further GPU Compute)
1. **Halt further MD on `NLRP3_W3_12` and scaffold-hop the furan** to non-bioactivatable heterocycles (e.g., pyrazole, oxazole, thiazole, pyridine, or pyridazino-indole bioisosteres as in `PMID: 43042108`) and consider a capped/ester prodrug or non-anionic polar warhead if CNS exposure is desired.
2. **If synthesized as a tool probe, gate progression on:** (a) human hepatocyte GSH/KCN reactive-metabolite trapping (to test furan *cis*-enedial & chroman-amine alerts), (b) human whole-blood LPS/nigericin IL-1β IC50 + PPB (`fu,p`), and (c) Caco-2 efflux + hERG counter-screen.