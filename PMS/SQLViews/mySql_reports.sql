-- Monthly Patient Growth View
CREATE VIEW vw_monthly_patient_growth AS
SELECT 
    DATE_FORMAT(attr_created_at, '%Y-%m') as month_year,
    COUNT(*) as new_patients,
    (SELECT COUNT(*) FROM patients_rel p2 
     WHERE DATE_FORMAT(p2.attr_created_at, '%Y-%m') <= month_year 
     AND p2.attr_is_active = 1) as total_patients
FROM patients_rel 
WHERE attr_is_active = 1
GROUP BY DATE_FORMAT(attr_created_at, '%Y-%m')
ORDER BY month_year;

-- Appointment Statistics View
CREATE VIEW vw_appointment_statistics AS
SELECT 
    attr_status,
    COUNT(*) as appointment_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM appointments_rel), 2) as percentage
FROM appointments_rel
GROUP BY attr_status;

-- Revenue Analysis View
CREATE VIEW vw_revenue_analysis AS
SELECT 
    DATE_FORMAT(attr_billing_date, '%Y-%m') as month_year,
    COUNT(*) as total_invoices,
    SUM(attr_total_amount) as total_amount,
    SUM(attr_final_amount) as final_amount,
    SUM(attr_insurance_covered) as insurance_covered,
    SUM(attr_patient_responsibility) as patient_responsibility
FROM billing_rel
GROUP BY DATE_FORMAT(attr_billing_date, '%Y-%m')
ORDER BY month_year DESC;

-- Patient Demographics View
CREATE VIEW vw_patient_demographics AS
SELECT 
    g.attr_gender_name,
    COUNT(*) as patient_count,
    FLOOR(DATEDIFF(CURDATE(), p.attr_date_of_birth) / 365.25) as age,
    CASE 
        WHEN FLOOR(DATEDIFF(CURDATE(), p.attr_date_of_birth) / 365.25) < 18 THEN 'Child'
        WHEN FLOOR(DATEDIFF(CURDATE(), p.attr_date_of_birth) / 365.25) BETWEEN 18 AND 35 THEN 'Young Adult'
        WHEN FLOOR(DATEDIFF(CURDATE(), p.attr_date_of_birth) / 365.25) BETWEEN 36 AND 55 THEN 'Adult'
        ELSE 'Senior'
    END as age_group
FROM patients_rel p
JOIN genders_rel g ON p.attr_gender_id = g.attr_gender_id
WHERE p.attr_is_active = 1
GROUP BY g.attr_gender_name, age_group
ORDER BY g.attr_gender_name, age_group;