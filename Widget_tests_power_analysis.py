#!/usr/bin/env python3
"""
Widget Tests - Sample Size Analysis
Analyzes baseline data and calculates required sample sizes for:
- Betelli
- Discount Casino  
- Jetbahis
"""

import pandas as pd
import numpy as np
from scipy import stats

def calculate_sample_size(p1, relative_change, alpha=0.05, power=0.80):
    """
    Calculate required sample size per group for two-proportion test (two-tailed)
    
    Parameters:
    - p1: baseline conversion rate
    - relative_change: relative effect size (e.g., -0.10 for -10% relative change)
    - alpha: significance level (default 0.05)
    - power: statistical power (default 0.80)
    
    Returns:
    - n: required sample size per group
    """
    p2 = p1 * (1 + relative_change)
    
    # Pooled proportion
    p_pooled = (p1 + p2) / 2
    
    # Z-scores (two-tailed)
    z_alpha = stats.norm.ppf(1 - alpha/2)
    z_beta = stats.norm.ppf(power)
    
    # Sample size formula
    n = ((z_alpha * np.sqrt(2 * p_pooled * (1 - p_pooled)) + 
          z_beta * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2)))**2 / 
         (p1 - p2)**2)
    
    return int(np.ceil(n))

def analyze_widget_test(site_name, csv_file):
    """Analyze a single widget test baseline"""
    
    df = pd.read_csv(csv_file)
    
    # Extract summary statistics (from any row since they're constant)
    total_users = df['total_logged_in_6weeks'].iloc[0]
    total_my_account = df['total_my_account_clicks_6weeks'].iloc[0]
    total_sb_bets = df['total_sb_bets_6weeks'].iloc[0]
    
    avg_daily_users = df['avg_daily_logged_in'].iloc[0]
    my_account_rate = df['avg_my_account_rate'].iloc[0]
    sb_bet_rate = df['avg_sb_bet_rate'].iloc[0]
    std_my_account = df['std_dev_my_account'].iloc[0]
    std_sb_bet = df['std_dev_sb_bet'].iloc[0]
    
    print("="*70)
    print(f"{site_name.upper()} - WIDGET TEST: Sample Size Analysis")
    print("="*70)
    print(f"\n📊 Baseline Metrics (6 weeks of data):")
    print(f"   • Total logged-in users: {total_users:,}")
    print(f"   • Daily volume: {avg_daily_users:.0f} users/day")
    print(f"   • PRIMARY: My Account click rate: {my_account_rate:.2%} (std: {std_my_account:.2%})")
    print(f"   • SECONDARY: SB bet rate: {sb_bet_rate:.2%} (std: {std_sb_bet:.2%})")
    
    # Check if SB bet rate is viable
    if sb_bet_rate < 0.01:
        print(f"\n   ⚠️  WARNING: SB bet rate is {sb_bet_rate:.3%} - too low for reliable testing!")
    
    # Power analysis scenarios for PRIMARY metric only
    scenarios = [
        {"name": "Conservative", "relative_change": -0.10},
        {"name": "Moderate", "relative_change": -0.15},
        {"name": "Past Widget Tests", "relative_change": 0.027},  # Slotbon: +2.7%
        {"name": "Aggressive", "relative_change": -0.20},
    ]
    
    print(f"\n📈 Sample Size Requirements - PRIMARY METRIC (My Account Clicks):")
    print(f"   (Two-tailed test, α=0.05, power=0.80)")
    print("-"*70)
    
    results = []
    for scenario in scenarios:
        n_per_group = calculate_sample_size(my_account_rate, scenario["relative_change"])
        total_users_needed = n_per_group * 2
        test_days = np.ceil(total_users_needed / avg_daily_users)
        test_weeks = test_days / 7
        
        p_treatment = my_account_rate * (1 + scenario["relative_change"])
        absolute_diff = p_treatment - my_account_rate
        
        results.append({
            'Scenario': scenario['name'],
            'Effect': f"{scenario['relative_change']:+.1%}",
            'Treatment_Rate': f"{p_treatment:.2%}",
            'Absolute_Change': f"{absolute_diff:+.2%}",
            'n_per_group': n_per_group,
            'Total_Users': total_users_needed,
            'Test_Days': int(test_days),
            'Test_Weeks': f"{test_weeks:.1f}"
        })
        
        direction = "decrease" if scenario['relative_change'] < 0 else "increase"
        print(f"\n{scenario['name']}: Detect {abs(scenario['relative_change']):.0%} relative {direction}")
        print(f"   • Expected treatment rate: {p_treatment:.2%} (Δ = {absolute_diff:+.2%} absolute)")
        print(f"   • Sample per group: {n_per_group:,} users")
        print(f"   • Total sample needed: {total_users_needed:,} users")
        print(f"   • Test duration: {int(test_days)} days (~{test_weeks:.1f} weeks)")
    
    # Note about secondary metric
    print(f"\n📊 SECONDARY METRIC (SB Bets) - Sample Size Considerations:")
    if sb_bet_rate < 0.01:
        print(f"   ⚠️  CANNOT TEST: Baseline rate {sb_bet_rate:.3%} is too low")
        print(f"   • Would require prohibitively large sample sizes")
        print(f"   • Recommend removing this metric or focusing on subgroup with betting activity")
    else:
        # Calculate for secondary if viable
        n_secondary = calculate_sample_size(sb_bet_rate, -0.20)  # 20% relative change
        print(f"   • Baseline rate: {sb_bet_rate:.2%}")
        print(f"   • Sample needed (±20% change): {n_secondary:,} per group")
        print(f"   • Test duration: {np.ceil(n_secondary * 2 / avg_daily_users):.0f} days")
    
    # Save results
    results_df = pd.DataFrame(results)
    output_file = f'/home/claude/{site_name.lower().replace(" ", "_")}_sample_sizes.csv'
    results_df.to_csv(output_file, index=False)
    print(f"\n✅ Results saved to: {output_file}")
    print("="*70)
    print()
    
    return {
        'site': site_name,
        'daily_volume': avg_daily_users,
        'my_account_rate': my_account_rate,
        'sb_bet_rate': sb_bet_rate,
        'results': results_df
    }

# Analyze all three sites
print("\n" + "="*70)
print("WIDGET TESTS - COMPREHENSIVE POWER ANALYSIS")
print("="*70)
print("\nTest: Amount Widget (Auto-show balance)")
print("Audience: Logged-in users")
print("Primary Metric: My Account click rate")
print("Secondary Metric: Sportsbook bet placement rate")
print()

sites = [
    ('Betelli', 'betteli_baseline.csv'),
    ('Discount Casino', 'dd_baseline.csv'),
    ('Jetbahis', 'jetbahis_baseline.csv'),
]

all_results = []
for site_name, csv_file in sites:
    result = analyze_widget_test(site_name, csv_file)
    all_results.append(result)

# Comparative summary
print("\n" + "="*70)
print("COMPARATIVE SUMMARY - ALL THREE SITES")
print("="*70)
print("\n| Site | Daily Volume | My Account Rate | SB Bet Rate | Conservative Sample (10%) | Test Duration |")
print("|------|--------------|-----------------|-------------|---------------------------|---------------|")
for r in all_results:
    conservative = r['results'][r['results']['Scenario'] == 'Conservative'].iloc[0]
    print(f"| {r['site']:16} | {r['daily_volume']:>12.0f} | {r['my_account_rate']:>15.1%} | {r['sb_bet_rate']:>11.1%} | {conservative['n_per_group']:>25,} | {conservative['Test_Weeks']:>13} weeks |")

print("\n" + "="*70)
print("KEY FINDINGS:")
print("="*70)
print("\n1. PRIMARY METRIC (My Account Clicks):")
print("   • All three sites have VERY HIGH baseline rates (75-93%)")
print("   • Most users already click My Account regardless of widget")
print("   • Small absolute changes translate to small relative changes")
print("   • Tests are feasible but may detect ceiling effects")
print()
print("2. SECONDARY METRIC (SB Bets):")
print("   • Jetbahis: 0.0% - CANNOT TEST (no baseline betting activity)")
print("   • Betelli: 5.7% - Marginal (requires large samples)")
print("   • Discount Casino: 5.1% - Marginal (requires large samples)")
print()
print("3. RECOMMENDATIONS:")
print("   • PRIMARY metric is testable but near ceiling (limited upside)")
print("   • SECONDARY metric should be removed (insufficient baseline activity)")
print("   • Consider alternative metrics that aren't already saturated")
print()



"""
===========================================================================================

===========================================================================================
"""


#!/usr/bin/env python3
"""
Widget Tests - Sample Size Analysis (UPDATED FOR NEW CSV FORMAT)
Uses SB-only baseline CSVs produced by the query:

    date,
    logged_in_sb_users,
    my_account_users,
    my_account_rate,
    deposit_window_users,
    deposit_window_rate,
    deposit_initiated_users,
    deposit_initiated_rate,
    bet_users,
    bet_rate
"""

import pandas as pd
import numpy as np
from scipy import stats

def calculate_sample_size(p1, relative_change, alpha=0.05, power=0.80):
    """Two-proportion Z-test sample size per group"""
    p2 = p1 * (1 + relative_change)
    p_pool = (p1 + p2) / 2
    
    z_alpha = stats.norm.ppf(1 - alpha/2)
    z_beta = stats.norm.ppf(power)
    
    n = ((z_alpha * np.sqrt(2 * p_pool * (1 - p_pool)) +
          z_beta * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2) / ((p1 - p2) ** 2)
    
    return int(np.ceil(n))

def analyze_widget_test(site_name, csv_file):
    df = pd.read_csv(csv_file)

    # --- NEW BASELINE FORMAT ---
    avg_daily_users = df['logged_in_sb_users'].mean()
    my_account_rate = df['my_account_rate'].mean()
    sb_bet_rate = df['bet_rate'].mean()
    
    std_my_account = df['my_account_rate'].std()
    std_sb_bet = df['bet_rate'].std()
    
    total_users = df['logged_in_sb_users'].sum()
    total_my_account = df['my_account_users'].sum()
    total_sb_bets = df['bet_users'].sum()

    # Print header
    print("="*70)
    print(f"{site_name.upper()} - WIDGET TEST: Sample Size Analysis")
    print("="*70)
    print(f"\n📊 Baseline Metrics (SB-only):")
    print(f"   • Total logged-in SB users: {total_users:,}")
    print(f"   • Avg daily SB users: {avg_daily_users:.0f}")
    print(f"   • PRIMARY: My Account click rate: {my_account_rate:.2%} (std: {std_my_account:.2%})")
    print(f"   • SECONDARY: SB bet rate: {sb_bet_rate:.2%} (std: {std_sb_bet:.2%})")

    if sb_bet_rate < 0.01:
        print(f"\n   ⚠️  SB bet rate ({sb_bet_rate:.2%}) is too low for reliable statistical testing.\n")

    # --- SCENARIOS ---
    scenarios = [
        {"name": "Conservative", "relative_change": -0.10},
        {"name": "Moderate", "relative_change": -0.15},
        {"name": "Past Widget Tests", "relative_change": 0.027},
        {"name": "Aggressive", "relative_change": -0.20},
    ]

    print(f"\n📈 Sample Size Requirements - PRIMARY METRIC")
    print(f"   (Two-tailed, α=0.05, power=0.80)")
    print("-"*70)

    results = []
    for scenario in scenarios:
        rc = scenario['relative_change']
        n_per_group = calculate_sample_size(my_account_rate, rc)
        total_needed = n_per_group * 2
        test_days = np.ceil(total_needed / avg_daily_users)
        
        p_treat = my_account_rate * (1 + rc)
        abs_diff = p_treat - my_account_rate
        
        results.append({
            "Scenario": scenario['name'],
            "Effect": f"{rc:+.1%}",
            "Treatment_Rate": f"{p_treat:.2%}",
            "Absolute_Change": f"{abs_diff:+.2%}",
            "n_per_group": n_per_group,
            "Total_Users": total_needed,
            "Test_Days": int(test_days),
            "Test_Weeks": f"{test_days/7:.1f}"
        })

        print(f"\n{scenario['name']}: Detect {abs(rc):.0%} relative change")
        print(f"   • Expected treatment rate: {p_treat:.2%} (Δ = {abs_diff:+.2%})")
        print(f"   • Required per variant: {n_per_group:,}")
        print(f"   • Total sample: {total_needed:,}")
        print(f"   • Test duration: {int(test_days)} days (~{test_days/7:.1f} weeks)")

    # Save CSV
    results_df = pd.DataFrame(results)
    outfile = f"{site_name.lower().replace(' ','_')}_sample_sizes.csv"
    results_df.to_csv(outfile, index=False)
    print(f"\n✅ Results saved to: {outfile}")
    print("="*70 + "\n")

    return {
        'site': site_name,
        'daily_volume': avg_daily_users,
        'my_account_rate': my_account_rate,
        'sb_bet_rate': sb_bet_rate,
        'results': results_df
    }


# --- RUN ALL THREE ---
sites = [
    ("Betelli", "Betteli_Balance_Widget_Baseline.csv"),
    ("Discount Casino", "DiscoutCasinoi_Balance_Widget_Baseline.csv"),
    ("Jetbahis", "Jetbahis_Balance_Widget_Baseline.csv")
]

print("\n" + "="*70)
print("WIDGET TESTS - COMPREHENSIVE POWER ANALYSIS (UPDATED FORMAT)")
print("="*70)

all_results = [analyze_widget_test(name, csv) for name, csv in sites]

