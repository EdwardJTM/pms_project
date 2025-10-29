from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
import uuid

class BaseModel(models.Model):
    """Abstract base model with common fields"""
    attr_created_at = models.DateTimeField(auto_now_add=True)
    attr_updated_at = models.DateTimeField(auto_now=True)
    attr_is_active = models.BooleanField(default=True)
    
    class Meta:
        abstract = True

class SystemSetting(BaseModel):
    """User-configurable system settings"""
    SETTING_ID_PREFIX = 'SET'
    
    attr_setting_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_setting_category = models.CharField(max_length=50)
    attr_setting_name = models.CharField(max_length=100)
    attr_setting_value = models.TextField()
    attr_setting_description = models.TextField(blank=True)
    attr_data_type = models.CharField(max_length=20, choices=[
        ('STRING', 'String'),
        ('INTEGER', 'Integer'),
        ('BOOLEAN', 'Boolean'),
        ('JSON', 'JSON'),
        ('LIST', 'List')
    ], default='STRING')
    
    class Meta:
        db_table = 'system_settings_rel'
        ordering = ['attr_setting_category', 'attr_setting_name']
        verbose_name = 'System Setting'
        verbose_name_plural = 'System Settings'
    
    def save(self, *args, **kwargs):
        if not self.attr_setting_id:
            last_setting = SystemSetting.objects.filter(
                attr_setting_id__startswith=self.SETTING_ID_PREFIX
            ).order_by('attr_setting_id').last()
            
            if last_setting:
                last_number = int(last_setting.attr_setting_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_setting_id = f"{self.SETTING_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_setting_category} - {self.attr_setting_name}"

class PaymentMethod(BaseModel):
    """User-configurable payment methods"""
    PAYMENT_METHOD_ID_PREFIX = 'PMT'
    
    attr_payment_method_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_method_name = models.CharField(max_length=50)
    attr_method_description = models.TextField(blank=True)
    attr_is_active = models.BooleanField(default=True)
    attr_processing_fee_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    attr_requires_processor = models.BooleanField(default=False)
    attr_processor_name = models.CharField(max_length=100, blank=True)
    
    class Meta:
        db_table = 'payment_methods_rel'
        ordering = ['attr_method_name']
        verbose_name = 'Payment Method'
        verbose_name_plural = 'Payment Methods'
    
    def save(self, *args, **kwargs):
        if not self.attr_payment_method_id:
            last_method = PaymentMethod.objects.filter(
                attr_payment_method_id__startswith=self.PAYMENT_METHOD_ID_PREFIX
            ).order_by('attr_payment_method_id').last()
            
            if last_method:
                last_number = int(last_method.attr_payment_method_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_payment_method_id = f"{self.PAYMENT_METHOD_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.attr_method_name

class Gender(BaseModel):
    """User-configurable gender options"""
    GENDER_ID_PREFIX = 'GEN'
    
    attr_gender_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_gender_name = models.CharField(max_length=50)
    attr_gender_code = models.CharField(max_length=10, unique=True)
    attr_description = models.TextField(blank=True)
    attr_is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'genders_rel'
        ordering = ['attr_gender_name']
        verbose_name = 'Gender'
        verbose_name_plural = 'Genders'
    
    def save(self, *args, **kwargs):
        if not self.attr_gender_id:
            last_gender = Gender.objects.filter(
                attr_gender_id__startswith=self.GENDER_ID_PREFIX
            ).order_by('attr_gender_id').last()
            
            if last_gender:
                last_number = int(last_gender.attr_gender_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_gender_id = f"{self.GENDER_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.attr_gender_name

class MaritalStatus(BaseModel):
    """User-configurable marital status options"""
    MARITAL_STATUS_ID_PREFIX = 'MST'
    
    attr_marital_status_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_status_name = models.CharField(max_length=50)
    attr_status_code = models.CharField(max_length=20, unique=True)
    attr_description = models.TextField(blank=True)
    attr_is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'marital_statuses_rel'
        ordering = ['attr_status_name']
        verbose_name = 'Marital Status'
        verbose_name_plural = 'Marital Statuses'
    
    def save(self, *args, **kwargs):
        if not self.attr_marital_status_id:
            last_status = MaritalStatus.objects.filter(
                attr_marital_status_id__startswith=self.MARITAL_STATUS_ID_PREFIX
            ).order_by('attr_marital_status_id').last()
            
            if last_status:
                last_number = int(last_status.attr_marital_status_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_marital_status_id = f"{self.MARITAL_STATUS_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.attr_status_name

class BloodType(BaseModel):
    """User-configurable blood type options"""
    BLOOD_TYPE_ID_PREFIX = 'BLD'
    
    attr_blood_type_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_blood_type_name = models.CharField(max_length=10)
    attr_blood_type_code = models.CharField(max_length=10, unique=True)
    attr_description = models.TextField(blank=True)
    attr_is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'blood_types_rel'
        ordering = ['attr_blood_type_name']
        verbose_name = 'Blood Type'
        verbose_name_plural = 'Blood Types'
    
    def save(self, *args, **kwargs):
        if not self.attr_blood_type_id:
            last_blood_type = BloodType.objects.filter(
                attr_blood_type_id__startswith=self.BLOOD_TYPE_ID_PREFIX
            ).order_by('attr_blood_type_id').last()
            
            if last_blood_type:
                last_number = int(last_blood_type.attr_blood_type_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_blood_type_id = f"{self.BLOOD_TYPE_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.attr_blood_type_name

class AppointmentType(BaseModel):
    """User-configurable appointment types"""
    APPOINTMENT_TYPE_ID_PREFIX = 'APT'
    
    attr_appointment_type_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_type_name = models.CharField(max_length=100)
    attr_type_code = models.CharField(max_length=50, unique=True)
    attr_default_duration = models.IntegerField(default=30, help_text="Default duration in minutes")
    attr_description = models.TextField(blank=True)
    attr_color = models.CharField(max_length=7, default='#3B82F6', help_text="Hex color code for calendar")
    attr_is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'appointment_types_rel'
        ordering = ['attr_type_name']
        verbose_name = 'Appointment Type'
        verbose_name_plural = 'Appointment Types'
    
    def save(self, *args, **kwargs):
        if not self.attr_appointment_type_id:
            last_type = AppointmentType.objects.filter(
                attr_appointment_type_id__startswith=self.APPOINTMENT_TYPE_ID_PREFIX
            ).order_by('attr_appointment_type_id').last()
            
            if last_type:
                last_number = int(last_type.attr_appointment_type_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_appointment_type_id = f"{self.APPOINTMENT_TYPE_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.attr_type_name

class Department(BaseModel):
    """User-configurable departments"""
    DEPARTMENT_ID_PREFIX = 'DEP'
    
    attr_department_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_department_name = models.CharField(max_length=100)
    attr_department_code = models.CharField(max_length=20, unique=True)
    attr_description = models.TextField(blank=True)
    attr_head_of_department = models.ForeignKey('Staff', on_delete=models.SET_NULL, null=True, blank=True)
    attr_contact_email = models.EmailField(blank=True)
    attr_contact_phone = models.CharField(max_length=15, blank=True)
    attr_is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'departments_rel'
        ordering = ['attr_department_name']
        verbose_name = 'Department'
        verbose_name_plural = 'Departments'
    
    def save(self, *args, **kwargs):
        if not self.attr_department_id:
            last_dept = Department.objects.filter(
                attr_department_id__startswith=self.DEPARTMENT_ID_PREFIX
            ).order_by('attr_department_id').last()
            
            if last_dept:
                last_number = int(last_dept.attr_department_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_department_id = f"{self.DEPARTMENT_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.attr_department_name

class StaffRole(BaseModel):
    """User-configurable staff roles"""
    ROLE_ID_PREFIX = 'ROL'
    
    attr_role_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_role_name = models.CharField(max_length=100)
    attr_role_code = models.CharField(max_length=50, unique=True)
    attr_description = models.TextField(blank=True)
    attr_permissions = models.JSONField(default=dict, blank=True)
    attr_is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'staff_roles_rel'
        ordering = ['attr_role_name']
        verbose_name = 'Staff Role'
        verbose_name_plural = 'Staff Roles'
    
    def save(self, *args, **kwargs):
        if not self.attr_role_id:
            last_role = StaffRole.objects.filter(
                attr_role_id__startswith=self.ROLE_ID_PREFIX
            ).order_by('attr_role_id').last()
            
            if last_role:
                last_number = int(last_role.attr_role_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_role_id = f"{self.ROLE_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.attr_role_name

class TestType(BaseModel):
    """User-configurable lab test types"""
    TEST_TYPE_ID_PREFIX = 'TTY'
    
    attr_test_type_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_test_type_name = models.CharField(max_length=100)
    attr_test_type_code = models.CharField(max_length=50, unique=True)
    attr_category = models.CharField(max_length=50)
    attr_description = models.TextField(blank=True)
    attr_sample_type = models.CharField(max_length=50, blank=True)
    attr_turnaround_time = models.IntegerField(help_text="Turnaround time in hours")
    attr_is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'test_types_rel'
        ordering = ['attr_category', 'attr_test_type_name']
        verbose_name = 'Test Type'
        verbose_name_plural = 'Test Types'
    
    def save(self, *args, **kwargs):
        if not self.attr_test_type_id:
            last_test_type = TestType.objects.filter(
                attr_test_type_id__startswith=self.TEST_TYPE_ID_PREFIX
            ).order_by('attr_test_type_id').last()
            
            if last_test_type:
                last_number = int(last_test_type.attr_test_type_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_test_type_id = f"{self.TEST_TYPE_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.attr_test_type_name

class MedicationRoute(BaseModel):
    """User-configurable medication administration routes"""
    ROUTE_ID_PREFIX = 'RTE'
    
    attr_route_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_route_name = models.CharField(max_length=50)
    attr_route_code = models.CharField(max_length=20, unique=True)
    attr_description = models.TextField(blank=True)
    attr_is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'medication_routes_rel'
        ordering = ['attr_route_name']
        verbose_name = 'Medication Route'
        verbose_name_plural = 'Medication Routes'
    
    def save(self, *args, **kwargs):
        if not self.attr_route_id:
            last_route = MedicationRoute.objects.filter(
                attr_route_id__startswith=self.ROUTE_ID_PREFIX
            ).order_by('attr_route_id').last()
            
            if last_route:
                last_number = int(last_route.attr_route_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_route_id = f"{self.ROUTE_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.attr_route_name

# The main models

class Patient(BaseModel):
    """Patient model with demographic and contact information"""
    PATIENT_ID_PREFIX = 'PAT'
    
    attr_patient_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    
    # Personal Information
    attr_first_name = models.CharField(max_length=50)
    attr_last_name = models.CharField(max_length=50)
    attr_date_of_birth = models.DateField()
    attr_gender = models.ForeignKey(Gender, on_delete=models.PROTECT)
    attr_marital_status = models.ForeignKey(MaritalStatus, on_delete=models.PROTECT, null=True, blank=True)
    
    # Contact Information
    attr_email = models.EmailField(unique=True)
    attr_phone_primary = models.CharField(max_length=15)
    attr_address_line1 = models.CharField(max_length=100)
    attr_city = models.CharField(max_length=50)
    attr_country = models.CharField(max_length=50, default='Zimbabwe')
    
    # Emergency Contact
    attr_emergency_contact_name = models.CharField(max_length=100)
    attr_emergency_contact_phone = models.CharField(max_length=15)
    attr_emergency_contact_relationship = models.CharField(max_length=50)
    
    # Medical Information
    attr_blood_type = models.ForeignKey(BloodType, on_delete=models.PROTECT, null=True, blank=True)
    attr_allergies = models.TextField(blank=True)
    attr_chronic_conditions = models.TextField(blank=True)
    attr_current_medications = models.TextField(blank=True)
    
    # Additional Details
    attr_occupation = models.CharField(max_length=100, blank=True)
    attr_employer = models.CharField(max_length=100, blank=True)
    attr_preferred_language = models.CharField(max_length=50, default='English')
    
    class Meta:
        db_table = 'patients_rel'
        ordering = ['attr_last_name', 'attr_first_name']
    
    def save(self, *args, **kwargs):
        if not self.attr_patient_id:
            last_patient = Patient.objects.filter(
                attr_patient_id__startswith=self.PATIENT_ID_PREFIX
            ).order_by('attr_patient_id').last()
            
            if last_patient:
                last_number = int(last_patient.attr_patient_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_patient_id = f"{self.PATIENT_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_patient_id} - {self.attr_first_name} {self.attr_last_name}"

class Insurance(BaseModel):
    """Insurance information for patients"""
    INSURANCE_ID_PREFIX = 'INS'
    
    attr_insurance_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='insurances')
    
    # Insurance Details
    attr_insurance_provider = models.CharField(max_length=100)
    attr_insurance_plan_name = models.CharField(max_length=100)
    attr_insurance_id_number = models.CharField(max_length=50)
    attr_group_number = models.CharField(max_length=50, blank=True)
    
    # Coverage Details
    attr_coverage_type = models.CharField(max_length=100)
    attr_is_primary = models.BooleanField(default=True)
    attr_effective_date = models.DateField()
    attr_expiration_date = models.DateField(null=True, blank=True)
    
    # Contact Information
    attr_provider_phone = models.CharField(max_length=15)
    attr_provider_address = models.TextField(blank=True)
    
    class Meta:
        db_table = 'insurances_rel'
        ordering = ['attr_patient', '-attr_is_primary']
    
    def save(self, *args, **kwargs):
        if not self.attr_insurance_id:
            last_insurance = Insurance.objects.filter(
                attr_insurance_id__startswith=self.INSURANCE_ID_PREFIX
            ).order_by('attr_insurance_id').last()
            
            if last_insurance:
                last_number = int(last_insurance.attr_insurance_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_insurance_id = f"{self.INSURANCE_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_insurance_id} - {self.attr_insurance_provider}"

class Staff(BaseModel):
    """Medical and administrative staff"""
    STAFF_ID_PREFIX = 'STA'
    
    attr_staff_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # Professional Information
    attr_first_name = models.CharField(max_length=50)
    attr_last_name = models.CharField(max_length=50)
    attr_role = models.ForeignKey(StaffRole, on_delete=models.PROTECT)
    attr_specialization = models.CharField(max_length=100, blank=True)
    attr_license_number = models.CharField(max_length=50, blank=True)
    attr_department = models.ForeignKey(Department, on_delete=models.PROTECT)
    
    # Contact Information
    attr_email = models.EmailField(unique=True)
    attr_phone = models.CharField(max_length=15)
    attr_office_location = models.CharField(max_length=50, blank=True)
    
    # Availability
    attr_work_schedule = models.JSONField(default=dict, blank=True)
    
    class Meta:
        db_table = 'staff_rel'
        ordering = ['attr_role', 'attr_last_name']
    
    def save(self, *args, **kwargs):
        if not self.attr_staff_id:
            last_staff = Staff.objects.filter(
                attr_staff_id__startswith=self.STAFF_ID_PREFIX
            ).order_by('attr_staff_id').last()
            
            if last_staff:
                last_number = int(last_staff.attr_staff_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_staff_id = f"{self.STAFF_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_staff_id} - {self.attr_first_name} {self.attr_last_name}"

class Appointment(BaseModel):
    """Appointment scheduling system"""
    APPOINTMENT_ID_PREFIX = 'APP'
    
    attr_appointment_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    attr_doctor = models.ForeignKey(Staff, on_delete=models.CASCADE, limit_choices_to={'attr_role__attr_role_code': 'DOCTOR'})
    
    # Appointment Details
    attr_appointment_date = models.DateField()
    attr_appointment_time = models.TimeField()
    attr_duration = models.IntegerField(default=30, help_text="Duration in minutes")
    attr_appointment_type = models.ForeignKey(AppointmentType, on_delete=models.PROTECT)
    attr_reason = models.TextField(help_text="Reason for visit")
    
    # Status Tracking
    attr_status = models.CharField(max_length=15, choices=[
        ('SCHEDULED', 'Scheduled'),
        ('CONFIRMED', 'Confirmed'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
        ('NO_SHOW', 'No Show')
    ], default='SCHEDULED')
    
    # Additional Information
    attr_notes = models.TextField(blank=True, help_text="Additional notes")
    attr_is_urgent = models.BooleanField(default=False)
    attr_reminder_sent = models.BooleanField(default=False)
    
    class Meta:
        db_table = 'appointments_rel'
        ordering = ['attr_appointment_date', 'attr_appointment_time']
        indexes = [
            models.Index(fields=['attr_appointment_date', 'attr_appointment_time']),
            models.Index(fields=['attr_status']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.attr_appointment_id:
            last_appointment = Appointment.objects.filter(
                attr_appointment_id__startswith=self.APPOINTMENT_ID_PREFIX
            ).order_by('attr_appointment_id').last()
            
            if last_appointment:
                last_number = int(last_appointment.attr_appointment_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_appointment_id = f"{self.APPOINTMENT_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_appointment_id} - {self.attr_patient.attr_first_name} {self.attr_patient.attr_last_name}"

class MedicalRecord(BaseModel):
    """Comprehensive medical records"""
    RECORD_ID_PREFIX = 'REC'
    
    attr_record_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='medical_records')
    attr_doctor = models.ForeignKey(Staff, on_delete=models.CASCADE, limit_choices_to={'attr_role__attr_role_code': 'DOCTOR'})
    attr_appointment = models.ForeignKey(Appointment, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Vital Signs
    attr_temperature = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    attr_blood_pressure_systolic = models.IntegerField(null=True, blank=True)
    attr_blood_pressure_diastolic = models.IntegerField(null=True, blank=True)
    attr_heart_rate = models.IntegerField(null=True, blank=True)
    attr_respiratory_rate = models.IntegerField(null=True, blank=True)
    attr_oxygen_saturation = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    attr_height = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text="Height in cm")
    attr_weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text="Weight in kg")
    attr_bmi = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    
    # Clinical Information
    attr_subjective = models.TextField(blank=True, help_text="Patient's description of problem")
    attr_objective = models.TextField(blank=True, help_text="Objective findings")
    attr_assessment = models.TextField(blank=True, help_text="Assessment/Diagnosis")
    attr_plan = models.TextField(blank=True, help_text="Treatment plan")
    
    # Additional Details
    attr_symptoms = models.TextField(blank=True)
    attr_diagnosis = models.CharField(max_length=200, blank=True)
    attr_icd_code = models.CharField(max_length=10, blank=True, help_text="ICD-10 code")
    attr_severity = models.CharField(max_length=10, choices=[
        ('MILD', 'Mild'),
        ('MODERATE', 'Moderate'),
        ('SEVERE', 'Severe'),
        ('CRITICAL', 'Critical')
    ], blank=True)
    
    class Meta:
        db_table = 'medical_records_rel'
        ordering = ['-attr_created_at']
    
    def save(self, *args, **kwargs):
        # Calculate BMI if height and weight are provided
        if self.attr_height and self.attr_weight:
            height_in_meters = self.attr_height / 100
            self.attr_bmi = round(self.attr_weight / (height_in_meters ** 2), 1)
        
        if not self.attr_record_id:
            last_record = MedicalRecord.objects.filter(
                attr_record_id__startswith=self.RECORD_ID_PREFIX
            ).order_by('attr_record_id').last()
            
            if last_record:
                last_number = int(last_record.attr_record_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_record_id = f"{self.RECORD_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_record_id} - {self.attr_patient.attr_first_name} {self.attr_patient.attr_last_name}"

class LabTest(BaseModel):
    LABTEST_ID_PREFIX = 'LAB'
    
    attr_labtest_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='lab_tests')
    attr_doctor = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name='ordered_lab_tests')
    attr_lab_technician = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True, blank=True, 
                                          limit_choices_to={'attr_role__attr_role_code': 'LAB_TECH'},
                                          related_name='processed_lab_tests')
    attr_medical_record = models.ForeignKey(MedicalRecord, on_delete=models.CASCADE, null=True, blank=True)
    attr_test_type = models.ForeignKey(TestType, on_delete=models.PROTECT, null=True, blank=True)  # Make sure this exists
    
    # Test Information
    attr_test_name = models.CharField(max_length=100)
    attr_test_code = models.CharField(max_length=20, blank=True)
    
    # Status and Timing
    attr_status = models.CharField(max_length=15, choices=[
        ('ORDERED', 'Ordered'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled')
    ], default='ORDERED')
    attr_order_date = models.DateTimeField(auto_now_add=True)
    attr_collection_date = models.DateTimeField(null=True, blank=True)
    attr_result_date = models.DateTimeField(null=True, blank=True)
    
    # Results
    attr_results = models.JSONField(default=dict, blank=True)
    attr_normal_range = models.JSONField(default=dict, blank=True)
    attr_interpretation = models.TextField(blank=True)
    attr_notes = models.TextField(blank=True)
    
    class Meta:
        db_table = 'lab_tests_rel'
        ordering = ['-attr_order_date']
    
    def save(self, *args, **kwargs):
        if not self.attr_labtest_id:
            last_labtest = LabTest.objects.filter(
                attr_labtest_id__startswith=self.LABTEST_ID_PREFIX
            ).order_by('attr_labtest_id').last()
            
            if last_labtest:
                last_number = int(last_labtest.attr_labtest_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_labtest_id = f"{self.LABTEST_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_labtest_id} - {self.attr_test_name}"

class Prescription(BaseModel):
    """Medication prescriptions"""
    PRESCRIPTION_ID_PREFIX = 'PRE'
    
    attr_prescription_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='prescriptions')
    attr_doctor = models.ForeignKey(Staff, on_delete=models.CASCADE, limit_choices_to={'attr_role__attr_role_code': 'DOCTOR'})
    attr_medical_record = models.ForeignKey(MedicalRecord, on_delete=models.CASCADE, null=True, blank=True)
    
    # Medication Details
    attr_medication_name = models.CharField(max_length=100)
    attr_dosage = models.CharField(max_length=50)
    attr_frequency = models.CharField(max_length=50)
    attr_route = models.ForeignKey(MedicationRoute, on_delete=models.PROTECT)
    attr_duration = models.CharField(max_length=50, help_text="e.g., 7 days, 2 weeks")
    
    # Prescription Details
    attr_quantity = models.CharField(max_length=50)
    attr_refills = models.IntegerField(default=0)
    attr_instructions = models.TextField(blank=True)
    attr_start_date = models.DateField()
    attr_end_date = models.DateField(null=True, blank=True)
    
    # Status
    attr_status = models.CharField(max_length=15, choices=[
        ('ACTIVE', 'Active'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
        ('EXPIRED', 'Expired')
    ], default='ACTIVE')
    
    class Meta:
        db_table = 'prescriptions_rel'
        ordering = ['-attr_created_at']
    
    def save(self, *args, **kwargs):
        if not self.attr_prescription_id:
            last_prescription = Prescription.objects.filter(
                attr_prescription_id__startswith=self.PRESCRIPTION_ID_PREFIX
            ).order_by('attr_prescription_id').last()
            
            if last_prescription:
                last_number = int(last_prescription.attr_prescription_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_prescription_id = f"{self.PRESCRIPTION_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_prescription_id} - {self.attr_medication_name}"

# In your Billing model, add these fields:
class Billing(BaseModel):
    """Billing and invoice management"""
    INVOICE_ID_PREFIX = 'INV'
    
    attr_invoice_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='bills')
    attr_appointment = models.ForeignKey(Appointment, on_delete=models.SET_NULL, null=True, blank=True)
    attr_medical_record = models.ForeignKey(MedicalRecord, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Billing Information
    attr_billing_date = models.DateField(auto_now_add=True)
    attr_due_date = models.DateField()
    
    # Service Charges (Add these fields)
    attr_consultation_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    attr_procedure_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    attr_medication_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    attr_tax_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    # Calculated amounts
    attr_total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    attr_tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    attr_discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    attr_final_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Payment Information
    attr_payment_status = models.CharField(max_length=15, choices=[
        ('PENDING', 'Pending'),
        ('PARTIAL', 'Partially Paid'),
        ('PAID', 'Paid'),
        ('OVERDUE', 'Overdue'),
        ('CANCELLED', 'Cancelled')
    ], default='PENDING')
    attr_payment_method = models.ForeignKey(PaymentMethod, on_delete=models.PROTECT, null=True, blank=True)
    attr_payment_date = models.DateTimeField(null=True, blank=True)
    
    # Insurance Information
    attr_insurance_covered = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    attr_patient_responsibility = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Additional fields for invoice
    attr_services_rendered = models.TextField(blank=True)
    attr_notes = models.TextField(blank=True)
    
    class Meta:
        db_table = 'billing_rel'
        ordering = ['-attr_billing_date']
    
    def save(self, *args, **kwargs):
        # Calculate subtotal from individual fees
        subtotal = (self.attr_consultation_fee or 0) + (self.attr_procedure_fee or 0) + (self.attr_medication_fee or 0)
        
        # If total_amount is not set, use subtotal
        if not self.attr_total_amount:
            self.attr_total_amount = subtotal
        
        # Calculate tax amount
        self.attr_tax_amount = (self.attr_total_amount * (self.attr_tax_rate or 0)) / 100
        
        # Calculate final amount
        self.attr_final_amount = self.attr_total_amount + self.attr_tax_amount - (self.attr_discount_amount or 0)
        self.attr_patient_responsibility = self.attr_final_amount - (self.attr_insurance_covered or 0)
        
        if not self.attr_invoice_id:
            last_invoice = Billing.objects.filter(
                attr_invoice_id__startswith=self.INVOICE_ID_PREFIX
            ).order_by('attr_invoice_id').last()
            
            if last_invoice:
                last_number = int(last_invoice.attr_invoice_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_invoice_id = f"{self.INVOICE_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_invoice_id} - {self.attr_patient.attr_first_name} {self.attr_patient.attr_last_name}"

class Payment(BaseModel):
    """Payment transactions"""
    PAYMENT_ID_PREFIX = 'PAY'
    
    attr_payment_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_billing = models.ForeignKey(Billing, on_delete=models.CASCADE, related_name='payments')
    attr_patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    attr_payment_method = models.ForeignKey(PaymentMethod, on_delete=models.PROTECT)
    
    # Payment Details
    attr_payment_amount = models.DecimalField(max_digits=10, decimal_places=2)
    attr_payment_date = models.DateTimeField(auto_now_add=True)
    attr_transaction_id = models.CharField(max_length=100, blank=True)
    attr_notes = models.TextField(blank=True)
    
    class Meta:
        db_table = 'payments_rel'
        ordering = ['-attr_payment_date']
    
    def save(self, *args, **kwargs):
        if not self.attr_payment_id:
            last_payment = Payment.objects.filter(
                attr_payment_id__startswith=self.PAYMENT_ID_PREFIX
            ).order_by('attr_payment_id').last()
            
            if last_payment:
                last_number = int(last_payment.attr_payment_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_payment_id = f"{self.PAYMENT_ID_PREFIX}{new_number:04d}"
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_payment_id} - {self.attr_payment_amount}"
    
# Add to models.py

class Bed(BaseModel):
    BED_ID_PREFIX = 'BED'
    
    attr_bed_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_bed_number = models.CharField(max_length=10, unique=True)
    attr_room_number = models.CharField(max_length=10)
    attr_ward = models.CharField(max_length=50)
    attr_bed_type = models.CharField(max_length=20, choices=[
        ('GENERAL', 'General'),
        ('PRIVATE', 'Private'),
        ('ICU', 'ICU'),
        ('EMERGENCY', 'Emergency')
    ])
    attr_is_occupied = models.BooleanField(default=False)
    attr_features = models.JSONField(default=dict, blank=True)
    
    class Meta:
        db_table = 'beds_rel'
        ordering = ['attr_ward', 'attr_room_number', 'attr_bed_number']
    
    def save(self, *args, **kwargs):
        if not self.attr_bed_id:
            last_bed = Bed.objects.filter(
                attr_bed_id__startswith=self.BED_ID_PREFIX
            ).order_by('attr_bed_id').last()
            
            if last_bed:
                last_number = int(last_bed.attr_bed_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_bed_id = f"{self.BED_ID_PREFIX}{new_number:04d}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_bed_number} - {self.attr_ward}"

class PatientAdmission(BaseModel):
    ADMISSION_ID_PREFIX = 'ADM'
    
    attr_admission_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='admissions')
    attr_bed = models.ForeignKey(Bed, on_delete=models.PROTECT, related_name='admissions')
    attr_admission_date = models.DateTimeField()
    attr_discharge_date = models.DateTimeField(null=True, blank=True)
    attr_reason = models.TextField()
    attr_priority = models.CharField(max_length=10, choices=[
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
        ('EMERGENCY', 'Emergency')
    ], default='MEDIUM')
    attr_status = models.CharField(max_length=15, choices=[
        ('ADMITTED', 'Admitted'),
        ('DISCHARGED', 'Discharged'),
        ('TRANSFERRED', 'Transferred')
    ], default='ADMITTED')
    attr_notes = models.TextField(blank=True)
    
    class Meta:
        db_table = 'patient_admissions_rel'
        ordering = ['-attr_admission_date']
    
    def save(self, *args, **kwargs):
        if not self.attr_admission_id:
            last_admission = PatientAdmission.objects.filter(
                attr_admission_id__startswith=self.ADMISSION_ID_PREFIX
            ).order_by('attr_admission_id').last()
            
            if last_admission:
                last_number = int(last_admission.attr_admission_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_admission_id = f"{self.ADMISSION_ID_PREFIX}{new_number:04d}"
        
        # Update bed occupancy
        if self.attr_status == 'ADMITTED' and not self.attr_discharge_date:
            self.attr_bed.attr_is_occupied = True
            self.attr_bed.save()
        elif self.attr_status == 'DISCHARGED' and self.attr_discharge_date:
            self.attr_bed.attr_is_occupied = False
            self.attr_bed.save()
            
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_admission_id} - {self.attr_patient.attr_first_name} {self.attr_patient.attr_last_name}"

class EmergencyAlert(BaseModel):
    ALERT_ID_PREFIX = 'ALT'
    
    attr_alert_id = models.CharField(max_length=10, unique=True, primary_key=True)
    attr_patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    attr_doctor = models.ForeignKey(Staff, on_delete=models.CASCADE, limit_choices_to={'attr_role__attr_role_code': 'DOCTOR'})
    attr_priority = models.CharField(max_length=10, choices=[
        ('HIGH', 'High'),
        ('EMERGENCY', 'Emergency'),
        ('CRITICAL', 'Critical')
    ], default='HIGH')
    attr_message = models.TextField()
    attr_is_acknowledged = models.BooleanField(default=False)
    attr_acknowledged_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'emergency_alerts_rel'
        ordering = ['-attr_created_at']
    
    def save(self, *args, **kwargs):
        if not self.attr_alert_id:
            last_alert = EmergencyAlert.objects.filter(
                attr_alert_id__startswith=self.ALERT_ID_PREFIX
            ).order_by('attr_alert_id').last()
            
            if last_alert:
                last_number = int(last_alert.attr_alert_id[3:])
                new_number = last_number + 1
            else:
                new_number = 1
                
            self.attr_alert_id = f"{self.ALERT_ID_PREFIX}{new_number:04d}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.attr_alert_id} - {self.attr_patient.attr_first_name} {self.attr_patient.attr_last_name}"