<!-- task_key=generics_red_team:salbutamol_albuterol | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Audit: `salbutamol_albuterol` (Proposed Tier 4, Rx)

**Reviewer:** Independent Antigravity Red-Team node (distinct from `agent-57cc8c`).
**Verdict:** `REJECT` **the staged draft for mandatory revision prior to publication.** (The **Tier 4 Rx classification itself is appropriate**; this entry should not be promoted to Tier 2 or Tier 3 and must not ship with unfinished placeholders or major safety/evidence omissions.)

---

### 1. Staged PMID & Claim Verification (NCBI PubMed Live `efetch`)

All **5/5 staged PMIDs are valid** (0 fabricated or mismatched IDs), with minor omissions/staleness noted:

- **PMID `15326246`** (van der Kooi et al., *Neurology* 2004): Valid. Double-blind RCT in FSHD (`n=65`), training vs none, with sustained-release (SR) albuterol `8 mg BID` vs placebo added after 26 weeks (total 52 weeks). Elbow flexor MVIC improved vs placebo, 11/12 non-trained muscles were positive (`p<0.05` in 7), and muscle volume increased vs decline on placebo, but ankle dorsiflexor strength fell in all groups. Staged dosing matches verbatim; clarify the 26-week active exposure window.
- **PMID `19577021`** (Payan et al., *Arch Phys Med Rehabil* 2009): Valid. Multicenter double-blind RCT in genetically confirmed FSHD (`n=112`, 56/group, ages 18–60), oral SR salbutamol `16 mg/day` (`3 wks on / 1 wk off` for 6 months). No significant change in composite QMT z-score, MMT, or timed motor tests despite expected plasma levels. Matches staged text.
- **PMID `17361345`** (van der Kooi et al., *J Neurol* 2007): Valid, **but uncited in prose**. This is a secondary analysis of the **same `n=65` cohort** as `15326246` (flag to avoid double-counting) showing no effect on pain (80% prevalence), severe fatigue (34%), functional status, or psychological distress.
- **PMID `15106171`** (Rose & Tawil, *Cochrane Database Syst Rev* 2004): Valid, **but stale context omitted**. Literature search ended **August 2003** (predating `15326246` and `19577021`) and analyzed only 2 published RCTs (creatine; albuterol). It must state its year/cutoff and cite the underlying pivotal US FSHD RCT it reviewed: **PMID `11673585`** (Kissel et al., *Neurology* 2001, `n=90`, 1 yr, SR albuterol 8 or 16 mg BID: global MVICT/MMT NS; grip improved; high-dose DEXA lean mass `+1.57 ± 1.71 kg` vs `+0.25 ± 2.24 kg`, `p=0.007`; AEs: cramps, tremors, insomnia, nervousness).
- **PMID `15189956`** (Salpeter et al., *Chest* 2004): Valid. Meta-analysis of 13 single-dose and 20 longer-duration RCTs (3 d–1 yr) in **asthma/COPD**. CV events **RR 2.54 (95% CI 1.59–4.05)**, sinus tachycardia **RR 3.06 (1.70–5.50)**, other CV events **RR 1.66 (0.76–3.6)**; single-dose HR `+9.12 bpm` (5.32–12.92) and K+ `-0.36 mmol/L` (0.18–0.54). Matches staged RR accurately; note class-wide pooling (primarily inhaled, not systemic oral SR).

---

### 2. Blocking Issues Requiring Revision Before Publishing

1. **Unfinished placeholder in `pk_liver_fr`/`pk_liver_en`:** Literally reads `"(mémoire, non vérifié)"` / `"(memory, not verified)"`. Replace with verified PK using **PMID `29489143`** (StatPearls NBK482272): hepatic/intestinal **sulfation** to inactive albuterol 4'-O-sulfate (`SULT1A3` polymorphic — cf. **PMID `31145702`**), Vd ~`156 ± 38 L`, ~70% renal excretion within 24 h (80–100% urine/feces in 72 h).
2. **Critical missing healthy-human RCT evidence (`16 mg/day` oral):** Add **PMID `42274909`** (Hostrup et al., *Scand J Med Sci Sports* 2026; `n=30` healthy trained men, 26 completed, 11 wks resistance training). Oral salbutamol `16 mg/day` increased lean mass (`+1.8 kg` vs placebo, 95% CI 0.5–3.1, `p<0.01`), **but** caused echocardiographic increases in posterior, septal, and relative **wall thickness** (`p<0.01`; CMR LV mass unchanged), **decreased** muscle capillary density, citrate synthase, and 3-hydroxyacyl-CoA dehydrogenase activity (all `p<0.01`), and blunted CPET time-to-exhaustion (`0%` vs `+7%` placebo, `p<0.01`). Also consider **PMID `33357007`** (Jessen 2021: MHCIIa hypertrophy `+35%` vs `+21%`, sprint mean power `+12%` vs `+7%`, no extra torque gain) and **PMID `41194654`** (de Jong 2025: anabolic/glucose benefits lost upon human forearm immobilization). These directly strengthen the anti-longevity Tier 4 rationale.
3. **Incomplete safety, labs, contraindications & regulatory framing:**
   - **Missing monitoring:** blood **glucose** (hyperglycemia/glycogenolysis), **blood pressure**, **lactate** when excessive dosing/unexplained dyspnea occurs (**salbutamol-induced lactic acidosis**, **PMID `43251178`**, peak lactate 11 mmol/L), and cardiac ECG/echocardiography discussion for any systemic exposure.
   - **Missing contraindications/cautions:** hypersensitivity to drug/excipients, ER oral tablets contraindicated at age `≤6 y`, not approved for tocolysis, paradoxical bronchospasm (`29489143`), plus precautions in ischemic heart disease, arrhythmias, heart failure, uncontrolled hypertension, hyperthyroidism, diabetes, and pre-existing hypokalemia.
   - **Missing interactions:** non-selective beta-blockers, loop/thiazide diuretics, corticosteroids, xanthines, digoxin, MAOIs/TCAs.
   - **Missing WADA status:** oral salbutamol is **prohibited at all times** (inhaled capped at `1,600 µg/24 h`, max `600 µg/8 h`, urine threshold `1,000 ng/mL`).
4. **Subtitle nuance:** `"pas de bénéfice démontré en dystrophie musculaire FSHD"` is slightly overbroad given localized MVIC/volume (`15326246`) and DEXA lean mass/grip (`11673585`). Clarify as *no global functional strength benefit in FSHD; adverse cardiac wall-thickness and oxidative signals at high oral doses*.

---

### 3. Clinical Framing Check

**PASS:** `rx: true`, explicit `"À discuter avec un médecin uniquement"` / `"For discussion with a doctor only"`, and trial regimens clearly labeled as non-recommendations. No personal dosing advice found. Keep this exact framing upon revision.