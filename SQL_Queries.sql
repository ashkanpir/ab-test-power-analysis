-- ============================================================================
-- A/B TEST BASELINE DATA QUERIES
-- Purpose: Extract 6-week baseline data for sample size calculations
-- Date: November 14, 2025
-- ============================================================================

-- ============================================================================
-- SECTION 1: EMAIL VERIFICATION TESTS (Registration Flow)
-- ============================================================================
-- Audience: New customers
-- Metric: NRC (New Registering Customers)
-- Sites: Betroad, Rexbet
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1.1 BETROAD Email Verification Baseline
-- Property ID: 298828340
-- ----------------------------------------------------------------------------

WITH daily_funnel AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) as date,
    
    -- Users who started registration
    COUNT(DISTINCT CASE 
      WHEN event_name = 'registration_form_start' 
      THEN user_pseudo_id 
    END) as users_started,
    
    -- Users who completed registration (NRC)
    COUNT(DISTINCT CASE 
      WHEN event_name = 'registration' 
      THEN user_pseudo_id 
    END) as users_registered,
    
    -- Users who had errors
    COUNT(DISTINCT CASE 
      WHEN event_name = 'registration_error' 
      THEN user_pseudo_id 
    END) as users_with_errors
    
  FROM `nabuminds.analytics_298828340.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 6 WEEK))
    AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
  GROUP BY date
)

SELECT 
  date,
  users_started,
  users_registered,
  users_with_errors,
  SAFE_DIVIDE(users_registered, users_started) as nrc_rate,
  
  -- Summary statistics for power calculation
  AVG(users_started) OVER() as avg_daily_starts,
  AVG(SAFE_DIVIDE(users_registered, users_started)) OVER() as avg_nrc_rate,
  STDDEV(SAFE_DIVIDE(users_registered, users_started)) OVER() as std_dev_nrc,
  
  -- Totals
  SUM(users_started) OVER() as total_starts_6weeks,
  SUM(users_registered) OVER() as total_registered_6weeks
  
FROM daily_funnel
ORDER BY date;

-- Save output as: betroad_baseline.csv

-- ----------------------------------------------------------------------------
-- 1.2 REXBET Email Verification Baseline
-- Property ID: 271530837
-- ----------------------------------------------------------------------------

WITH daily_funnel AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) as date,
    
    COUNT(DISTINCT CASE 
      WHEN event_name = 'registration_form_start' 
      THEN user_pseudo_id 
    END) as users_started,
    
    COUNT(DISTINCT CASE 
      WHEN event_name = 'registration' 
      THEN user_pseudo_id 
    END) as users_registered,
    
    COUNT(DISTINCT CASE 
      WHEN event_name = 'registration_error' 
      THEN user_pseudo_id 
    END) as users_with_errors
    
  FROM `nabuminds.analytics_271530837.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 6 WEEK))
    AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
  GROUP BY date
)

SELECT 
  date,
  users_started,
  users_registered,
  users_with_errors,
  SAFE_DIVIDE(users_registered, users_started) as nrc_rate,
  AVG(users_started) OVER() as avg_daily_starts,
  AVG(SAFE_DIVIDE(users_registered, users_started)) OVER() as avg_nrc_rate,
  STDDEV(SAFE_DIVIDE(users_registered, users_started)) OVER() as std_dev_nrc,
  SUM(users_started) OVER() as total_starts_6weeks,
  SUM(users_registered) OVER() as total_registered_6weeks
  
FROM daily_funnel
ORDER BY date;

-- Save output as: rexbet_baseline.csv


-- ============================================================================
-- SECTION 2: WIDGET TESTS (Amount Widget - Balance Display)
-- ============================================================================
-- Audience: Logged-in users
-- Primary Metric: My Account click rate
-- Secondary Metric: SB bet placement rate
-- Sites: Betelli, Discount Casino, Jetbahis
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 2.1 BETELLI Widget Test Baseline
-- Property ID: 374934400
-- ----------------------------------------------------------------------------

WITH daily_logged_in_users AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) as date,
    user_id,
    
    -- Track interactions
    MAX(CASE WHEN event_name = 'my_account_click' THEN 1 ELSE 0 END) as clicked_my_account,
    MAX(CASE WHEN event_name = 'sb_bet_placed' THEN 1 ELSE 0 END) as placed_sb_bet
    
  FROM `nabuminds.analytics_374934400.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 6 WEEK))
    AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
    AND user_id IS NOT NULL  -- Only logged-in users
  GROUP BY date, user_id
),

daily_metrics AS (
  SELECT
    date,
    COUNT(DISTINCT user_id) as logged_in_users,
    SUM(clicked_my_account) as users_clicked_my_account,
    SUM(placed_sb_bet) as users_placed_sb_bet
  FROM daily_logged_in_users
  GROUP BY date
)

SELECT 
  date,
  logged_in_users,
  users_clicked_my_account,
  users_placed_sb_bet,
  SAFE_DIVIDE(users_clicked_my_account, logged_in_users) as my_account_rate,
  SAFE_DIVIDE(users_placed_sb_bet, logged_in_users) as sb_bet_rate,
  AVG(logged_in_users) OVER() as avg_daily_logged_in,
  AVG(SAFE_DIVIDE(users_clicked_my_account, logged_in_users)) OVER() as avg_my_account_rate,
  AVG(SAFE_DIVIDE(users_placed_sb_bet, logged_in_users)) OVER() as avg_sb_bet_rate,
  STDDEV(SAFE_DIVIDE(users_clicked_my_account, logged_in_users)) OVER() as std_dev_my_account,
  STDDEV(SAFE_DIVIDE(users_placed_sb_bet, logged_in_users)) OVER() as std_dev_sb_bet,
  SUM(logged_in_users) OVER() as total_logged_in_6weeks,
  SUM(users_clicked_my_account) OVER() as total_my_account_clicks_6weeks,
  SUM(users_placed_sb_bet) OVER() as total_sb_bets_6weeks
  
FROM daily_metrics
ORDER BY date;

-- Save output as: betelli_baseline.csv

-- ----------------------------------------------------------------------------
-- 2.2 DISCOUNT CASINO Widget Test Baseline
-- Property ID: 271547113
-- ----------------------------------------------------------------------------

WITH daily_logged_in_users AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) as date,
    user_id,
    MAX(CASE WHEN event_name = 'my_account_click' THEN 1 ELSE 0 END) as clicked_my_account,
    MAX(CASE WHEN event_name = 'sb_bet_placed' THEN 1 ELSE 0 END) as placed_sb_bet
  FROM `nabuminds.analytics_271547113.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 6 WEEK))
    AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
    AND user_id IS NOT NULL
  GROUP BY date, user_id
),

daily_metrics AS (
  SELECT
    date,
    COUNT(DISTINCT user_id) as logged_in_users,
    SUM(clicked_my_account) as users_clicked_my_account,
    SUM(placed_sb_bet) as users_placed_sb_bet
  FROM daily_logged_in_users
  GROUP BY date
)

SELECT 
  date,
  logged_in_users,
  users_clicked_my_account,
  users_placed_sb_bet,
  SAFE_DIVIDE(users_clicked_my_account, logged_in_users) as my_account_rate,
  SAFE_DIVIDE(users_placed_sb_bet, logged_in_users) as sb_bet_rate,
  AVG(logged_in_users) OVER() as avg_daily_logged_in,
  AVG(SAFE_DIVIDE(users_clicked_my_account, logged_in_users)) OVER() as avg_my_account_rate,
  AVG(SAFE_DIVIDE(users_placed_sb_bet, logged_in_users)) OVER() as avg_sb_bet_rate,
  STDDEV(SAFE_DIVIDE(users_clicked_my_account, logged_in_users)) OVER() as std_dev_my_account,
  STDDEV(SAFE_DIVIDE(users_placed_sb_bet, logged_in_users)) OVER() as std_dev_sb_bet,
  SUM(logged_in_users) OVER() as total_logged_in_6weeks,
  SUM(users_clicked_my_account) OVER() as total_my_account_clicks_6weeks,
  SUM(users_placed_sb_bet) OVER() as total_sb_bets_6weeks
FROM daily_metrics
ORDER BY date;

-- Save output as: discount_casino_baseline.csv

-- ----------------------------------------------------------------------------
-- 2.3 JETBAHIS Widget Test Baseline
-- Property ID: 271552729
-- ----------------------------------------------------------------------------

WITH daily_logged_in_users AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) as date,
    user_id,
    MAX(CASE WHEN event_name = 'my_account_click' THEN 1 ELSE 0 END) as clicked_my_account,
    MAX(CASE WHEN event_name = 'sb_bet_placed' THEN 1 ELSE 0 END) as placed_sb_bet
  FROM `nabuminds.analytics_271552729.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 6 WEEK))
    AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
    AND user_id IS NOT NULL
  GROUP BY date, user_id
),

daily_metrics AS (
  SELECT
    date,
    COUNT(DISTINCT user_id) as logged_in_users,
    SUM(clicked_my_account) as users_clicked_my_account,
    SUM(placed_sb_bet) as users_placed_sb_bet
  FROM daily_logged_in_users
  GROUP BY date
)

SELECT 
  date,
  logged_in_users,
  users_clicked_my_account,
  users_placed_sb_bet,
  SAFE_DIVIDE(users_clicked_my_account, logged_in_users) as my_account_rate,
  SAFE_DIVIDE(users_placed_sb_bet, logged_in_users) as sb_bet_rate,
  AVG(logged_in_users) OVER() as avg_daily_logged_in,
  AVG(SAFE_DIVIDE(users_clicked_my_account, logged_in_users)) OVER() as avg_my_account_rate,
  AVG(SAFE_DIVIDE(users_placed_sb_bet, logged_in_users)) OVER() as avg_sb_bet_rate,
  STDDEV(SAFE_DIVIDE(users_clicked_my_account, logged_in_users)) OVER() as std_dev_my_account,
  STDDEV(SAFE_DIVIDE(users_placed_sb_bet, logged_in_users)) OVER() as std_dev_sb_bet,
  SUM(logged_in_users) OVER() as total_logged_in_6weeks,
  SUM(users_clicked_my_account) OVER() as total_my_account_clicks_6weeks,
  SUM(users_placed_sb_bet) OVER() as total_sb_bets_6weeks
FROM daily_metrics
ORDER BY date;

-- Save output as: jetbahis_baseline.csv


-- ============================================================================
-- SECTION 3: HITPOT SIMPLIFIED REGISTRATION TEST
-- ============================================================================
-- Audience: New users/FTD
-- Metrics: Registration success + Deposit complete (dual metric)
-- Site: Hitpot
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 3.1 HITPOT - Explore Available Events
-- Property ID: 490858540
-- ----------------------------------------------------------------------------

-- First, discover what events exist for registration and deposits
SELECT
  event_name,
  COUNT(*) AS event_count,
  COUNT(DISTINCT user_pseudo_id) AS distinct_users,
  MIN(PARSE_DATE('%Y%m%d', event_date)) as earliest_date,
  MAX(PARSE_DATE('%Y%m%d', event_date)) as latest_date
FROM `nabuminds.analytics_490858540.events_*`
WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 6 WEEK))
  AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
  AND (
    LOWER(event_name) LIKE '%regist%' OR 
    LOWER(event_name) LIKE '%deposit%' OR
    LOWER(event_name) LIKE '%ftd%'
  )
GROUP BY event_name
ORDER BY event_count DESC;

-- ----------------------------------------------------------------------------
-- 3.2 HITPOT - Baseline Data (TO BE COMPLETED AFTER EVENT EXPLORATION)
-- Property ID: 490858540
-- ----------------------------------------------------------------------------

-- NOTE: Query structure depends on event names discovered in 3.1
-- Will follow similar pattern to email verification tests but with dual metrics

-- Expected structure:
-- WITH daily_funnel AS (
--   SELECT
--     date,
--     users_started_registration,
--     users_completed_registration,
--     users_initiated_deposit,
--     users_completed_deposit (FTD)
--   FROM events
-- )
-- SELECT ... (calculate rates and statistics)

-- Save output as: hitpot_baseline.csv


-- ============================================================================
-- EXPLORATORY QUERIES (Used During Analysis)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- Check event structure for any site
-- Replace PROPERTY_ID with actual ID
-- ----------------------------------------------------------------------------

SELECT
  event_name,
  COUNT(*) AS event_count,
  COUNT(DISTINCT user_pseudo_id) AS distinct_users
FROM `nabuminds.analytics_PROPERTY_ID.events_*`
WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 7 DAY))
  AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
GROUP BY event_name
ORDER BY event_count DESC
LIMIT 50;

-- ----------------------------------------------------------------------------
-- Check user_id availability for logged-in user tests
-- Replace PROPERTY_ID with actual ID
-- ----------------------------------------------------------------------------

SELECT
  event_name,
  COUNT(*) as event_count,
  COUNT(DISTINCT user_pseudo_id) as distinct_pseudo_ids,
  COUNT(DISTINCT user_id) as distinct_user_ids
FROM `nabuminds.analytics_PROPERTY_ID.events_*`
WHERE _TABLE_SUFFIX = FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
  AND event_name IN ('login', 'my_account_click', 'sb_bet_placed')
GROUP BY event_name;
