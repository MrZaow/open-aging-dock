<!-- task_key=red_team_audit:nlrp3_BROAD_00407 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Aprepitant (`BROAD_00407` / `nlrp3_BROAD_00407`)

**Verdict:** `NEEDS_COUNTER_SCREEN` (Hold additional GPU MD compute pending direct biochemical & NK1R-independent counter-screens)

### 1. Challenge to Prior Verdict (`PROMISING_NOVEL`) & Literature Mechanistic Gap
The prior audit cites scaffold novelty (Tanimoto 0.2039), docking/MD stability (`-9.726 kcal/mol`, `RMSD 1.675 Å`), and 2025 *in vivo* NLRP3 reduction (`PMID:41254086`) as convergent evidence. However, direct PubMed verification reveals a critical mechanistic confound:
- **`PMID:41254086`** (*Sci Rep*, 2025 Nov 18) showed aprepitant reduced lung MDA, TNF-α, caspase-3, NLRP3, and IL-1β expression in a rat hepatic ischemia-reperfusion model, but measured bulk tissue markers without any biochemical assay proving direct NLRP3 NACHT binding.
- **`PMID:35922848`** (*J Neuroinflammation*, 2022 Aug 3) demonstrated in a mouse intracerebral hemorrhage model that aprepitant attenuated **NLRC4**-dependent neuronal pyroptosis (IL-1β, IL-18, cleaved caspase-1, GSDMD) via the **NK1R/PKCδ** pathway—and this neuroprotective/anti-pyroptotic effect was **abolished by the NK1R agonist GR73632 or PKCδ agonist PMA**.
- **Implication:** *In vivo* inflammasome suppression by aprepitant is plausibly an **indirect downstream consequence of primary NK1R antagonism** (attenuating Substance P / PKCδ / NF-κB / oxidative stress priming) rather than direct NLRP3 NACHT pocket inhibition. Without direct target-engagement data, the `-9.726 kcal/mol` docking pose remains unvalidated computationally.

### 2. Human PK, Unbound Exposure ($C_{\max,u}$), and Potency Realism
Per FDA EMEND prescribing information (PubChem CID `135413536`, MW `534.4`, XLogP `4.2`, `CHEMBL1471` per prior record):
- **Oral Bioavailability & Exposure:** `%F` is `60–65%` (80–125 mg), reaching total plasma $C_{\max}$ of `~1.6 µg/mL` (`~3.0 µM`) on Day 1 (125 mg) and `~1.4 µg/mL` (`~2.6 µM`) on Day 3 (80 mg), with $T_{\max} \approx 4\text{ h}$, $V_{dss} \approx 70\text{ L}$, and non-linear PK.
- **Unbound Plasma Constraint:** Plasma protein binding is **`>95%`** ($f_u < 0.05$). This caps **unbound plasma $C_{\max,u}$ at `≤130–150 nM`** under standard clinical dosing.
- **PK/PD Gap:** No biochemical or cellular human NLRP3 $\text{IC}_{50}$/$K_d$ exists for aprepitant. Unless direct NLRP3 potency is sub-150 nM (comparable to its nanomolar NK1R affinity), standard human dosing cannot achieve meaningful direct unbound NLRP3 occupancy.

### 3. Chronic vs. Intermittent Pulse Safety & DDI Liabilities
- **Organ & Cardiac Safety (Favorable):** LiverTox assigns aprepitant Likelihood Score **E** (very low DILI risk; transient ALT/AST elevations ~6% vs 4.3% control). Thorough QT studies (up to 200–400 mg) show **no clinically meaningful hERG/QTc prolongation**. CNS penetration is established (including `NCT03683225` in Parkinsonian disorders).
- **Primary Repurposing Liability (CYP3A4 DDI & Primary Pharmacology):** Aprepitant is a CYP3A4 substrate and a **dose-dependent moderate CYP3A4 inhibitor** whose inhibitory effects persist up to 2 weeks after a 3-day regimen, compounded by non-linear PK. In older/multimorbid populations, chronic daily dosing poses high DDI risk (justifying why `prior_reason` flagged `INTERMITTENT_PULSE_`). Chronic full NK1R blockade also alters Substance P signaling (fatigue, dizziness, and ongoing evaluation of aldosterone effects in `NCT06462287`).

### 4. Chemical Availability & Required Gatekeeping Counter-Screens
- **Availability:** FDA-approved oral drug, CAS `170729-80-3` / `321125-94-4`, PubChem CID `135413536`, widely available commercially.
- **Required Experiments Before More MD Compute:**
  1. **Cell-free NLRP3 NACHT binding/ATPase assay** (e.g., purified NLRP3 ATPase inhibition, SPR, or CETSA) to verify direct binding vs. computational false positive.
  2. **Cellular NLRP3 vs. NLRC4 selectivity & NK1R-independence counter-screen** (e.g., LPS/nigericin ASC speck / IL-1β assay in NK1R-KO or NK1R-agonist rescue conditions, plus flagellin/NLRC4 control per `PMID:35922848`).
  3. **Potency threshold:** Require cellular/biochemical NLRP3 $\text{IC}_{50} \lesssim 150\text{ nM}$ to match human unbound $C_{\max,u}$ (`≤130–150 nM`).