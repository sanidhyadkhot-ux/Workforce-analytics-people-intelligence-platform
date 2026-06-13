SELECT move_type, COUNT(*) AS moves FROM gold.fact_internal_mobility GROUP BY move_type;
