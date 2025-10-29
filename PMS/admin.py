from django.contrib import admin
from .models import *

# Configuration models
@admin.register(SystemSetting)
class SystemSettingAdmin(admin.ModelAdmin):
    list_display = ['attr_setting_id', 'attr_setting_category', 'attr_setting_name', 'attr_data_type']
    list_filter = ['attr_setting_category', 'attr_data_type']
    search_fields = ['attr_setting_name', 'attr_setting_category']

@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ['attr_payment_method_id', 'attr_method_name', 'attr_is_active', 'attr_processing_fee_percentage']
    list_filter = ['attr_is_active']
    search_fields = ['attr_method_name']

@admin.register(Gender)
class GenderAdmin(admin.ModelAdmin):
    list_display = ['attr_gender_id', 'attr_gender_name', 'attr_gender_code', 'attr_is_active']
    list_filter = ['attr_is_active']
    search_fields = ['attr_gender_name']

@admin.register(MaritalStatus)
class MaritalStatusAdmin(admin.ModelAdmin):
    list_display = ['attr_marital_status_id', 'attr_status_name', 'attr_status_code', 'attr_is_active']
    list_filter = ['attr_is_active']
    search_fields = ['attr_status_name']

@admin.register(BloodType)
class BloodTypeAdmin(admin.ModelAdmin):
    list_display = ['attr_blood_type_id', 'attr_blood_type_name', 'attr_blood_type_code', 'attr_is_active']
    list_filter = ['attr_is_active']
    search_fields = ['attr_blood_type_name']

@admin.register(AppointmentType)
class AppointmentTypeAdmin(admin.ModelAdmin):
    list_display = ['attr_appointment_type_id', 'attr_type_name', 'attr_type_code', 'attr_default_duration', 'attr_is_active']
    list_filter = ['attr_is_active']
    search_fields = ['attr_type_name']

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['attr_department_id', 'attr_department_name', 'attr_department_code', 'attr_head_of_department', 'attr_is_active']
    list_filter = ['attr_is_active']
    search_fields = ['attr_department_name']

@admin.register(StaffRole)
class StaffRoleAdmin(admin.ModelAdmin):
    list_display = ['attr_role_id', 'attr_role_name', 'attr_role_code', 'attr_is_active']
    list_filter = ['attr_is_active']
    search_fields = ['attr_role_name']

@admin.register(TestType)
class TestTypeAdmin(admin.ModelAdmin):
    list_display = ['attr_test_type_id', 'attr_test_type_name', 'attr_test_type_code', 'attr_category', 'attr_turnaround_time', 'attr_is_active']
    list_filter = ['attr_category', 'attr_is_active']
    search_fields = ['attr_test_type_name']

@admin.register(MedicationRoute)
class MedicationRouteAdmin(admin.ModelAdmin):
    list_display = ['attr_route_id', 'attr_route_name', 'attr_route_code', 'attr_is_active']
    list_filter = ['attr_is_active']
    search_fields = ['attr_route_name']

# Main models
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['attr_patient_id', 'attr_first_name', 'attr_last_name', 'attr_email', 'attr_phone_primary', 'attr_is_active']
    list_filter = ['attr_gender', 'attr_is_active', 'attr_created_at']
    search_fields = ['attr_first_name', 'attr_last_name', 'attr_email', 'attr_patient_id']
    readonly_fields = ['attr_patient_id', 'attr_created_at', 'attr_updated_at']

@admin.register(Insurance)
class InsuranceAdmin(admin.ModelAdmin):
    list_display = ['attr_insurance_id', 'attr_patient', 'attr_insurance_provider', 'attr_is_primary', 'attr_effective_date']
    list_filter = ['attr_is_primary']
    search_fields = ['attr_insurance_provider', 'attr_insurance_id_number']

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ['attr_staff_id', 'attr_first_name', 'attr_last_name', 'attr_role', 'attr_department', 'attr_is_active']
    list_filter = ['attr_role', 'attr_department']
    search_fields = ['attr_first_name', 'attr_last_name', 'attr_email']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['attr_appointment_id', 'attr_patient', 'attr_doctor', 'attr_appointment_date', 'attr_appointment_time', 'attr_status']
    list_filter = ['attr_status', 'attr_appointment_type', 'attr_appointment_date']
    search_fields = ['attr_patient__attr_first_name', 'attr_patient__attr_last_name']

@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ['attr_record_id', 'attr_patient', 'attr_doctor', 'attr_created_at']
    list_filter = ['attr_created_at']
    search_fields = ['attr_patient__attr_first_name', 'attr_patient__attr_last_name']

@admin.register(LabTest)
class LabTestAdmin(admin.ModelAdmin):
    list_display = ['attr_labtest_id', 'attr_patient', 'attr_test_name', 'attr_status', 'attr_order_date']
    list_filter = ['attr_status', 'attr_test_type']
    search_fields = ['attr_test_name', 'attr_patient__attr_first_name']

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ['attr_prescription_id', 'attr_patient', 'attr_medication_name', 'attr_status', 'attr_start_date']
    list_filter = ['attr_status', 'attr_route']
    search_fields = ['attr_medication_name', 'attr_patient__attr_first_name']

@admin.register(Billing)
class BillingAdmin(admin.ModelAdmin):
    list_display = ['attr_invoice_id', 'attr_patient', 'attr_total_amount', 'attr_final_amount', 'attr_payment_status']
    list_filter = ['attr_payment_status', 'attr_billing_date']
    search_fields = ['attr_invoice_id', 'attr_patient__attr_first_name']

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['attr_payment_id', 'attr_patient', 'attr_payment_amount', 'attr_payment_method', 'attr_payment_date']
    list_filter = ['attr_payment_method', 'attr_payment_date']
    search_fields = ['attr_payment_id', 'attr_patient__attr_first_name']