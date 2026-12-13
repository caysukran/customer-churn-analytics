-- ============================================================================
-- Customer Churn & RFM Warehouse Analytics (PostgreSQL / ANSI SQL)
-- Author: Şükran Çay (@caysukran)
-- ============================================================================

WITH customer_metrics AS (
    SELECT
        c.customer_id,
        c.company_name,
        c.plan_tier,
        EXTRACT(DAY FROM (CURRENT_DATE - MAX(t.transaction_date)))::INT AS recency_days,
        COUNT(t.transaction_id) AS frequency_count,
        COALESCE(SUM(t.net_amount_try), 0) AS monetary_total,
        COALESCE(AVG(s.open_ticket_days), 0) AS avg_ticket_resolution_days
    FROM dim_customers c
    LEFT JOIN fact_transactions t ON t.customer_id = c.customer_id
        AND t.transaction_date >= CURRENT_DATE - INTERVAL '365 days'
    LEFT JOIN fact_support_tickets s ON s.customer_id = c.customer_id
    GROUP BY c.customer_id, c.company_name, c.plan_tier
),
rfm_scores AS (
    SELECT
        *,
        NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency_count ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary_total ASC) AS m_score
    FROM customer_metrics
)
SELECT
    customer_id,
    company_name,
    plan_tier,
    recency_days,
    frequency_count,
    ROUND(monetary_total, 2) AS annual_revenue_try,
    (r_score * 100 + f_score * 10 + m_score) AS rfm_code,
    CASE
        WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Champions'
        WHEN r_score <= 2 AND m_score >= 4 THEN 'High-Value At Risk (Urgent CRM)'
        WHEN r_score <= 2 AND f_score <= 2 THEN 'Hibernating / Churning'
        ELSE 'Core Active'
    END AS mis_segment
FROM rfm_scores
ORDER BY monetary_total DESC;
