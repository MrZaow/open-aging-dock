<!-- task_key=red_team_audit:rock2_BROAD_00695 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: Bictegravir (`BROAD_00695`) for ROCK2 Inhibition

**Candidate ID:** `rock2_BROAD_00695` | **PubChem CID:** `90311989` | **CAS:** `1611493-60-7`  
**Prior Verdict:** `UNCERTAIN_NEEDS_DATA` | **Audited Verdict:** **`NEEDS_COUNTER_SCREEN`**

---

## 1. Critique of `prior_reason` & PubMed Novelty
- **PubMed Novelty (Verified Clear):** `pubmed_novelty` returned 0 hits, and literature search confirms **no published evidence** linking bictegravir (`GS-9883`) to **ROCK2** or serine/threonine kinase modulation. Its established mechanism is strictly HIV-1 integrase strand transfer inhibition (INSTI; integrase $\text{IC}_{50} \approx 7.5\text{ nM}$, PBMC $\text{EC}_{50} = 0.04\text{--}1.7\text{ nM}$).
- **Challenge to `prior_reason`:**
  1. **`hERG` counter-screen is not the bottleneck:** Clinical thorough QT / concentration-QTc evaluations show bictegravir has minimal-to-no clinically relevant effect on cardiac conduction or QTc prolongation at therapeutic and supratherapeutic exposures. Prioritizing a hERG screen before target validation wastes effort.
  2. **`bbw=0` caveat (Formulation vs. Active Moiety):** While bictegravir itself lacks a standalone black-box warning, it is clinically marketed **only** as a fixed-dose combination (**Biktarvy**: bictegravir 50 mg / emtricitabine 200 mg / tenofovir alafenamide 25 mg), which carries an FDA **Boxed Warning** for post-treatment acute exacerbation of hepatitis B (driven by the FTC/TAF NRTIs). Real-world tablet repurposing would co-administer nucleoside/nucleotide analogues unnecessarily.
  3. **Scaffold Risk:** Bictegravir's carbamoyl pyridone core is a $\text{Mg}^{2+}$-chelating INSTI pharmacophore, not a canonical ATP-hinge kinase motif; the `-10.332 kcal/mol` docking score requires experimental verification before committing GPU MD resources.

---

## 2. Oral Bioavailability & Clinical PK/Dose Realism
- **Absorption & Metabolism:** Bictegravir (MW `449.4` g/mol, XLogP `2.7`, 3 rotatable bonds) has high estimated human oral bioavailability (**$\%F \approx 64\%$**, generally >61%), $T_{\max} \approx 2.0\text{--}4.0\text{ h}$, and no clinically meaningful food effect. Hepatic clearance occurs via **CYP3A** (major) and **UGT1A1** (minor); strong inducers (e.g., rifampin, St. John's wort) sharply reduce exposure. No phytosome/liposomal delivery is needed.
- **Unbound Plasma $C_{\max}$ vs. Potency Gate:**
  - At the standard 50 mg once-daily adult dose (Biktarvy FDA/EMA label): total steady-state $C_{\max} = 6{,}150\text{ ng/mL}$ (CV 22.9%; $\approx 13.7\ \mu\text{M}$), $C_{\text{trough}} = 2{,}610\text{ ng/mL}$ ($\approx 5.81\ \mu\text{M}$), $\text{AUC}_\tau = 102\ \mu\text{g}\cdot\text{h/mL}$.
  - **High Plasma Protein Binding (>99%):** Unbound plasma fraction is **$f_u \approx 0.25\%$** (`0.0025`).
  - **Derived Unbound Exposure:** $C_{\max,u} \approx 13.7\ \mu\text{M} \times 0.0025 \approx \mathbf{34.2\text{ nM}}$ ($C_{\text{trough},u} \approx \mathbf{14.5\text{ nM}}$).
  - **PK Verdict:** Human unbound plasma exposure is tightly capped in the **~15–34 nM** window. Bictegravir is only pharmacologically viable against ROCK2 if its true biochemical ROCK2 $\text{IC}_{50}$ is **$\le 30\text{--}50\text{ nM}$**; micromolar off-target affinity will fail to achieve target engagement in vivo.

---

## 3. Regimen & Safety Fit
- **Regimen Classification:** **CHRONIC_DAILY_CANDIDATE (conditional on single-agent sourcing and counter-screen)** — Long-term clinical experience (e.g., `NCT03547908`, `NCT03110380`, `NCT04222283`, PMID `43210629`, PMID `43178762`) shows good chronic tolerability, low rates of mild-to-moderate transaminase elevations, rare clinically apparent DILI, and clean cardiac QT safety. Avoid in severe hepatic impairment (Child-Pugh C).
- **On-Target / Isoform Risk:** Non-selective ROCK1/ROCK2 inhibition causes dose-limiting systemic hypotension/vasodilation via ROCK1; isoform selectivity must be verified.

---

## 4. Lab & Commercial Access
- **Identifiers:** CAS `1611493-60-7` | PubChem CID `90311989`.
- **Availability:** **Not available OTC** and not sold clinically as a standalone generic tablet (only as Biktarvy FDC). However, pure bictegravir (and bictegravir sodium) API is widely stocked for bench validation by **Sigma-Aldrich / TRC**, **MedChemExpress**, **Cayman Chemical**, and **Selleckchem**.

---

## 5. Required Gate Before GPU MD Compute
1. **Biochemical ROCK2 vs. ROCK1 $\text{IC}_{50}$ assay** (e.g., TR-FRET / ADP-Glo): require **ROCK2 $\text{IC}_{50} \le 50\text{ nM}$** (compatible with $C_{\max,u} \approx 34\text{ nM}$) and $\ge 10\times$ selectivity over **ROCK1**.
2. **Primary HIV-1 integrase / antiviral exposure check** and **mini-kinome selectivity panel** to rule out non-specific $\text{Mg}^{2+}$ chelation artifacts. (Skip hERG as an initial gate given established clinical QT safety.)