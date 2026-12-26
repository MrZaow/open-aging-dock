# Tier 1 Primary Audit: Apalutamide (`BROAD_00389` / `CHEMBL3183409`) → NLRP3 (`CHEMBL1741208`)

**Regimen Classification:** `REJECTED_CLINICAL_SAFETY`

## 1. Target & Docking Summary
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3; `CHEMBL1741208`, UniProt `Q96P20`).
- **Ligand:** Apalutamide (ARN-509; `CHEMBL3183409`, CAS `956104-40-8`, MW `477.44 g/mol`, cLogP `3.53`, TPSA `89.33 Å²`, QED `0.5376`).
- **Docking & Structural Novelty:** Consensus binding score `-9.362 kcal/mol` (conformers `-9.781` and `-8.943 kcal/mol`; predicted $K_d \approx 137\text{–}253\text{ nM}$ at 298–310 K), forming `13` contacts (`3` polar) with `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, LEU628_A, MET408_A, PHE575_A, PRO352_A, THR439_A` (NACHT/Walker A region). `max_tanimoto = 0.1792` indicates high scaffold novelty relative to known NLRP3 ligands.

## 2. PubMed Novelty & Pharmacology
- **PubMed Novelty:** `0` pre-fetched hits (`pubmed_novelty: []`) and targeted PubMed queries confirm **no published evidence** of apalutamide directly inhibiting or binding NLRP3 (`Q96P20`). Published antiandrogen–inflammasome papers examine DILI-associated DAMP release with older NSAAs (flutamide/bicalutamide) or cardiovascular inflammatory sequelae of AR pathway inhibition (`PMID:43157026`).
- **Primary & Off-Target ChEMBL Pharmacology (`CHEMBL3183409`):**
  - **Androgen Receptor (`CHEMBL1871`):** Potent competitive antagonist (`IC50 = 16.0 nM`, `Ki = 34.7 nM`; `PMID:22266222`), driving profound systemic androgen deprivation.
  - **GABA-A Receptor (`CHEMBL2093872`):** Direct channel antagonism (`IC50 = 3000.0 nM` / `3.0 uM`), providing the mechanistic basis for CNS seizure toxicity.

## 3. Oral Bioavailability & Clinical PK Realism
- **Absorption & Metabolism (FDA Erleada Label):** Near-complete oral bioavailability (`%F ≈ 100%`), median $T_{\max} = 2\text{ h}$ (no clinically meaningful food effect), $V_d \approx 276\text{ L}$, and steady-state $t_{1/2} \approx 3\text{ days}$. Metabolized hepatically via **CYP2C8** and **CYP3A4** (`CHEMBL340`) to active *N*-desmethyl apalutamide, with clearance auto-induction (`1.3 L/h` single-dose → `2.0 L/h` steady-state) and strong CYP3A4/CYP2C19/UGT induction causing major drug–drug interactions (e.g., with DOACs; `PMID:43196142`).
- **Exposure vs. Affinity:** At the approved oncology dose (`240 mg` PO QD; `NCT01946204`, `PMID:29420164`, `PMID:43147454`), mean steady-state total $C_{\max} \approx 6.0\ \mu\text{g/mL}$ (`12.57 uM`). With `96%` plasma protein binding ($f_u = 0.04$), **unbound steady-state $C_{\max,u} \approx 503\text{ nM}$** (`0.50 uM`, plus active *N*-desmethyl metabolite at $C_{\max} \approx 5.9\ \mu\text{g/mL}$, 95% bound). While unbound plasma exposure (`~503 nM`) exceeds predicted NLRP3 affinity (`~137–253 nM`), it is **~31-fold above the AR `IC50 = 16 nM`**, making selective NLRP3 engagement clinically impossible without full systemic AR blockade.

## 4. Clinical Safety & Regimen Assessment (`REJECTED_CLINICAL_SAFETY`)
Apalutamide is **unsuitable for either chronic daily or intermittent pulse anti-aging repurposing** due to severe, FDA-labeled toxicities incompatible with non-oncology longevity use:
1. **Endocrine & Reproductive Toxicity:** Potent systemic AR antagonism (`IC50 = 16 nM`) causes hypogonadal syndrome, sarcopenia/fatigue, hot flashes, gynecomastia, loss of bone mineral density, and embryo-fetal lethality.
2. **Cardiovascular & Cerebrovascular Toxicity:** FDA Warning & Precaution for **ischemic heart disease** and **cerebrovascular events** (including fatal MI and stroke; monitored in `NCT06902441`), directly opposing cardioprotective NLRP3 inhibition goals.
3. **CNS Seizures & Falls/Fractures:** FDA Warning & Precaution for **seizures** (driven by GABA-A `IC50 = 3000 nM` off-target blockade; requires permanent discontinuation) and elevated **falls/fractures** in older adults (`PMID:43121340`).
4. **Severe Cutaneous & Thyroid Toxicities:** FDA Warnings for **SCARs (SJS/TEN, DRESS)**, frequent rash, and **hypothyroidism** (~8% vs. 2% placebo).

## 5. Lab & OTC Access
- **CAS:** `956104-40-8` (`CHEMBL3183409`).
- **Clinical Access:** Prescription-only branded oncology therapy (**Erleada**, Janssen); **not OTC** and **no cheap generic** available due to active patent exclusivity into the 2030s.
- **Research Access:** Available as research-grade powder (non-human use) from BroadPharm, Sigma-Aldrich, and Toronto Research Chemicals (~$120/500 mg) strictly for *in vitro* mechanistic follow-up or scaffold hopping to eliminate AR/GABA-A liabilities.