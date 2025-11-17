# A/B Test Sample Size Planning - Master Workflow
## Date: November 14, 2025

---

## Test Queue Overview

| Site | Test | Test Area | KPI | Audience | Ticket | Status |
|------|------|-----------|-----|----------|--------|--------|
| **Betroad** | Email verification | Registration | NRC | New customers | NSD-872 | ✅ COMPLETE |
| **Rexbet** | Email verification | Registration | NRC | New customers | NSD-872 | ✅ COMPLETE |
| **Betelli** | Amount widget | Widget on site | My account clicks/SB bets | Logged in | NSD-895 | ⚠️ REVIEW NEEDED |
| **Discount Casino** | Amount widget | Widget on site | My account clicks/SB bets | Logged in | NSD-895 | ⚠️ REVIEW NEEDED |
| **Jetbahis** | Amount widget | Widget on site | My account clicks/SB bets | Logged in | NSD-895 | ⚠️ REVIEW NEEDED |
| **Hitpot** | Simplified registration | Registration/Deposit | Registration + FTD | New users/FTD | NSD-865 | 🔄 PENDING |

---

## Part 1: Email Verification Tests ✅

### Betroad (COMPLETE)
- **Baseline NRC:** 29.78%
- **Daily volume:** 465 users
- **Sample size needed:** 3,591 per group (conservative MDE: -10%)
- **Test duration:** ~16 days (2.3 weeks)
- **Recommendation:** ✅ Proceed with test

### Rexbet (COMPLETE)
- **Baseline NRC:** 22.17%
- **Daily volume:** 727 users
- **Sample size needed:** 5,309 per group (conservative MDE: -10%)
- **Test duration:** ~15 days (2.1 weeks)
- **Recommendation:** ✅ Proceed with test

### Key Methodological Points
1. **Hypothesis:** Two-tailed ("email verification affects registration rates")
2. **Not prophecy:** "Email verification reduces registration" = prediction, not hypothesis
3. **Sample size:** Powered to detect ±10% relative change
4. **Data quality note:** Registration events fire independently of funnel (not concerning)

---

## Part 2: Widget Tests (STRATEGIC REVIEW REQUIRED) ⚠️

### Executive Summary
**Three brands already tested identical feature with consistent results:**

| Brand | Sample Size | Primary Metric Result | Statistical Significance | Label Given |
|-------|-------------|----------------------|------------------------|-------------|
| Slotbon | 19,135 | **↑ +1.33pp** (↑2.9% relative) | p=0.033 ✓ | "NOT SUPPORTED" |
| Bluffbet | 17,608 | **↑ +4.50pp** (↑27.2% relative) | p<0.001 ✓✓✓ | "NOT SUPPORTED" |
| Jetbahis | 219,623 | **↑ +67.30pp** (↑227% relative) | p<0.001 ✓✓✓ | "NOT SUPPORTED" |

**Pattern:** All three brands showed auto-showing balance **INCREASES** My Account clicks (opposite of expectation).

### Core Methodological Issue

**From past test analysis:**
```python
# Stated hypothesis (prophecy)
"Auto-showing balance should REDUCE My Account clicks"

# Conclusion logic
if significant and difference < 0:
    return "SUPPORTED"
elif significant and difference > 0:
    return "NOT SUPPORTED"  # <-- This dismisses opposite findings!
else:
    return "INCONCLUSIVE"
```

**Problem:** Significant opposite effects were labeled "NOT SUPPORTED" rather than recognized as important findings.

### Three Queued Widget Tests

Sites requesting same test:
- **Betelli** (Amount widget)
- **Discount Casino** (Amount widget)
- **Jetbahis** (Amount widget - *already tested once!*)

### Recommendation: DO NOT RUN AS PLANNED

**Reasoning:**
1. Three brands tested identical feature → consistent opposite pattern
2. Significant effects found → not lack of data
3. Testing 3 more brands → ignores existing evidence
4. Same "prophecy hypothesis" → will dismiss findings again

### Alternative Approaches

**Option A: Meta-Analysis (RECOMMENDED)**
- Pool data from 3 completed tests
- Calculate combined effect size
- Make informed decision based on evidence
- No additional testing needed

**Option B: Investigation Test**
- Test *why* auto-showing increases engagement
- Test *variants* of widget design (not binary on/off)
- Focus on learning, not validation

**Option C: Segmentation Analysis**
- Analyze existing data by user segments
- Identify which users benefit from auto-show
- Targeted rollout strategy

---

## Part 3: Hitpot Simplified Registration 🔄

### Test Description
- **Feature:** Customer adds rest of info with FTD (simplified registration)
- **Metrics:** Dual-metric (Registration success + Deposit complete)
- **Audience:** New users/FTD

### Status: PENDING BASELINE DATA

**Different from other tests because:**
1. Two success metrics (registration AND deposit)
2. Sequential funnel (must register before depositing)
3. Separate evaluation needed

**Next steps:**
1. Query baseline registration rates
2. Query baseline FTD rates
3. Calculate correlation between metrics
4. Power analysis for dual outcomes

---

## Workflow for Today

### ✅ Phase 1: Email Verification (COMPLETE)
- [x] Betroad baseline data extracted
- [x] Rexbet baseline data extracted  
- [x] Power analysis calculations complete
- [x] Sample sizes determined
- [x] Test duration estimated

### 🔄 Phase 2: Widget Tests (IN PROGRESS)
- [x] Past test results reviewed
- [x] Methodological critique documented
- [ ] Baseline data extraction (if proceeding)
- [ ] Strategic recommendation finalized
- [ ] Alternative approaches specified

### ⏳ Phase 3: Hitpot Test (PENDING)
- [ ] Baseline registration data
- [ ] Baseline FTD data  
- [ ] Metric correlation analysis
- [ ] Power analysis
- [ ] Sample size calculation

### 📝 Phase 4: Final Report Assembly
- [ ] Compile all sample size calculations
- [ ] Add methodological guidance
- [ ] Include widget test critique
- [ ] Provide strategic recommendations
- [ ] Create executive summary

---

## Key Documents Generated

1. **`betroad_baseline.csv`** - 6 weeks baseline data ✅
2. **`rexbet_baseline.csv`** - 6 weeks baseline data ✅
3. **`betroad_sample_sizes.csv`** - Power analysis results ✅
4. **`rexbet_sample_sizes.csv`** - Power analysis results ✅
5. **`widget_tests_critique.md`** - Methodological analysis ✅
6. **Widget baseline CSVs** - If proceeding (TBD)
7. **`hitpot_baseline.csv`** - Pending
8. **Final comprehensive report** - To be assembled

---

## Critical Reminders for Final Report

### Research Question vs. Hypothesis
When documents say "hypothesis," they may actually mean:
1. **Research question:** "What is the effect of X?"
2. **Expected outcome:** "We expect Y based on theory"
3. **Business concern:** "We're worried about Z"

**None of these require directional one-tailed tests.**

### Proper Hypothesis Framing
- **H₀:** Treatment has no effect on metric
- **H₁:** Treatment affects metric (direction unknown)
- **Use two-tailed tests** to detect effects in either direction
- **Investigate any significant result**, regardless of direction

### Data Quality Notes
- Registration events may fire independently of form steps
- This is acceptable if `registration` event = success metric
- Document but don't over-concern about funnel flow logic

---

## Decision Points

### Widget Tests - Immediate Decision Needed
**Question:** Should we proceed with baseline queries for Betelli, Discount Casino, Jetbahis?

**Option A:** Extract baselines, calculate sample sizes, but strongly recommend against running tests
**Option B:** Skip baseline extraction, recommend meta-analysis of existing tests instead
**Option C:** Extract baselines only for sites not previously tested

**Your choice:** ?

### Hitpot Test - Complexity Question
**Question:** Should we use combined metric (registration + deposit) or separate analyses?

**Considerations:**
- Users must register before depositing (sequential)
- Different optimization goals at each stage
- May need two separate power analyses

**Recommendation:** Analyze both separately, then model combined funnel

---

## Next Immediate Actions

Waiting for your guidance on:
1. **Widget tests:** Proceed with baseline queries or skip to meta-analysis?
2. **Hitpot:** Ready to start baseline queries when you confirm

Current priority: **Get your strategic input on widget tests before proceeding**
