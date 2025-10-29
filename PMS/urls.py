from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import CustomLoginView

urlpatterns = [
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Authentication URLs
    # path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('staff/register/', views.staff_register, name='staff_register'),
    path('billing/invoice/<str:invoice_id>/', views.invoice_detail, name='invoice_detail'),
    
    # Password Reset URLs
    path('password-reset/', auth_views.PasswordResetView.as_view(
        template_name='password_reset.html'
    ), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(
        template_name='password_reset_done.html'
    ), name='password_reset_done'),
    path('password-reset-confirm/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='password_reset_confirm.html'
    ), name='password_reset_confirm'),
    path('password-reset-complete/', auth_views.PasswordResetCompleteView.as_view(
        template_name='password_reset_complete.html'
    ), name='password_reset_complete'),

    # Patients
    path('patients/', views.patients_list, name='patients_list'),
    path('patients/create/', views.patient_create, name='patient_create'),
    path('patients/update/<str:patient_id>/', views.patient_update, name='patient_update'),
    path('patients/delete/<str:patient_id>/', views.patient_delete, name='patient_delete'),
    
    # Appointments
    path('appointments/', views.appointments_list, name='appointments_list'),
    path('appointments/create/', views.appointment_create, name='appointment_create'),
    path('appointments/update/<str:appointment_id>/', views.appointment_update, name='appointment_update'),
    path('appointments/delete/<str:appointment_id>/', views.appointment_delete, name='appointment_delete'),
    
    # Medical Records
    path('medical-records/', views.medical_records_list, name='medical_records_list'),
    path('medical-records/create/', views.medical_record_create, name='medical_record_create'),
    path('medical-records/update/<str:record_id>/', views.medical_record_update, name='medical_record_update'),
    path('medical-records/delete/<str:record_id>/', views.medical_record_delete, name='medical_record_delete'),
    
    # Lab Tests
    path('lab-tests/', views.lab_tests_list, name='lab_tests_list'),
    path('lab-tests/create/', views.lab_test_create, name='lab_test_create'),
    path('lab-tests/update/<str:test_id>/', views.lab_test_update, name='lab_test_update'),
    path('lab-tests/delete/<str:test_id>/', views.lab_test_delete, name='lab_test_delete'),
    
    # Prescriptions
    path('prescriptions/', views.prescriptions_list, name='prescriptions_list'),
    path('prescriptions/create/', views.prescription_create, name='prescription_create'),
    path('prescriptions/update/<str:prescription_id>/', views.prescription_update, name='prescription_update'),
    path('prescriptions/delete/<str:prescription_id>/', views.prescription_delete, name='prescription_delete'),
    
    # Billing
    path('billing/', views.billing_list, name='billing_list'),
    path('billing/create/', views.billing_create, name='billing_create'),
    path('billing/update/<str:invoice_id>/', views.billing_update, name='billing_update'),
    path('billing/delete/<str:invoice_id>/', views.billing_delete, name='billing_delete'),

    path('billing/generate-invoice/<str:prescription_id>/', views.generate_invoice_from_prescription, name='generate_invoice_from_prescription'),
    path('billing/paynow-process/<str:invoice_id>/', views.process_paynow_payment, name='process_paynow_payment'),
    path('emergency/alert/', views.create_emergency_alert, name='create_emergency_alert'),
    path('emergency/alerts/', views.emergency_alerts_list, name='emergency_alerts_list'),
    path('emergency/acknowledge/<str:alert_id>/', views.acknowledge_emergency_alert, name='acknowledge_emergency_alert'),
    path('beds/', views.beds_list, name='beds_list'),
    path('beds/assign/', views.assign_bed, name='assign_bed'),
    path('admissions/', views.patient_admissions_list, name='patient_admissions_list'),
    path('admissions/discharge/<str:admission_id>/', views.discharge_patient, name='discharge_patient'),
    
    path('beds/', views.beds_list, name='beds_list'),
    path('beds/create/', views.bed_create, name='bed_create'),
    path('beds/update/<str:bed_id>/', views.bed_update, name='bed_update'),
    path('beds/delete/<str:bed_id>/', views.bed_delete, name='bed_delete'),
    path('beds/assign/', views.assign_bed, name='assign_bed'),
    
    # Admissions URLs
    path('admissions/', views.patient_admissions_list, name='patient_admissions_list'),
    path('admissions/discharge/<str:admission_id>/', views.discharge_patient, name='discharge_patient'),
    # Insurance
    path('insurance/', views.insurance_list, name='insurance_list'),
    path('insurance/create/', views.insurance_create, name='insurance_create'),
    path('insurance/update/<str:insurance_id>/', views.insurance_update, name='insurance_update'),
    path('insurance/delete/<str:insurance_id>/', views.insurance_delete, name='insurance_delete'),
    
    # Payments
    path('payments/', views.payments_list, name='payments_list'),
    path('payments/create/', views.payment_create, name='payment_create'),
    path('payments/<str:payment_id>/', views.payment_detail, name='payment_detail'),
    path('payments/<str:payment_id>/void/', views.payment_void, name='payment_void'),
    path('payments/<str:payment_id>/update/', views.payment_update, name='payment_update'),
    path('payments/<str:payment_id>/receipt/', views.payment_receipt, name='payment_receipt'),
    
    # Reports
    path('reports/', views.reports, name='reports'),
    path('reports/enhanced/', views.enhanced_reports, name='enhanced_reports'),
    path('reports/export/', views.export_report, name='export_report'),
    
    # Settings and Help (static pages)
    path('settings/', views.settings, name='settings'),
    path('settings/payment-methods/', views.payment_methods_list, name='payment_methods_list'),
    path('settings/system-settings/', views.system_settings_list, name='system_settings_list'),
    path('settings/genders/', views.genders_list, name='genders_list'),
    path('settings/marital-status/', views.marital_status_list, name='marital_status_list'),
    path('settings/blood-types/', views.blood_types_list, name='blood_types_list'),
    path('settings/appointment-types/', views.appointment_types_list, name='appointment_types_list'),
    path('settings/departments/', views.departments_list, name='departments_list'),
    path('settings/staff-roles/', views.staff_roles_list, name='staff_roles_list'),
    path('settings/test-types/', views.test_types_list, name='test_types_list'),
    path('settings/medication-routes/', views.medication_routes_list, name='medication_routes_list'),
    path('help/', views.help_page, name='help'),

    # System Settings URLs
    path('settings/payment-methods/', views.payment_methods_list, name='payment_methods_list'),
    path('settings/payment-methods/create/', views.payment_method_create, name='payment_method_create'),
    path('settings/payment-methods/update/<str:payment_method_id>/', views.payment_method_update, name='payment_method_update'),
    path('settings/payment-methods/delete/<str:payment_method_id>/', views.payment_method_delete, name='payment_method_delete'),

    path('settings/system-settings/', views.system_settings_list, name='system_settings_list'),
    path('settings/system-settings/create/', views.system_setting_create, name='system_setting_create'),
    path('settings/system-settings/update/<str:setting_id>/', views.system_setting_update, name='system_setting_update'),
    path('settings/system-settings/delete/<str:setting_id>/', views.system_setting_delete, name='system_setting_delete'),

    path('settings/genders/', views.genders_list, name='genders_list'),
    path('settings/genders/create/', views.gender_create, name='gender_create'),
    path('settings/genders/update/<str:gender_id>/', views.gender_update, name='gender_update'),
    path('settings/genders/delete/<str:gender_id>/', views.gender_delete, name='gender_delete'),

    path('settings/marital-status/', views.marital_status_list, name='marital_status_list'),
    path('settings/marital-status/create/', views.marital_status_create, name='marital_status_create'),
    path('settings/marital-status/update/<str:status_id>/', views.marital_status_update, name='marital_status_update'),
    path('settings/marital-status/delete/<str:status_id>/', views.marital_status_delete, name='marital_status_delete'),

    path('settings/blood-types/', views.blood_types_list, name='blood_types_list'),
    path('settings/blood-types/create/', views.blood_type_create, name='blood_type_create'),
    path('settings/blood-types/update/<str:blood_type_id>/', views.blood_type_update, name='blood_type_update'),
    path('settings/blood-types/delete/<str:blood_type_id>/', views.blood_type_delete, name='blood_type_delete'),

    path('settings/appointment-types/', views.appointment_types_list, name='appointment_types_list'),
    path('settings/appointment-types/create/', views.appointment_type_create, name='appointment_type_create'),
    path('settings/appointment-types/update/<str:appointment_type_id>/', views.appointment_type_update, name='appointment_type_update'),
    path('settings/appointment-types/delete/<str:appointment_type_id>/', views.appointment_type_delete, name='appointment_type_delete'),

    path('settings/departments/', views.departments_list, name='departments_list'),
    path('settings/departments/create/', views.department_create, name='department_create'),
    path('settings/departments/update/<str:department_id>/', views.department_update, name='department_update'),
    path('settings/departments/delete/<str:department_id>/', views.department_delete, name='department_delete'),

    path('settings/staff-roles/', views.staff_roles_list, name='staff_roles_list'),
    path('settings/staff-roles/create/', views.staff_role_create, name='staff_role_create'),
    path('settings/staff-roles/update/<str:role_id>/', views.staff_role_update, name='staff_role_update'),
    path('settings/staff-roles/delete/<str:role_id>/', views.staff_role_delete, name='staff_role_delete'),

    path('settings/test-types/', views.test_types_list, name='test_types_list'),
    path('settings/test-types/create/', views.test_type_create, name='test_type_create'),
    path('settings/test-types/update/<str:test_type_id>/', views.test_type_update, name='test_type_update'),
    path('settings/test-types/delete/<str:test_type_id>/', views.test_type_delete, name='test_type_delete'),

    path('settings/medication-routes/', views.medication_routes_list, name='medication_routes_list'),
    path('settings/medication-routes/create/', views.medication_route_create, name='medication_route_create'),
    path('settings/medication-routes/update/<str:route_id>/', views.medication_route_update, name='medication_route_update'),
    path('settings/medication-routes/delete/<str:route_id>/', views.medication_route_delete, name='medication_route_delete'),
]