#!/usr/bin/env python3
"""
Email Verification Tests - Sample Size Analysis
Calculates required sample sizes for email verification A/B tests
Sites: Betroad, Rexbet
"""

import pandas as pd
import numpy as np
from scipy import stats
import sys

def calculate_sample_size(p1, relative_change, alpha=0.05, power=0.80):
    """
    Calculate required sample size per group for two-proportion test (two-tailed)
    
    Parameters:
    - p1: baseline conversion rate (e.g., 0.297 for 29.7%)
    - relative_change: relative effect size (e.g., -0.10 for -10% relative decrease)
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

def analyze_email_verification_test(site_name, csv_file):
    """Analyze email verification test for a single site"""
    
    # Load baseline data
    df = pd.read_csv(csv_file)
    
    # Calculate baseline metrics
    total_started = df['users_started'].sum()
    total_registered = df['users_registered'].sum()
    baseline_rate = total_registered / total_started
    avg_daily_volume = df['users_started'].mean()
    std_daily_rate = df['nrc_rate'].std()
    
    print("="*70)
    print(f"{site_name.upper()} - EMAIL VERIFICATION TEST: Sample Size Analysis")
    print("="*70)
    print(f"\n📊 Baseline Metrics (6 weeks of data):")
    print(f"   • Total users started: {total_started:,}")
    print(f"   • Total registered: {total_registered:,}")
    print(f"   • Baseline NRC rate: {baseline_rate:.2%}")
    print(f"   • Daily volume: {avg_daily_volume:.0f} users/day")
    print(f"   • Daily rate std dev: {std_daily_rate:.2%}")
    
    # Power analysis scenarios
    scenarios = [
        {"name": "Conservative", "relative_change": -0.10, "desc": "Detect -10% relative change"},
        {"name": "Moderate", "relative_change": -0.15, "desc": "Detect -15% relative change"},
        {"name": "Hovarda Effect", "relative_change": -0.165, "desc": "Detect -16.5% relative change"},
        {"name": "Aggressive", "relative_change": -0.20, "desc": "Detect -20% relative change"},
    ]
    
    print(f"\n📈 Sample Size Requirements (α=0.05, power=0.80):")
    print("-"*70)
    
    results = []
    for scenario in scenarios:
        n_per_group = calculate_sample_size(baseline_rate, scenario["relative_change"])
        total_users = n_per_group * 2
        test_days = np.ceil(total_users / avg_daily_volume)
        test_weeks = test_days / 7
        
        p_treatment = baseline_rate * (1 + scenario["relative_change"])
        absolute_diff = p_treatment - baseline_rate
        
        results.append({
            'Scenario': scenario['name'],
            'Description': scenario['desc'],
            'Treatment_Rate': f"{p_treatment:.2%}",
            'Absolute_Change': f"{absolute_diff:+.2%}",
            'n_per_group': n_per_group,
            'Total_Users': total_users,
            'Test_Days': int(test_days),
            'Test_Weeks': f"{test_weeks:.1f}"
        })
        
        print(f"\n{scenario['name']}: {scenario['desc']}")
        print(f"   • Expected treatment rate: {p_treatment:.2%} (Δ = {absolute_diff:+.2%} absolute)")
        print(f"   • Sample per group: {n_per_group:,} users")
        print(f"   • Total sample needed: {total_users:,} users")
        print(f"   • Test duration: {int(test_days)} days (~{test_weeks:.1f} weeks)")
    
    # Save results
    results_df = pd.DataFrame(results)
    output_file = f'{site_name.lower().replace(" ", "_")}_sample_sizes.csv'
    results_df.to_csv(output_file, index=False)
    print(f"\n✅ Results saved to: {output_file}")
    print("="*70)
    print()
    
    return {
        'site': site_name,
        'baseline_rate': baseline_rate,
        'daily_volume': avg_daily_volume,
        'results': results_df
    }

if __name__ == "__main__":
    print("\n" + "="*70)
    print("EMAIL VERIFICATION TESTS - SAMPLE SIZE ANALYSIS")
    print("="*70)
    print("\nTest: Email verification in registration flow")
    print("Audience: New customers")
    print("Metric: NRC (New Registering Customers)")
    print("Hypothesis: Email verification affects registration rates (two-tailed)")
    print()
    
    # Analyze both sites
    sites = [
        ('Betroad', 'betroad_baseline.csv'),
        ('Rexbet', 'rexbet_baseline.csv'),
    ]
    
    all_results = []
    for site_name, csv_file in sites:
        try:
            result = analyze_email_verification_test(site_name, csv_file)
            all_results.append(result)
        except FileNotFoundError:
            print(f"❌ Error: Could not find {csv_file}")
            print(f"   Please run the SQL query for {site_name} first.\n")
    
    if len(all_results) == 2:
        # Comparative summary
        print("\n" + "="*70)
        print("COMPARATIVE SUMMARY")
        print("="*70)
        print("\n| Site | Baseline NRC | Daily Volume | Sample Needed (Conservative) | Test Duration |")
        print("|------|--------------|--------------|------------------------------|---------------|")
        for r in all_results:
            conservative = r['results'][r['results']['Scenario'] == 'Conservative'].iloc[0]
            print(f"| {r['site']:8} | {r['baseline_rate']:>12.1%} | {r['daily_volume']:>12.0f} | {conservative['n_per_group']:>28,} | {conservative['Test_Weeks']:>13} weeks |")
        
        print("\n" + "="*70)
        print("RECOMMENDATIONS:")
        print("="*70)
        print("\n1. HYPOTHESIS FORMULATION:")
        print("   • Use two-tailed test (not directional)")
        print("   • H₀: Email verification has no effect on NRC")
        print("   • H₁: Email verification affects NRC (direction unknown)")
        print()
        print("2. SAMPLE SIZE:")
        print("   • Conservative scenario (-10% MDE) recommended")
        print("   • Provides adequate power for business-relevant effects")
        print("   • Test duration: ~2 weeks for both sites")
        print()
        print("3. IMPLEMENTATION:")
        print("   • Verify technical setup before launch")
        print("   • Document variant IDs clearly")
        print("   • Pre-register analysis plan")
        print("   • Monitor data quality daily")
        print()
