-- PostgreSQL Seed Data for Patient Management System Dropdown Options
-- This script has been converted from MySQL syntax to be compatible with PostgreSQL.
-- The MySQL variable SET @seed_timestamp has been replaced with the literal timestamp string.

-- Define a consistent timestamp for all seed data (used directly in inserts)
-- Literal Timestamp value: '2024-01-01 08:00:00'

-- Seed Payment Methods
INSERT INTO payment_methods_rel (attr_payment_method_id, attr_created_at, attr_updated_at, attr_method_name, attr_method_description, attr_processing_fee_percentage, attr_requires_processor, attr_processor_name, attr_is_active) VALUES
('PMT0001', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Cash', 'Cash payment at the counter', 0.00, FALSE, '', TRUE),
('PMT0002', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Credit Card', 'Credit card payments (Visa, MasterCard, Amex)', 2.50, TRUE, 'Stripe', TRUE),
('PMT0003', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Debit Card', 'Debit card payments', 1.50, TRUE, 'Stripe', TRUE),
('PMT0004', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Insurance', 'Direct billing to insurance provider', 0.00, FALSE, '', TRUE),
('PMT0005', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Bank Transfer', 'Electronic bank transfers', 0.50, TRUE, 'Bank API', TRUE),
('PMT0006', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Mobile Payment', 'Mobile wallet payments (Apple Pay, Google Pay)', 1.00, TRUE, 'Mobile Processor', TRUE);

-- Seed Genders
INSERT INTO genders_rel (attr_gender_id, attr_created_at, attr_updated_at, attr_gender_name, attr_gender_code, attr_description, attr_is_active) VALUES
('GEN0001', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Male', 'MALE', 'Male gender identity', TRUE),
('GEN0002', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Female', 'FEMALE', 'Female gender identity', TRUE);

-- Seed Marital Statuses
INSERT INTO marital_statuses_rel (attr_marital_status_id, attr_created_at, attr_updated_at, attr_status_name, attr_status_code, attr_description, attr_is_active) VALUES
('MST0001', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Single', 'SINGLE', 'Never married', TRUE),
('MST0002', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Married', 'MARRIED', 'Currently married', TRUE),
('MST0003', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Divorced', 'DIVORCED', 'Legally divorced', TRUE),
('MST0004', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Widowed', 'WIDOWED', 'Spouse has passed away', TRUE),
('MST0005', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Separated', 'SEPARATED', 'Married but living separately', TRUE),
('MST0006', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Domestic Partnership', 'DOMESTIC_PARTNER', 'In a domestic partnership', TRUE);

-- Seed Blood Types
INSERT INTO blood_types_rel (attr_blood_type_id, attr_created_at, attr_updated_at, attr_blood_type_name, attr_blood_type_code, attr_description, attr_is_active) VALUES
('BLD0001', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'A+', 'A_POS', 'A Positive blood type', TRUE),
('BLD0002', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'A-', 'A_NEG', 'A Negative blood type', TRUE),
('BLD0003', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'B+', 'B_POS', 'B Positive blood type', TRUE),
('BLD0004', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'B-', 'B_NEG', 'B Negative blood type', TRUE),
('BLD0005', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'AB+', 'AB_POS', 'AB Positive blood type', TRUE),
('BLD0006', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'AB-', 'AB_NEG', 'AB Negative blood type', TRUE),
('BLD0007', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'O+', 'O_POS', 'O Positive blood type', TRUE),
('BLD0008', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'O-', 'O_NEG', 'O Negative blood type', TRUE),
('BLD0009', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Unknown', 'UNKNOWN', 'Blood type not known', TRUE);

-- Seed Appointment Types
INSERT INTO appointment_types_rel (attr_appointment_type_id, attr_created_at, attr_updated_at, attr_type_name, attr_type_code, attr_default_duration, attr_description, attr_color, attr_is_active) VALUES
('APT0001', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'General Checkup', 'CHECKUP', 30, 'Routine general health examination', '#3B82F6', TRUE),
('APT0002', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Consultation', 'CONSULTATION', 45, 'Medical consultation and advice', '#10B981', TRUE),
('APT0003', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Follow-up Visit', 'FOLLOWUP', 20, 'Follow-up appointment', '#F59E0B', TRUE),
('APT0004', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Emergency', 'EMERGENCY', 60, 'Emergency medical attention', '#EF4444', TRUE),
('APT0005', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Vaccination', 'VACCINATION', 15, 'Vaccine administration', '#8B5CF6', TRUE),
('APT0006', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Dental Checkup', 'DENTAL', 30, 'Dental examination and cleaning', '#06B6D4', TRUE),
('APT0007', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Surgery', 'SURGERY', 120, 'Surgical procedure', '#DC2626', TRUE),
('APT0008', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Lab Test', 'LAB_TEST', 15, 'Laboratory sample collection', '#84CC16', TRUE),
('APT0009', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Physical Therapy', 'PHYSICAL_THERAPY', 60, 'Physical therapy session', '#F97316', TRUE),
('APT0010', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Mental Health', 'MENTAL_HEALTH', 50, 'Mental health consultation', '#A855F7', TRUE);

-- Seed Departments
INSERT INTO departments_rel (attr_department_id, attr_created_at, attr_updated_at, attr_department_name, attr_department_code, attr_description, attr_contact_email, attr_contact_phone, attr_is_active) VALUES
('DEP0001', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'General Medicine', 'GEN_MED', 'General medical consultations and treatments', 'general@medifloat.com', '+1-555-1001', TRUE),
('DEP0002', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Cardiology', 'CARDIO', 'Heart and cardiovascular system care', 'cardio@medifloat.com', '+1-555-1002', TRUE),
('DEP0003', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Dermatology', 'DERMA', 'Skin conditions and treatments', 'derma@medifloat.com', '+1-555-1003', TRUE),
('DEP0004', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Pediatrics', 'PEDIATRICS', 'Child and adolescent healthcare', 'pediatrics@medifloat.com', '+1-555-1004', TRUE),
('DEP0005', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Orthopedics', 'ORTHO', 'Bone and joint treatments', 'ortho@medifloat.com', '+1-555-1005', TRUE),
('DEP0006', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Neurology', 'NEURO', 'Brain and nervous system disorders', 'neuro@medifloat.com', '+1-555-1006', TRUE),
('DEP0007', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Laboratory', 'LAB', 'Medical testing and analysis', 'lab@medifloat.com', '+1-555-1007', TRUE),
('DEP0008', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Radiology', 'RADIO', 'Medical imaging services', 'radio@medifloat.com', '+1-555-1008', TRUE),
('DEP0009', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Emergency', 'ER', 'Emergency medical services', 'emergency@medifloat.com', '+1-555-1009', TRUE),
('DEP0010', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Pharmacy', 'PHARMACY', 'Medication dispensing and management', 'pharmacy@medifloat.com', '+1-555-1010', TRUE);

-- Seed Staff Roles
INSERT INTO staff_roles_rel (attr_role_id, attr_created_at, attr_updated_at, attr_role_name, attr_role_code, attr_description, attr_permissions, attr_is_active) VALUES
('ROL0001', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Doctor', 'DOCTOR', 'Medical doctor with patient care responsibilities', '{"can_view_patients": true, "can_edit_records": true, "can_prescribe": true, "can_order_tests": true}', TRUE),
('ROL0002', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Nurse', 'NURSE', 'Registered nurse providing patient care', '{"can_view_patients": true, "can_edit_records": true, "can_administer_meds": true}', TRUE),
('ROL0003', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Receptionist', 'RECEPTIONIST', 'Front desk and administrative staff', '{"can_view_patients": true, "can_schedule_appointments": true}', TRUE),
('ROL0004', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Lab Technician', 'LAB_TECH', 'Laboratory testing and analysis specialist', '{"can_process_tests": true, "can_view_results": true}', TRUE),
('ROL0005', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Pharmacist', 'PHARMACIST', 'Medication management and dispensing', '{"can_dispense_meds": true, "can_view_prescriptions": true}', TRUE),
('ROL0006', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Administrator', 'ADMIN', 'System administrator with full access', '{"full_access": true}', TRUE),
('ROL0007', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Accountant', 'ACCOUNTANT', 'Financial and billing management', '{"can_view_billing": true, "can_process_payments": true}', TRUE),
('ROL0008', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Radiologist', 'RADIOLOGIST', 'Medical imaging specialist', '{"can_view_images": true, "can_interpret_results": true}', TRUE);

-- Seed Test Types
INSERT INTO test_types_rel (attr_test_type_id, attr_created_at, attr_updated_at, attr_test_type_name, attr_test_type_code, attr_category, attr_description, attr_sample_type, attr_turnaround_time, attr_is_active) VALUES
('TTY0001', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Complete Blood Count', 'CBC', 'HEMATOLOGY', 'Measures different components of blood', 'BLOOD', 24, TRUE),
('TTY0002', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Basic Metabolic Panel', 'BMP', 'CHEMISTRY', 'Measures glucose, calcium, electrolytes', 'BLOOD', 24, TRUE),
('TTY0003', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Lipid Panel', 'LIPID', 'CHEMISTRY', 'Cholesterol and triglycerides levels', 'BLOOD', 24, TRUE),
('TTY0004', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Thyroid Stimulating Hormone', 'TSH', 'ENDOCRINOLOGY', 'Thyroid function test', 'BLOOD', 48, TRUE),
('TTY0005', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Urinalysis', 'URINALYSIS', 'URINE', 'Complete urine examination', 'URINE', 12, TRUE),
('TTY0006', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'COVID-19 PCR', 'COVID_PCR', 'MICROBIOLOGY', 'COVID-19 detection test', 'NASAL_SWAB', 24, TRUE),
('TTY0007', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Hemoglobin A1C', 'HBA1C', 'DIABETES', 'Average blood sugar levels', 'BLOOD', 48, TRUE),
('TTY0008', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Liver Function Test', 'LFT', 'CHEMISTRY', 'Liver enzyme and protein levels', 'BLOOD', 24, TRUE),
('TTY0009', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'X-Ray Chest', 'XRAY_CHEST', 'RADIOLOGY', 'Chest imaging examination', 'NONE', 2, TRUE),
('TTY0010', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'MRI Brain', 'MRI_BRAIN', 'RADIOLOGY', 'Brain magnetic resonance imaging', 'NONE', 72, TRUE),
('TTY0011', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Culture and Sensitivity', 'CULTURE', 'MICROBIOLOGY', 'Bacterial culture with antibiotic sensitivity', 'VARIOUS', 72, TRUE),
('TTY0012', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Pregnancy Test', 'PREGNANCY', 'IMMUNOLOGY', 'Human chorionic gonadotropin test', 'URINE', 2, TRUE);

-- Seed Medication Routes
INSERT INTO medication_routes_rel (attr_route_id, attr_created_at, attr_updated_at, attr_route_name, attr_route_code, attr_description, attr_is_active) VALUES
('RTE0001', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Oral', 'ORAL', 'Taken by mouth (tablets, capsules, liquid)', TRUE),
('RTE0002', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Topical', 'TOPICAL', 'Applied to skin (creams, ointments)', TRUE),
('RTE0003', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Injection', 'INJECTION', 'Administered via injection (IV, IM, SC)', TRUE),
('RTE0004', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Inhalation', 'INHALATION', 'Breathed into lungs (inhalers, nebulizers)', TRUE),
('RTE0005', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Sublingual', 'SUBLINGUAL', 'Placed under the tongue', TRUE),
('RTE0006', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Rectal', 'RECTAL', 'Administered via rectum (suppositories)', TRUE),
('RTE0007', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Vaginal', 'VAGINAL', 'Administered vaginally (creams, suppositories)', TRUE),
('RTE0008', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Ophthalmic', 'OPHTHALMIC', 'Applied to eyes (drops, ointments)', TRUE),
('RTE0009', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Otic', 'OTIC', 'Applied to ears (drops)', TRUE),
('RTE0010', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'Nasal', 'NASAL', 'Administered through nose (sprays)', TRUE);

-- Seed System Settings
INSERT INTO system_settings_rel (attr_setting_id, attr_created_at, attr_updated_at, attr_setting_category, attr_setting_name, attr_setting_value, attr_setting_description, attr_data_type, attr_is_active) VALUES
('SET0001', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'APPOINTMENT', 'default_appointment_duration', '30', 'Default duration for appointments in minutes', 'INTEGER', TRUE),
('SET0002', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'APPOINTMENT', 'appointment_reminder_hours', '24', 'Hours before appointment to send reminder', 'INTEGER', TRUE),
('SET0003', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'BILLING', 'tax_rate', '8.5', 'Default tax rate percentage', 'DECIMAL', TRUE),
('SET0004', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'BILLING', 'currency', 'USD', 'Default currency for billing', 'STRING', TRUE),
('SET0005', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'NOTIFICATION', 'email_notifications', 'true', 'Enable email notifications', 'BOOLEAN', TRUE),
('SET0006', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'NOTIFICATION', 'sms_notifications', 'false', 'Enable SMS notifications', 'BOOLEAN', TRUE),
('SET0007', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'SECURITY', 'session_timeout', '60', 'Session timeout in minutes', 'INTEGER', TRUE),
('SET0008', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'SECURITY', 'password_min_length', '8', 'Minimum password length', 'INTEGER', TRUE),
('SET0009', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'GENERAL', 'clinic_name', 'MediFloat Clinic', 'Name of the medical clinic', 'STRING', TRUE),
('SET0010', '2024-01-01 08:00:00', '2024-01-01 08:00:00', 'GENERAL', 'clinic_address', '123 Healthcare Ave, Medical City', 'Clinic physical address', 'STRING', TRUE);
