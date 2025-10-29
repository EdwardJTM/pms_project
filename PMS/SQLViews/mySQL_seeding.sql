-- MySQL Seed Data for Patient Management System Dropdown Options
-- VERIFIED against Django Models: BaseModel fields (attr_created_at, attr_updated_at)
-- are explicitly included in all INSERT statements to prevent MariaDB strict mode errors.

-- Define a consistent timestamp for all seed data
SET @seed_timestamp = '2025-10-05 09:00:00';

-- Seed Payment Methods
INSERT INTO payment_methods_rel (attr_payment_method_id, attr_created_at, attr_updated_at, attr_method_name, attr_method_description, attr_processing_fee_percentage, attr_requires_processor, attr_processor_name, attr_is_active) VALUES
('PMT0001', @seed_timestamp, @seed_timestamp, 'Cash', 'Cash payment at the counter', 0.00, 0, '', 1),
('PMT0002', @seed_timestamp, @seed_timestamp, 'Credit Card', 'Credit card payments (Visa, MasterCard, Amex)', 2.50, 1, 'Stripe', 1),
('PMT0003', @seed_timestamp, @seed_timestamp, 'Debit Card', 'Debit card payments', 1.50, 1, 'Stripe', 1),
('PMT0004', @seed_timestamp, @seed_timestamp, 'Insurance', 'Direct billing to insurance provider', 0.00, 0, '', 1),
('PMT0005', @seed_timestamp, @seed_timestamp, 'Bank Transfer', 'Electronic bank transfers', 0.50, 1, 'Bank API', 1),
('PMT0006', @seed_timestamp, @seed_timestamp, 'Mobile Payment', 'Mobile wallet payments (Apple Pay, Google Pay)', 1.00, 1, 'Mobile Processor', 1);

-- Seed Genders
INSERT INTO genders_rel (attr_gender_id, attr_created_at, attr_updated_at, attr_gender_name, attr_gender_code, attr_description, attr_is_active) VALUES
('GEN0001', @seed_timestamp, @seed_timestamp, 'Male', 'MALE', 'Male gender identity', 1),
('GEN0002', @seed_timestamp, @seed_timestamp, 'Female', 'FEMALE', 'Female gender identity', 1);

-- Seed Marital Statuses
INSERT INTO marital_statuses_rel (attr_marital_status_id, attr_created_at, attr_updated_at, attr_status_name, attr_status_code, attr_description, attr_is_active) VALUES
('MST0001', @seed_timestamp, @seed_timestamp, 'Single', 'SINGLE', 'Never married', 1),
('MST0002', @seed_timestamp, @seed_timestamp, 'Married', 'MARRIED', 'Currently married', 1),
('MST0003', @seed_timestamp, @seed_timestamp, 'Divorced', 'DIVORCED', 'Legally divorced', 1),
('MST0004', @seed_timestamp, @seed_timestamp, 'Widowed', 'WIDOWED', 'Spouse has passed away', 1),
('MST0005', @seed_timestamp, @seed_timestamp, 'Separated', 'SEPARATED', 'Married but living separately', 1),
('MST0006', @seed_timestamp, @seed_timestamp, 'Domestic Partnership', 'DOMESTIC_PARTNER', 'In a domestic partnership', 1);

-- Seed Blood Types
INSERT INTO blood_types_rel (attr_blood_type_id, attr_created_at, attr_updated_at, attr_blood_type_name, attr_blood_type_code, attr_description, attr_is_active) VALUES
('BLD0001', @seed_timestamp, @seed_timestamp, 'A+', 'A_POS', 'A Positive blood type', 1),
('BLD0002', @seed_timestamp, @seed_timestamp, 'A-', 'A_NEG', 'A Negative blood type', 1),
('BLD0003', @seed_timestamp, @seed_timestamp, 'B+', 'B_POS', 'B Positive blood type', 1),
('BLD0004', @seed_timestamp, @seed_timestamp, 'B-', 'B_NEG', 'B Negative blood type', 1),
('BLD0005', @seed_timestamp, @seed_timestamp, 'AB+', 'AB_POS', 'AB Positive blood type', 1),
('BLD0006', @seed_timestamp, @seed_timestamp, 'AB-', 'AB_NEG', 'AB Negative blood type', 1),
('BLD0007', @seed_timestamp, @seed_timestamp, 'O+', 'O_POS', 'O Positive blood type', 1),
('BLD0008', @seed_timestamp, @seed_timestamp, 'O-', 'O_NEG', 'O Negative blood type', 1),
('BLD0009', @seed_timestamp, @seed_timestamp, 'Unknown', 'UNKNOWN', 'Blood type not known', 1);

-- Seed Appointment Types
INSERT INTO appointment_types_rel (attr_appointment_type_id, attr_created_at, attr_updated_at, attr_type_name, attr_type_code, attr_default_duration, attr_description, attr_color, attr_is_active) VALUES
('APT0001', @seed_timestamp, @seed_timestamp, 'General Checkup', 'CHECKUP', 30, 'Routine general health examination', '#3B82F6', 1),
('APT0002', @seed_timestamp, @seed_timestamp, 'Consultation', 'CONSULTATION', 45, 'Medical consultation and advice', '#10B981', 1),
('APT0003', @seed_timestamp, @seed_timestamp, 'Follow-up Visit', 'FOLLOWUP', 20, 'Follow-up appointment', '#F59E0B', 1),
('APT0004', @seed_timestamp, @seed_timestamp, 'Emergency', 'EMERGENCY', 60, 'Emergency medical attention', '#EF4444', 1),
('APT0005', @seed_timestamp, @seed_timestamp, 'Vaccination', 'VACCINATION', 15, 'Vaccine administration', '#8B5CF6', 1),
('APT0006', @seed_timestamp, @seed_timestamp, 'Dental Checkup', 'DENTAL', 30, 'Dental examination and cleaning', '#06B6D4', 1),
('APT0007', @seed_timestamp, @seed_timestamp, 'Surgery', 'SURGERY', 120, 'Surgical procedure', '#DC2626', 1),
('APT0008', @seed_timestamp, @seed_timestamp, 'Lab Test', 'LAB_TEST', 15, 'Laboratory sample collection', '#84CC16', 1),
('APT0009', @seed_timestamp, @seed_timestamp, 'Physical Therapy', 'PHYSICAL_THERAPY', 60, 'Physical therapy session', '#F97316', 1),
('APT0010', @seed_timestamp, @seed_timestamp, 'Mental Health', 'MENTAL_HEALTH', 50, 'Mental health consultation', '#A855F7', 1);

-- Seed Departments
INSERT INTO departments_rel (attr_department_id, attr_created_at, attr_updated_at, attr_department_name, attr_department_code, attr_description, attr_contact_email, attr_contact_phone, attr_is_active) VALUES
('DEP0001', @seed_timestamp, @seed_timestamp, 'General Medicine', 'GEN_MED', 'General medical consultations and treatments', 'general@medifloat.com', '+1-555-1001', 1),
('DEP0002', @seed_timestamp, @seed_timestamp, 'Cardiology', 'CARDIO', 'Heart and cardiovascular system care', 'cardio@medifloat.com', '+1-555-1002', 1),
('DEP0003', @seed_timestamp, @seed_timestamp, 'Dermatology', 'DERMA', 'Skin conditions and treatments', 'derma@medifloat.com', '+1-555-1003', 1),
('DEP0004', @seed_timestamp, @seed_timestamp, 'Pediatrics', 'PEDIATRICS', 'Child and adolescent healthcare', 'pediatrics@medifloat.com', '+1-555-1004', 1),
('DEP0005', @seed_timestamp, @seed_timestamp, 'Orthopedics', 'ORTHO', 'Bone and joint treatments', 'ortho@medifloat.com', '+1-555-1005', 1),
('DEP0006', @seed_timestamp, @seed_timestamp, 'Neurology', 'NEURO', 'Brain and nervous system disorders', 'neuro@medifloat.com', '+1-555-1006', 1),
('DEP0007', @seed_timestamp, @seed_timestamp, 'Laboratory', 'LAB', 'Medical testing and analysis', 'lab@medifloat.com', '+1-555-1007', 1),
('DEP0008', @seed_timestamp, @seed_timestamp, 'Radiology', 'RADIO', 'Medical imaging services', 'radio@medifloat.com', '+1-555-1008', 1),
('DEP0009', @seed_timestamp, @seed_timestamp, 'Emergency', 'ER', 'Emergency medical services', 'emergency@medifloat.com', '+1-555-1009', 1),
('DEP0010', @seed_timestamp, @seed_timestamp, 'Pharmacy', 'PHARMACY', 'Medication dispensing and management', 'pharmacy@medifloat.com', '+1-555-1010', 1);

-- Seed Staff Roles
INSERT INTO staff_roles_rel (attr_role_id, attr_created_at, attr_updated_at, attr_role_name, attr_role_code, attr_description, attr_permissions, attr_is_active) VALUES
('ROL0001', @seed_timestamp, @seed_timestamp, 'Doctor', 'DOCTOR', 'Medical doctor with patient care responsibilities', '{"can_view_patients": true, "can_edit_records": true, "can_prescribe": true, "can_order_tests": true}', 1),
('ROL0002', @seed_timestamp, @seed_timestamp, 'Nurse', 'NURSE', 'Registered nurse providing patient care', '{"can_view_patients": true, "can_edit_records": true, "can_administer_meds": true}', 1),
('ROL0003', @seed_timestamp, @seed_timestamp, 'Receptionist', 'RECEPTIONIST', 'Front desk and administrative staff', '{"can_view_patients": true, "can_schedule_appointments": true}', 1),
('ROL0004', @seed_timestamp, @seed_timestamp, 'Lab Technician', 'LAB_TECH', 'Laboratory testing and analysis specialist', '{"can_process_tests": true, "can_view_results": true}', 1),
('ROL0005', @seed_timestamp, @seed_timestamp, 'Pharmacist', 'PHARMACIST', 'Medication management and dispensing', '{"can_dispense_meds": true, "can_view_prescriptions": true}', 1),
('ROL0006', @seed_timestamp, @seed_timestamp, 'Administrator', 'ADMIN', 'System administrator with full access', '{"full_access": true}', 1),
('ROL0007', @seed_timestamp, @seed_timestamp, 'Accountant', 'ACCOUNTANT', 'Financial and billing management', '{"can_view_billing": true, "can_process_payments": true}', 1),
('ROL0008', @seed_timestamp, @seed_timestamp, 'Radiologist', 'RADIOLOGIST', 'Medical imaging specialist', '{"can_view_images": true, "can_interpret_results": true}', 1);

-- Seed Test Types
INSERT INTO test_types_rel (attr_test_type_id, attr_created_at, attr_updated_at, attr_test_type_name, attr_test_type_code, attr_category, attr_description, attr_sample_type, attr_turnaround_time, attr_is_active) VALUES
('TTY0001', @seed_timestamp, @seed_timestamp, 'Complete Blood Count', 'CBC', 'HEMATOLOGY', 'Measures different components of blood', 'BLOOD', 24, 1),
('TTY0002', @seed_timestamp, @seed_timestamp, 'Basic Metabolic Panel', 'BMP', 'CHEMISTRY', 'Measures glucose, calcium, electrolytes', 'BLOOD', 24, 1),
('TTY0003', @seed_timestamp, @seed_timestamp, 'Lipid Panel', 'LIPID', 'CHEMISTRY', 'Cholesterol and triglycerides levels', 'BLOOD', 24, 1),
('TTY0004', @seed_timestamp, @seed_timestamp, 'Thyroid Stimulating Hormone', 'TSH', 'ENDOCRINOLOGY', 'Thyroid function test', 'BLOOD', 48, 1),
('TTY0005', @seed_timestamp, @seed_timestamp, 'Urinalysis', 'URINALYSIS', 'URINE', 'Complete urine examination', 'URINE', 12, 1),
('TTY0006', @seed_timestamp, @seed_timestamp, 'COVID-19 PCR', 'COVID_PCR', 'MICROBIOLOGY', 'COVID-19 detection test', 'NASAL_SWAB', 24, 1),
('TTY0007', @seed_timestamp, @seed_timestamp, 'Hemoglobin A1C', 'HBA1C', 'DIABETES', 'Average blood sugar levels', 'BLOOD', 48, 1),
('TTY0008', @seed_timestamp, @seed_timestamp, 'Liver Function Test', 'LFT', 'CHEMISTRY', 'Liver enzyme and protein levels', 'BLOOD', 24, 1),
('TTY0009', @seed_timestamp, @seed_timestamp, 'X-Ray Chest', 'XRAY_CHEST', 'RADIOLOGY', 'Chest imaging examination', 'NONE', 2, 1),
('TTY0010', @seed_timestamp, @seed_timestamp, 'MRI Brain', 'MRI_BRAIN', 'RADIOLOGY', 'Brain magnetic resonance imaging', 'NONE', 72, 1),
('TTY0011', @seed_timestamp, @seed_timestamp, 'Culture and Sensitivity', 'CULTURE', 'MICROBIOLOGY', 'Bacterial culture with antibiotic sensitivity', 'VARIOUS', 72, 1),
('TTY0012', @seed_timestamp, @seed_timestamp, 'Pregnancy Test', 'PREGNANCY', 'IMMUNOLOGY', 'Human chorionic gonadotropin test', 'URINE', 2, 1);

-- Seed Medication Routes
INSERT INTO medication_routes_rel (attr_route_id, attr_created_at, attr_updated_at, attr_route_name, attr_route_code, attr_description, attr_is_active) VALUES
('RTE0001', @seed_timestamp, @seed_timestamp, 'Oral', 'ORAL', 'Taken by mouth (tablets, capsules, liquid)', 1),
('RTE0002', @seed_timestamp, @seed_timestamp, 'Topical', 'TOPICAL', 'Applied to skin (creams, ointments)', 1),
('RTE0003', @seed_timestamp, @seed_timestamp, 'Injection', 'INJECTION', 'Administered via injection (IV, IM, SC)', 1),
('RTE0004', @seed_timestamp, @seed_timestamp, 'Inhalation', 'INHALATION', 'Breathed into lungs (inhalers, nebulizers)', 1),
('RTE0005', @seed_timestamp, @seed_timestamp, 'Sublingual', 'SUBLINGUAL', 'Placed under the tongue', 1),
('RTE0006', @seed_timestamp, @seed_timestamp, 'Rectal', 'RECTAL', 'Administered via rectum (suppositories)', 1),
('RTE0007', @seed_timestamp, @seed_timestamp, 'Vaginal', 'VAGINAL', 'Administered vaginally (creams, suppositories)', 1),
('RTE0008', @seed_timestamp, @seed_timestamp, 'Ophthalmic', 'OPHTHALMIC', 'Applied to eyes (drops, ointments)', 1),
('RTE0009', @seed_timestamp, @seed_timestamp, 'Otic', 'OTIC', 'Applied to ears (drops)', 1),
('RTE0010', @seed_timestamp, @seed_timestamp, 'Nasal', 'NASAL', 'Administered through nose (sprays)', 1);

-- Seed System Settings
INSERT INTO system_settings_rel (attr_setting_id, attr_created_at, attr_updated_at, attr_setting_category, attr_setting_name, attr_setting_value, attr_setting_description, attr_data_type, attr_is_active) VALUES
('SET0001', @seed_timestamp, @seed_timestamp, 'APPOINTMENT', 'default_appointment_duration', '30', 'Default duration for appointments in minutes', 'INTEGER', 1),
('SET0002', @seed_timestamp, @seed_timestamp, 'APPOINTMENT', 'appointment_reminder_hours', '24', 'Hours before appointment to send reminder', 'INTEGER', 1),
('SET0003', @seed_timestamp, @seed_timestamp, 'BILLING', 'tax_rate', '8.5', 'Default tax rate percentage', 'DECIMAL', 1),
('SET0004', @seed_timestamp, @seed_timestamp, 'BILLING', 'currency', 'USD', 'Default currency for billing', 'STRING', 1),
('SET0005', @seed_timestamp, @seed_timestamp, 'NOTIFICATION', 'email_notifications', 'true', 'Enable email notifications', 'BOOLEAN', 1),
('SET0006', @seed_timestamp, @seed_timestamp, 'NOTIFICATION', 'sms_notifications', 'false', 'Enable SMS notifications', 'BOOLEAN', 1),
('SET0007', @seed_timestamp, @seed_timestamp, 'SECURITY', 'session_timeout', '60', 'Session timeout in minutes', 'INTEGER', 1),
('SET0008', @seed_timestamp, @seed_timestamp, 'SECURITY', 'password_min_length', '8', 'Minimum password length', 'INTEGER', 1),
('SET0009', @seed_timestamp, @seed_timestamp, 'GENERAL', 'clinic_name', 'MediFloat Clinic', 'Name of the medical clinic', 'STRING', 1),
('SET0010', @seed_timestamp, @seed_timestamp, 'GENERAL', 'clinic_address', '123 Healthcare Ave, Medical City', 'Clinic physical address', 'STRING', 1);

-- First, create the User records
INSERT INTO auth_user (
    password, 
    is_superuser, 
    username, 
    first_name, 
    last_name, 
    email, 
    is_staff, 
    is_active, 
    date_joined
) VALUES
-- Doctor 1
('pbkdf2_sha256$600000$abc123$hashedpassword1', 0, 'sarah.johnson', 'Sarah', 'Johnson', 'sarah.johnson@stannes.com', 1, 1, @seed_timestamp),
-- Doctor 2
('pbkdf2_sha256$600000$abc124$hashedpassword2', 0, 'david.chen', 'David', 'Chen', 'david.chen@stannes.com', 1, 1, @seed_timestamp),
-- Nurse 1
('pbkdf2_sha256$600000$abc125$hashedpassword3', 0, 'grace.moyo', 'Grace', 'Moyo', 'grace.moyo@stannes.com', 1, 1, @seed_timestamp),
-- Receptionist
('pbkdf2_sha256$600000$abc126$hashedpassword4', 0, 'tendai.maphosa', 'Tendai', 'Maphosa', 'tendai.maphosa@stannes.com', 1, 1, @seed_timestamp),
-- Lab Technician
('pbkdf2_sha256$600000$abc127$hashedpassword5', 0, 'lisa.vandermerwe', 'Lisa', 'Van der Merwe', 'lisa.vandermerwe@stannes.com', 1, 1, @seed_timestamp),
-- Pharmacist
('pbkdf2_sha256$600000$abc128$hashedpassword6', 0, 'james.taylor', 'James', 'Taylor', 'james.taylor@stannes.com', 1, 1, @seed_timestamp),
-- Administrator
('pbkdf2_sha256$600000$abc129$hashedpassword7', 0, 'patricia.ndlovu', 'Patricia', 'Ndlovu', 'patricia.ndlovu@stannes.com', 1, 1, @seed_timestamp),
-- Accountant
('pbkdf2_sha256$600000$abc130$hashedpassword8', 0, 'robert.smith', 'Robert', 'Smith', 'robert.smith@stannes.com', 1, 1, @seed_timestamp),
-- Radiologist
('pbkdf2_sha256$600000$abc131$hashedpassword9', 0, 'michael.brown', 'Michael', 'Brown', 'michael.brown@stannes.com', 1, 1, @seed_timestamp),
-- Nurse 2
('pbkdf2_sha256$600000$abc132$hashedpassword10', 0, 'faith.chikowore', 'Faith', 'Chikowore', 'faith.chikowore@stannes.com', 1, 1, @seed_timestamp);