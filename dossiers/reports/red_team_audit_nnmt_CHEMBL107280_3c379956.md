<!-- task_key=red_team_audit:nnmt_CHEMBL107280 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: `CHEMBL107280` (`nnmt_CHEMBL107280`)

## Executive Decision: `DOWNGRADE_RISK`
The prior `PROMISING_NOVEL` call relied on a unit-filtered ChEMBL query (`chembl_total_nM_records: 0`) that missed **4 in vivo ChEMBL bioactivity records** demonstrating that `CHEMBL107280` (`N-ethyl-3-[3-(trifluoromethyl)phenyl]prop-2-enamide`, `CAS 93040-60-9`, `CID 6435514`) is a **legacy CNS depressant / sleep-inducing cinnamamide** with acute rodent neurotoxicity and lethality. Spending GPU MD compute on this scaffold prior to de-risking its CNS pharmacology, electrophilicity, and commercial sourcing is not justified.

---

## 1. Falsification of `"0 ChEMBL off-targets"` & Literature Novelty
- **ChEMBL Reality Check:** While `CHEMBL107280` has `0` `nM`-unit biochemical records, ChEMBL lists **4 `mg.kg-1` in vivo records** from `CHEMBL1123065` (Houlihan et al., *J. Med. Chem.* 1985, 28, 28; DOI `10.1021/jm00379a007`; **PMID 3965710**, *"Sleep-inducing N-alkyl-5-[m-(trifluoromethyl)phenyl]-5-hydroxy-2-pyrrolidinones and N-alkyl-3-(trifluoromethyl)cinnamamides"*):
  - **Mouse (`CHEMBL375`, IP):** Ataxia `ED50 = 90.0 mg/kg`
  - **Mouse (`CHEMBL375`, IP):** Loss of righting reflex `ND50 > 75.0 mg/kg`
  - **Mouse (`CHEMBL375`, IP):** Reinduction of hexobarbital anesthesia (`70 mg/kg IV`) `RD50 > 75.0 mg/kg`
  - **Rat (`CHEMBL376`, male Royal Hart Wistar, IP):** 2-hour acute lethality `LD50 = 333.3 mg/kg`
- **PubMed NNMT Novelty:** Confirmed **0 PubMed hits** for `(NNMT OR "nicotinamide N-methyltransferase") AND (cinnamamide OR "93040-60-9" OR CHEMBL107280)`. However, zero literature precedent also means **no experimental evidence that it inhibits NNMT**, whereas its CNS sedative-hypnotic activity is experimentally established.

---

## 2. Physicochemical, BBB, & PK / `Cmax,u` vs `IC50` Realism
- **Verified ChEMBL Properties (`CHEMBL107280`):** Formula `C12H12F3NO`, `MW = 243.23`, `aLogP = 2.85`, `TPSA = 29.10 Å²`, `HBD = 1`, `HBA = 1`, `RTB = 3`, `Heavy Atoms = 17`, `QED = 0.81`, `Ro3 = Y`, `InChIKey = FCIHMGBPVMONLW-VOTSOKGWSA-N`.
- **High Passive BBB Penetration:** `MW < 250` combined with `TPSA = 29.10 Å²` and `aLogP = 2.85` predicts unrestricted CNS exposure, functionally confirmed by in vivo mouse ataxia (`90 mg/kg`) and barbiturate potentiation (`>75 mg/kg`). For a peripheral metabolic/aging NNMT target, BBB penetration is an off-target liability.
- **Unbound Plasma `Cmax` vs Potency Realism:** With `consensus_kcal = -8.641 kcal/mol`, `md_verdict = null`, and fragment-like size (`17` heavy atoms), an unoptimized screening hit typically exhibits micromolar `IC50` (`1–50 µM`) if active at all. Given its narrow in vivo margin (`rat LD50 = 333.3 mg/kg` vs `mouse ataxia ED50 = 90.0 mg/kg`, ~3.7× ratio) and metabolic vulnerability (cinnamamide Michael addition + secondary ethylamide metabolism), achieving sufficient unbound systemic `Cmax` to sustain NNMT inhibition without CNS sedation/ataxia is unrealistic.

---

## 3. Chemical Reactivity, Safety, & Regimen Risks (Chronic vs Pulse)
- **Michael Acceptor / GSH & DILI Risk:** The α,β-unsaturated cinnamamide (`CCNC(=O)/C=C/c1cccc(C(F)(F)F)c1`), electronically activated by the *meta*-`CF3` group, is an electrophilic Michael acceptor prone to thiol conjugation (GSH depletion, covalent off-target protein adduction, idiosyncratic DILI).
- **NNMT Cysteine Context (`UniProt P40261`):** Human NNMT (264 aa) contains 8 cysteines (`C50, C75, C115, C141, C159, C165, C170, C177`), with `C159`/`C165` flanking binding-site residue `163`. Even if biochemical activity were observed, covalent thiol reactivity could confound non-covalent docking hypotheses.
- **Chronic vs Pulse & On-Target Liabilities:**
  - *Chronic dosing:* Unacceptable cumulative risk of CNS sedation, hepatotoxic thiol depletion (GSH conjugation), and potential on-target methyl-donor perturbations (e.g., **PMID 42553046**, reporting that NNMT loss can enhance SAM availability for mTORC1 signaling and chromatin methylation in cancer contexts).
  - *Pulse dosing:* Acute CNS ataxia (`90 mg/kg` IP) and anesthetic potentiation (`>75 mg/kg` IP) compromise even intermittent exposure margins.
  - *hERG:* No experimental hERG IC50 is reported in ChEMBL; lipophilic low-TPSA (`29.1 Å²`) trifluoromethyl aromatic amides require experimental hERG screening if analogs are ever pursued.

---

## 4. Sourcing & Next-Step Recommendation
- **Catalog / CAS Access:** Although tagged `phase: "Catalog"`, web searches across major supplier catalogs (Sigma-Aldrich, Enamine, BLDpharm, MolPort) found **no listed commercial vendor stock** for `CAS 93040-60-9` (PubChem `Chemical Vendors` API returned HTTP 429 during audit). Custom synthesis or verification of vendor stock would be required.
- **Action:** **Do not allocate GPU MD compute** to `CHEMBL107280`. Deprioritize this cinnamamide; if the aryl-amide chemotype is retained, replace the α,β-unsaturated Michael acceptor (e.g., saturated/cyclopropyl bioisostere) and increase `TPSA` (`>60–75 Å²`) to exclude CNS penetration before any further modeling.