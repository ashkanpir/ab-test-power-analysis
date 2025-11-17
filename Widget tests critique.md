# Widget Test Methodology Critique

## Executive Summary

Three brands (Slotbon, Bluffbet, Jetbahis) tested the same feature: auto-showing balance vs. requiring user action. All three tests found **statistically significant effects opposite to expectations**, yet all were labeled "NOT SUPPORTED" and dismissed.

**Core Problem:** Directional hypotheses ("should reduce") created a prophecy framework where unexpected findings were dismissed rather than investigated.

---

## The Hypothesis Problem

### What Was Stated (From Notebooks)

```python
# Primary H1: Auto-showing balance REDUCES My Account panel opens (friction ↓)
# Secondary H1: Auto-showing balance INCREASES Sportsbook betting (engagement ↑)
```

### The Conclusion Logic

```python
'conclusion': 'SUPPORTED' if result['significant'] and result['difference'] < 0 
             else 'NOT SUPPORTED' if result['significant'] and result['difference'] > 0
             else 'INCONCLUSIVE'
```

### Why This Is Problematic

1. **Prophecy vs. Hypothesis**
   - Stated: "Auto-showing **should** reduce clicks"
   - Proper hypothesis: "Auto-showing **affects** clicks (direction unknown)"

2. **Finding Dismissal**
   - When data showed **opposite effect**, labeled "NOT SUPPORTED"
   - Should have been: "**SIGNIFICANT OPPOSITE EFFECT FOUND**"

3. **Scientific Method Violation**
   - Good science: Let data guide conclusions
   - This approach: Reject data that doesn't match predictions

---

## What The Data Actually Shows

### Consistent Pattern Across All Three Brands

| Brand | Primary Metric (My Account Clicks) | Secondary Metric (SB Bets) | Conclusion Given |
|-------|-----------------------------------|---------------------------|------------------|
| **Slotbon** | ↑ **+1.33pp** (p=0.033, significant) | ↑ +0.775pp (not significant) | NOT SUPPORTED |
| **Bluffbet** | ↑ **+4.50pp** (p<0.001, highly significant) | ↓ -0.018pp (not significant) | NOT SUPPORTED |
| **Jetbahis** | ↑ **+67.30pp** (p<0.001, highly significant) | ↑ +4.17pp (not significant) | NOT SUPPORTED |

### What This Pattern Means

**All three brands showed the same direction:** Auto-showing balance **INCREASES** My Account interactions.

**Proper interpretation:**
1. The widget **does affect user behavior** (statistically significant)
2. The effect is **opposite to expectation** (increases, not reduces)
3. This is **consistent across brands** (not random)
4. The secondary metric is **inconclusive** (not enough power or wrong metric)

**Actual business insight:** Auto-showing balance draws user attention to their account, increasing engagement rather than reducing friction.

---

## The Research Question vs. Hypothesis Issue

When test documents say "hypothesis," they actually mean:

1. **Research Question:** "What is the effect of auto-showing balance on user behavior?"
2. **Expected Outcome:** "We expect it to reduce clicks based on UX theory"
3. **Business Concern:** "We're worried this might hurt engagement"

**None of these require directional (one-tailed) hypotheses.**

### Proper Scientific Framing

**Null Hypothesis (H₀):** Auto-showing balance has no effect on My Account click rates  
**Alternative Hypothesis (H₁):** Auto-showing balance affects My Account click rates  

**Then:**
- If p < 0.05: Reject H₀ → There IS an effect
- Examine direction and magnitude of effect
- Investigate WHY the effect occurs

**NOT:**
- Predict direction beforehand
- Dismiss findings that don't match prediction

---

## Why This Matters for Future Tests

### The Cost of Dismissing Opposite Findings

Three brands ran expensive A/B tests and found consistent, significant results. By labeling them "NOT SUPPORTED" instead of investigating the opposite effect:

1. **Lost Product Insight:** Why does auto-showing increase engagement?
2. **Wasted Resources:** Testing same thing on 3 more brands despite clear pattern
3. **Missed Opportunity:** Could have learned what users actually want

### Proposed Alternative Tests (If Goal is Reducing Friction)

If the business goal is genuinely to **reduce My Account friction**, consider:

1. **Inline Balance Display:** Show balance in multiple locations (not just header)
2. **Smart Defaults:** Pre-populate withdrawal amounts based on balance
3. **Quick Actions:** One-tap deposit/withdrawal from any page
4. **Balance Notifications:** Proactive alerts for low balance

These address friction without the opposite effect risk.

### Proposed Alternative Tests (If Goal is Understanding Engagement)

If the goal is to **understand what increases engagement**:

1. **Balance Visibility Variants:** Test different display styles
2. **Balance Context:** Show balance with betting suggestions
3. **Gamification:** Progress bars or achievement displays
4. **Personalization:** Adaptive balance prominence based on user type

These embrace the finding that visibility increases engagement.

---

## Recommendations for Current Test Queue

### Widget Tests (Betelli, Discount Casino, Jetbahis)

**Recommendation: DO NOT RUN AS PLANNED**

**Reasoning:**
1. Three brands already tested identical feature
2. All three showed consistent opposite effects
3. Running same test wastes resources
4. Demonstrates ignoring existing evidence

**Alternative Approaches:**

**Option A: Meta-Analysis**
- Combine data from Slotbon, Bluffbet, Jetbahis (3 completed tests)
- Calculate pooled effect size and confidence intervals
- Understand variance across brands
- Make decision based on comprehensive evidence

**Option B: Different Test**
- Test *why* auto-showing increases clicks
- Test *alternatives* that achieve stated goal
- Test *variations* of widget design (not binary on/off)

**Option C: Segmentation Analysis**
- Analyze existing data by user segments
- Maybe effect differs for new vs. returning users
- Maybe effect differs by device or region
- Targeted implementation rather than blanket rollout

---

## Statistical Methodology Issues

### One-Tailed vs. Two-Tailed Tests

The conclusion logic implies one-tailed thinking, but the analysis should use two-tailed tests:

**Current approach (implicit):**
- Test only if treatment < control
- Reject findings where treatment > control

**Proper approach:**
- Test if treatment ≠ control
- Investigate any significant difference
- Direction informs business decision, not statistical conclusion

### Power Analysis Concerns

From Jetbahis results:
- `"observed_powers_one_tailed": [1.0, 1.0]`

This suggests they're calculating power **after** the test, which is problematic:
- Post-hoc power analysis is controversial
- Power should guide **sample size** before test, not validate after
- Observed power = 1.0 means they had massive effect sizes or huge samples

### Multiple Comparisons

Testing multiple metrics (primary, secondary, segmentations) without adjustment increases false positive risk. Proper approaches:

1. **Pre-register primary metric** (one decisive test)
2. **Bonferroni correction** for multiple tests
3. **Hierarchical testing** (test secondary only if primary significant)

---

## Key Principles for Future Tests

1. **Hypothesis Formation**
   - State proper null/alternative hypotheses
   - Avoid directional predictions unless strong prior evidence
   - Two-tailed tests by default

2. **Finding Interpretation**
   - Significant results in ANY direction are findings
   - "Opposite effect" ≠ "no effect"
   - Investigate unexpected results rather than dismissing them

3. **Evidence Integration**
   - Consider past test results before running new tests
   - Meta-analysis when multiple brands tested same feature
   - Don't repeat tests that already have clear answers

4. **Business Alignment**
   - Clarify the actual goal (reduce friction vs. increase engagement)
   - Test metrics that align with goals
   - Question secondary hypotheses that seem arbitrary

---

## Conclusion

The widget tests demonstrate a methodological pattern where:
1. Directional "prophecy" hypotheses were stated upfront
2. Significant opposite findings were dismissed as "NOT SUPPORTED"
3. Same test is queued for more brands despite clear consistent pattern

**This is exactly the issue with the email verification test hypotheses.**

The upcoming test planning should:
- Use proper scientific hypotheses (not predictions)
- Use two-tailed tests (detect effects in either direction)
- Integrate existing evidence before planning new tests
- Distinguish between research questions, expectations, and hypotheses
