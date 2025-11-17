# A/B Test Sample Size Planning - November 14, 2025

## Overview

This repository contains baseline data collection queries, power analysis scripts, and sample size calculations for 6 planned A/B tests across multiple brands.

## Test Queue

| Site | Test | Audience | Primary Metric | Status |
|------|------|----------|----------------|--------|
| **Betroad** | Email verification | New customers | NRC | ✅ Complete |
| **Rexbet** | Email verification | New customers | NRC | ✅ Complete |
| **Betelli** | Amount widget | Logged-in users | My Account clicks | ✅ Complete |
| **Discount Casino** | Amount widget | Logged-in users | My Account clicks | ✅ Complete |
| **Jetbahis** | Amount widget | Logged-in users | My Account clicks | ✅ Complete |
| **Hitpot** | Simplified registration | New users/FTD | Registration + Deposit | 🔄 Pending |

## Repository Structure

```
├── sql_queries.sql                          # All BigQuery baseline data queries
├── email_verification_power_analysis.py     # Power analysis for registration tests
├── widget_tests_power_analysis.py           # Power analysis for widget tests
├── widget_tests_critique.md                 # Methodological review of past widget tests
├── master_workflow.md                       # Project workflow and status
└── README.md                                # This file
```

## Workflow

### 1. Data Collection (BigQuery)

Run queries from `sql_queries.sql` to extract 6-week baseline data:

**Email Verification Tests:**
- `betroad_baseline.csv` (Query 1.1)
- `rexbet_baseline.csv` (Query 1.2)

**Widget Tests:**
- `betelli_baseline.csv` (Query 2.1)
- `discount_casino_baseline.csv` (Query 2.2)
- `jetbahis_baseline.csv` (Query 2.3)

**Hitpot Test:**
- First run exploratory query (3.1) to identify events
- Then run baseline query (3.2) - TBD

### 2. Power Analysis (Python)

**Email Verification Tests:**
```bash
python3 email_verification_power_analysis.py
```

Requires: `betroad_baseline.csv`, `rexbet_baseline.csv`

**Widget Tests:**
```bash
python3 widget_tests_power_analysis.py
```

Requires: `betelli_baseline.csv`, `dd_baseline.csv`, `jetbahis_baseline.csv`

### 3. Review Outputs

Sample size CSVs generated:
- `betroad_sample_sizes.csv`
- `rexbet_sample_sizes.csv`
- `betelli_sample_sizes.csv`
- `discount_casino_sample_sizes.csv`
- `jetbahis_sample_sizes.csv`

## Key Results Summary

### Email Verification Tests ✅

| Site | Baseline NRC | Daily Volume | Sample Needed | Duration |
|------|--------------|--------------|---------------|----------|
| **Betroad** | 29.78% | 465/day | 3,591 per group | ~16 days |
| **Rexbet** | 22.17% | 727/day | 5,309 per group | ~15 days |

**Recommendation:** ✅ **PROCEED** with both tests
- Well-powered to detect business-relevant effects (±10% relative)
- Feasible duration (~2-3 weeks)
- Clear metrics and audience

### Widget Tests ⚠️

| Site | My Account Rate | SB Bet Rate | Sample Needed | Duration |
|------|-----------------|-------------|---------------|----------|
| **Betelli** | 91.3% | 5.7% | 216 per group | 2 days |
| **Discount Casino** | 92.7% | 5.1% | 191 per group | <1 day |
| **Jetbahis** | 75.7% | 0.0% | 552 per group | <1 day |

**Critical Issues:**
1. **Ceiling Effect:** 76-93% already click My Account (limited upside)
2. **Secondary Metric Untestable:** 
   - Jetbahis: 0% SB betting (cannot test)
   - Others: 5% rate requires 5,000+ users per group (6+ weeks)
3. **Past Tests:** 3 brands already tested this with consistent results

**Recommendation:** ⚠️ **REVIEW REQUIRED** - See critique document

### Hitpot Test 🔄

Status: Pending baseline data collection
- Need to identify registration/deposit events
- Dual metric analysis required

## Methodological Guidance

### Research Question vs. Hypothesis

When test documents say "hypothesis," they often mean:

1. **Research Question:** "What is the effect of X on Y?"
2. **Expected Outcome:** "We expect Z based on theory/prior tests"
3. **Business Concern:** "We're worried about W"

**None of these require directional (one-tailed) hypotheses.**

### Proper Hypothesis Framework

✅ **Correct Approach:**
- **H₀:** Treatment has no effect on metric
- **H₁:** Treatment affects metric (direction unknown)
- Use **two-tailed tests** to detect effects in either direction
- Investigate ANY statistically significant result

❌ **Avoid:**
- Directional predictions ("should reduce" / "should increase")
- Dismissing opposite-direction findings as "not supported"
- One-tailed tests unless strong prior evidence

### Why This Matters

**Example from past widget tests:**
- Prediction: "Auto-showing balance should reduce My Account clicks"
- Finding: Clicks **increased** significantly (p<0.001)
- Reported as: "NOT SUPPORTED"

**Problem:** A statistically significant opposite effect IS a finding, not a null result!

**Correct interpretation:** 
- "Significant effect found in opposite direction"
- "Auto-showing balance increases user engagement with account"
- "Requires investigation of mechanism and business implications"

## Technical Setup Requirements

Based on past test failures, ensure:

1. **Clear Documentation:**
   - Map variant IDs to names explicitly
   - Document which group gets which experience
   - Screenshot what each variant looks like

2. **Pre-Launch Verification:**
   - Run 24-48 hour pilot
   - Verify correct groups get correct experiences
   - Test metrics tracking
   - Validate analysis code on pilot data

3. **During Test:**
   - Monitor data quality daily
   - Check group balance
   - Log any technical issues immediately
   - Don't peek at results for winner picking

4. **Pre-Registered Analysis Plan:**
   - Primary metric defined upfront
   - Success criteria documented
   - Analysis approach locked before test
   - Secondary metrics clearly separated

## Data Quality Notes

### Registration Events
- Registration events may fire independently of form steps
- `registration` event = success metric (not dependent on form flow)
- This is acceptable as long as success event is reliable

### User Identification
- **Logged-in users:** Use `user_id` (not `user_pseudo_id`)
- **New customers:** Can use `user_pseudo_id` for session tracking
- Verify user ID availability before planning logged-in user tests

### Baseline Variability
- High daily variability (CV > 30%) may indicate:
  - Insufficient sample for daily measurements
  - External factors affecting conversion
  - Data quality issues
- Consider longer test durations when variability is high

## Critical Reminders

1. **Two-tailed tests** are scientifically appropriate for most A/B tests
2. **Significant results** in unexpected directions are findings, not failures
3. **Past test results** should inform future test planning
4. **Technical setup** is as important as statistical methodology
5. **Ceiling effects** (90%+ baseline) limit upside potential

## Contact & Questions

For questions about:
- **Methodology:** See `widget_tests_critique.md` for detailed reasoning
- **Workflow:** See `master_workflow.md` for project status
- **Past tests:** Review past analysis notebooks and critique documents

---

**Last Updated:** November 14, 2025  
**Analyst:** Ashkan (Product Optimization Team)
