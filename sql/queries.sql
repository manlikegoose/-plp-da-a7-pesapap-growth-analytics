
-- VALIDATION: What is the total number of users and the signup date range?
SELECT
    COUNT(*) AS total_rows,
    MIN(signup_date) AS first_date,
    MAX(signup_date) AS latest_date,
    SUM(CASE WHEN signup_date < '2026-01-15' THEN 1 ELSE 0 END)
        AS users_before_transaction_period
FROM users;

-- A: What is the total number of registered users?
SELECT
    COUNT(*) AS total_users
FROM users;

-- B: Which acquisition channel brings the most customers?
SELECT
    acquisition_channel,
    COUNT(user_id) AS total_users
FROM users
GROUP BY acquisition_channel
ORDER BY total_users DESC;

-- C: Which counties generate the highest total transaction revenue?

SELECT
    u.county,
    COUNT(t.txn_id) AS total_transactions,
    ROUND(SUM(t.amount), 2) AS total_revenue
FROM users AS u
JOIN transactions AS t
    ON u.user_id = t.user_id
GROUP BY u.county
ORDER BY total_revenue DESC;

-- D: Which PesaPap products generate the highest transaction revenue?

SELECT
    product,
    COUNT(txn_id) AS total_transactions,
    ROUND(SUM(amount), 2) AS total_revenue
FROM transactions
GROUP BY product
ORDER BY total_revenue DESC;

-- E: What is the average transaction value for each product?

SELECT
    product,
    ROUND(AVG(amount), 2) AS average_transaction_value,
    COUNT(txn_id) AS transaction_count
FROM transactions
GROUP BY product
ORDER BY average_transaction_value DESC;
-- F: How many registered users have never completed a transaction?

SELECT
    COUNT(*) AS users_without_transactions
FROM users AS u
LEFT JOIN transactions AS t
    ON u.user_id = t.user_id
WHERE t.user_id IS NULL;

-- G: How does monthly transaction revenue change compared with the previous month?

WITH monthly_revenue AS (
    SELECT
        strftime('%Y-%m', txn_date) AS month,
        SUM(amount) AS revenue
    FROM transactions
    GROUP BY strftime('%Y-%m', txn_date)
),

revenue_comparison AS (
    SELECT
        month,
        revenue,
        LAG(revenue) OVER (ORDER BY month) AS previous_month_revenue
    FROM monthly_revenue
)

SELECT
    month,
    ROUND(revenue, 2) AS current_revenue,
    ROUND(previous_month_revenue, 2) AS previous_revenue,
    ROUND(revenue - previous_month_revenue, 2) AS revenue_change,

    CASE
        WHEN previous_month_revenue IS NULL THEN 'First Month'
        WHEN revenue > previous_month_revenue THEN 'Growth'
        WHEN revenue < previous_month_revenue THEN 'Decline'
        ELSE 'No Change'
    END AS growth_status

FROM revenue_comparison
ORDER BY month;
-- H: How does the number of monthly active users change over time?

WITH monthly_active_users AS (
    SELECT
        strftime('%Y-%m', txn_date) AS month,
        COUNT(DISTINCT user_id) AS active_users
    FROM transactions
    GROUP BY strftime('%Y-%m', txn_date)
),

activity_comparison AS (
    SELECT
        month,
        active_users,
        LAG(active_users) OVER (ORDER BY month) AS previous_month_users
    FROM monthly_active_users
)

SELECT
    month,
    active_users,
    previous_month_users,

    active_users - previous_month_users AS user_change,

    CASE
        WHEN previous_month_users IS NULL THEN 'First Month'
        WHEN active_users > previous_month_users THEN 'Growth'
        WHEN active_users < previous_month_users THEN 'Decline'
        ELSE 'No Change'
    END AS activity_status

FROM activity_comparison
ORDER BY month;
