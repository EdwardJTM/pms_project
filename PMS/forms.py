from django import forms
from .models import *

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = [
            'attr_first_name', 'attr_last_name', 'attr_date_of_birth', 'attr_gender',
            'attr_marital_status', 'attr_email', 'attr_phone_primary',
            'attr_address_line1', 'attr_city', 'attr_country', 'attr_occupation',
            'attr_employer', 'attr_preferred_language', 'attr_emergency_contact_name',
            'attr_emergency_contact_phone', 'attr_emergency_contact_relationship',
            'attr_blood_type', 'attr_allergies', 'attr_chronic_conditions',
            'attr_current_medications'
        ]
        widgets = {
            'attr_date_of_birth': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
            'attr_allergies': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'List any known allergies or "None"...'
            }),
            'attr_chronic_conditions': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'List any chronic conditions...'
            }),
            'attr_current_medications': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'List current medications with dosages...'
            }),
            'attr_phone_primary': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': '+1 (555) 123-4567',
                'required': 'required'
            }),
            'attr_email': forms.EmailInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'patient@example.com',
                'required': 'required'
            }),
            'attr_first_name': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'John',
                'required': 'required'
            }),
            'attr_last_name': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Doe',
                'required': 'required'
            }),
            'attr_address_line1': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': '123 Main Street',
                'required': 'required'
            }),
            'attr_city': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'New York',
                'required': 'required'
            }),
            'attr_emergency_contact_name': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Jane Doe',
                'required': 'required'
            }),
            'attr_emergency_contact_phone': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': '+1 (555) 555-5555',
                'required': 'required'
            }),
            'attr_country': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'value': 'Zimbabwe',
                'readonly': 'readonly'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'})
class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            'attr_patient', 'attr_doctor', 'attr_appointment_type', 'attr_status',
            'attr_appointment_date', 'attr_appointment_time', 'attr_duration',
            'attr_reason', 'attr_notes', 'attr_is_urgent'
        ]
        widgets = {
            'attr_appointment_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
            'attr_appointment_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
            'attr_duration': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'value': '30',
                'required': 'required'
            }),
            'attr_reason': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Reason for appointment...',
                'required': 'required'
            }),
            'attr_notes': forms.Textarea(attrs={
                'rows': 4,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Any additional notes...'
            }),
            'attr_is_urgent': forms.CheckboxInput(attrs={
                'class': 'rounded bg-gray-700 border-gray-600 text-blue-500 focus:ring-blue-500'
            }),
            # Add widgets for select fields to ensure they have the right classes
            'attr_patient': forms.Select(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
            'attr_doctor': forms.Select(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
            'attr_appointment_type': forms.Select(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
            'attr_status': forms.Select(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set querysets for foreign key fields
        self.fields['attr_patient'].queryset = Patient.objects.filter(attr_is_active=True)
        self.fields['attr_doctor'].queryset = Staff.objects.filter(attr_is_active=True, attr_role__attr_role_code='DOCTOR')
        self.fields['attr_appointment_type'].queryset = AppointmentType.objects.filter(attr_is_active=True)
class MedicalRecordForm(forms.ModelForm):
    class Meta:
        model = MedicalRecord
        fields = [
            'attr_patient', 'attr_doctor', 'attr_appointment', 'attr_temperature',
            'attr_blood_pressure_systolic', 'attr_blood_pressure_diastolic',
            'attr_heart_rate', 'attr_respiratory_rate', 'attr_oxygen_saturation',
            'attr_height', 'attr_weight', 'attr_symptoms', 'attr_diagnosis',
            'attr_icd_code', 'attr_severity', 'attr_subjective', 'attr_objective',
            'attr_assessment', 'attr_plan'
        ]
        widgets = {
            'attr_temperature': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.1',
                'placeholder': '36.5'
            }),
            'attr_blood_pressure_systolic': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': '120'
            }),
            'attr_blood_pressure_diastolic': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': '80'
            }),
            'attr_heart_rate': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': '72'
            }),
            'attr_respiratory_rate': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': '16'
            }),
            'attr_oxygen_saturation': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.1',
                'placeholder': '98'
            }),
            'attr_height': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.1',
                'placeholder': '170'
            }),
            'attr_weight': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.1',
                'placeholder': '70'
            }),
            'attr_symptoms': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Patient reported symptoms...'
            }),
            'attr_diagnosis': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Primary diagnosis'
            }),
            'attr_icd_code': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'ICD-10 code'
            }),
            'attr_subjective': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': "Patient's description of the issue..."
            }),
            'attr_objective': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Clinical findings and observations...'
            }),
            'attr_assessment': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Clinical assessment and analysis...'
            }),
            'attr_plan': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Treatment plan and recommendations...'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'})


class LabTestForm(forms.ModelForm):
    class Meta:
        model = LabTest
        fields = [
            'attr_patient', 'attr_doctor', 'attr_test_type', 'attr_test_name',
            'attr_test_code', 'attr_status', 'attr_lab_technician', 
            'attr_collection_date', 'attr_result_date', 'attr_notes', 'attr_results',
            'attr_normal_range', 'attr_interpretation'
        ]
        widgets = {
            'attr_test_name': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g., Complete Blood Count',
                'required': 'required'
            }),
            'attr_test_code': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Lab test code'
            }),
            'attr_collection_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'
            }),
            'attr_result_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'
            }),
            'attr_notes': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Special instructions or notes for the lab'
            }),
            'attr_results': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': '{"glucose": "95 mg/dL", "cholesterol": "180 mg/dL"}'
            }),
            'attr_normal_range': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': '{"glucose": "70-99 mg/dL", "cholesterol": "<200 mg/dL"}'
            }),
            'attr_interpretation': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Clinical interpretation of the test results'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make optional fields not required
        self.fields['attr_test_type'].required = False
        self.fields['attr_test_code'].required = False
        self.fields['attr_lab_technician'].required = False
        self.fields['attr_collection_date'].required = False
        self.fields['attr_result_date'].required = False
        self.fields['attr_notes'].required = False
        self.fields['attr_results'].required = False
        self.fields['attr_normal_range'].required = False
        self.fields['attr_interpretation'].required = False
        
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'})
    
    def clean_attr_results(self):
        """Convert text area results to JSON"""
        results = self.cleaned_data.get('attr_results')
        if results:
            try:
                # Convert from "key: value" format to dictionary
                result_dict = {}
                for line in results.split('\n'):
                    if ':' in line:
                        key, value = line.split(':', 1)
                        result_dict[key.strip()] = value.strip()
                return result_dict
            except:
                return {}
        return {}

    def clean_attr_normal_range(self):
        """Convert text area normal ranges to JSON"""
        normal_range = self.cleaned_data.get('attr_normal_range')
        if normal_range:
            try:
                # Convert from "key: value" format to dictionary
                range_dict = {}
                for line in normal_range.split('\n'):
                    if ':' in line:
                        key, value = line.split(':', 1)
                        range_dict[key.strip()] = value.strip()
                return range_dict
            except:
                return {}
        return {}

class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = [
            'attr_patient', 'attr_doctor', 'attr_medical_record', 'attr_medication_name',
            'attr_dosage', 'attr_frequency', 'attr_route', 'attr_quantity',
            'attr_instructions', 'attr_duration', 'attr_refills', 'attr_start_date',
            'attr_end_date', 'attr_status'
        ]
        widgets = {
            'attr_medication_name': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter the name of the medication',
                'required': 'required'
            }),
            'attr_dosage': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g., 500mg, 10ml, 1 tablet',
                'required': 'required'
            }),
            'attr_frequency': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g., Once daily, Twice daily',
                'required': 'required'
            }),
            'attr_quantity': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g., 30 tablets, 100ml',
                'required': 'required'
            }),
            'attr_instructions': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Special instructions for taking the medication'
            }),
            'attr_duration': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g., 7 days, 2 weeks, 1 month',
                'required': 'required'
            }),
            'attr_refills': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'value': '0',
                'min': '0',
                'placeholder': 'Number of refills'
            }),
            'attr_start_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
            'attr_end_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'})

class BillingForm(forms.ModelForm):
    class Meta:
        model = Billing
        fields = [
            'attr_patient', 'attr_appointment', 'attr_medical_record', 'attr_due_date',
            'attr_consultation_fee', 'attr_procedure_fee', 'attr_medication_fee',
            'attr_tax_rate', 'attr_discount_amount', 'attr_insurance_covered',
            'attr_payment_status', 'attr_payment_method', 'attr_services_rendered', 'attr_notes'
        ]
        widgets = {
            'attr_due_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
            'attr_consultation_fee': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.01',
                'value': '0'
            }),
            'attr_procedure_fee': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.01',
                'value': '0'
            }),
            'attr_medication_fee': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.01',
                'value': '0'
            }),
            'attr_tax_rate': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.01',
                'value': '0'
            }),
            'attr_discount_amount': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.01',
                'value': '0'
            }),
            'attr_insurance_covered': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.01',
                'value': '0'
            }),
            'attr_services_rendered': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Describe services provided...'
            }),
            'attr_notes': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Additional billing notes...'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make optional fields not required
        self.fields['attr_appointment'].required = False
        self.fields['attr_medical_record'].required = False
        self.fields['attr_consultation_fee'].required = False
        self.fields['attr_procedure_fee'].required = False
        self.fields['attr_medication_fee'].required = False
        self.fields['attr_payment_method'].required = False
        self.fields['attr_services_rendered'].required = False
        self.fields['attr_notes'].required = False
        
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'})
class InsuranceForm(forms.ModelForm):
    class Meta:
        model = Insurance
        fields = [
            'attr_patient', 'attr_insurance_provider', 'attr_insurance_plan_name',
            'attr_insurance_id_number', 'attr_group_number', 'attr_coverage_type',
            'attr_is_primary', 'attr_effective_date', 'attr_expiration_date',
            'attr_provider_phone', 'attr_provider_address'
        ]
        widgets = {
            'attr_insurance_provider': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g., Blue Cross, Aetna',
                'required': 'required'
            }),
            'attr_insurance_plan_name': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g., Gold Plan, PPO',
                'required': 'required'
            }),
            'attr_insurance_id_number': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Policy ID number',
                'required': 'required'
            }),
            'attr_group_number': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Group number if applicable'
            }),
            'attr_effective_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
            'attr_expiration_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Leave blank if ongoing'
            }),
            'attr_provider_phone': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': "Insurance provider's customer service",
                'required': 'required'
            }),
            'attr_provider_address': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': "Insurance provider's mailing address"
            }),
            'attr_is_primary': forms.CheckboxInput(attrs={
                'class': 'rounded bg-gray-700 border-gray-600 text-blue-500 focus:ring-blue-500'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'})

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = [
            'attr_billing', 'attr_patient', 'attr_payment_amount', 'attr_payment_method',
            'attr_transaction_id', 'attr_notes'
        ]
        widgets = {
            'attr_payment_amount': forms.NumberInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'step': '0.01',
                'placeholder': '0.00',
                'required': 'required'
            }),
            'attr_transaction_id': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Transaction reference'
            }),
            'attr_notes': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Additional payment details...'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'})
                
# Settings forms (unchanged)
class PaymentMethodForm(forms.ModelForm):
    class Meta:
        model = PaymentMethod
        fields = [
            'attr_method_name', 'attr_method_description', 'attr_is_active',
            'attr_processing_fee_percentage', 'attr_requires_processor', 'attr_processor_name'
        ]
        widgets = {
            'attr_method_description': forms.Textarea(attrs={'rows': 3}),
        }

class SystemSettingForm(forms.ModelForm):
    class Meta:
        model = SystemSetting
        fields = [
            'attr_setting_category', 'attr_setting_name', 'attr_setting_value',
            'attr_setting_description', 'attr_data_type'
        ]
        widgets = {
            'attr_setting_description': forms.Textarea(attrs={'rows': 3}),
            'attr_setting_value': forms.Textarea(attrs={'rows': 3}),
        }

class GenderForm(forms.ModelForm):
    class Meta:
        model = Gender
        fields = ['attr_gender_name', 'attr_gender_code', 'attr_description', 'attr_is_active']
        widgets = {
            'attr_description': forms.Textarea(attrs={'rows': 3}),
        }

class MaritalStatusForm(forms.ModelForm):
    class Meta:
        model = MaritalStatus
        fields = ['attr_status_name', 'attr_status_code', 'attr_description', 'attr_is_active']
        widgets = {
            'attr_description': forms.Textarea(attrs={'rows': 3}),
        }

class BloodTypeForm(forms.ModelForm):
    class Meta:
        model = BloodType
        fields = ['attr_blood_type_name', 'attr_blood_type_code', 'attr_description', 'attr_is_active']
        widgets = {
            'attr_description': forms.Textarea(attrs={'rows': 3}),
        }

class AppointmentTypeForm(forms.ModelForm):
    class Meta:
        model = AppointmentType
        fields = [
            'attr_type_name', 'attr_type_code', 'attr_default_duration',
            'attr_description', 'attr_color', 'attr_is_active'
        ]
        widgets = {
            'attr_description': forms.Textarea(attrs={'rows': 3}),
        }

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = [
            'attr_department_name', 'attr_department_code', 'attr_description',
            'attr_head_of_department', 'attr_contact_email', 'attr_contact_phone', 'attr_is_active'
        ]
        widgets = {
            'attr_description': forms.Textarea(attrs={'rows': 3}),
        }

class StaffRoleForm(forms.ModelForm):
    class Meta:
        model = StaffRole
        fields = ['attr_role_name', 'attr_role_code', 'attr_description', 'attr_permissions', 'attr_is_active']
        widgets = {
            'attr_description': forms.Textarea(attrs={'rows': 3}),
            'attr_permissions': forms.Textarea(attrs={'rows': 3}),
        }

class TestTypeForm(forms.ModelForm):
    class Meta:
        model = TestType
        fields = [
            'attr_test_type_name', 'attr_test_type_code', 'attr_category',
            'attr_description', 'attr_sample_type', 'attr_turnaround_time', 'attr_is_active'
        ]
        widgets = {
            'attr_description': forms.Textarea(attrs={'rows': 3}),
        }

class MedicationRouteForm(forms.ModelForm):
    class Meta:
        model = MedicationRoute
        fields = ['attr_route_name', 'attr_route_code', 'attr_description', 'attr_is_active']
        widgets = {
            'attr_description': forms.Textarea(attrs={'rows': 3}),
        }

# Add to forms.py

class BedForm(forms.ModelForm):
    class Meta:
        model = Bed
        fields = [
            'attr_bed_number', 'attr_room_number', 'attr_ward', 'attr_bed_type',
            'attr_features'
        ]
        widgets = {
            'attr_bed_number': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g., B-101',
                'required': 'required'
            }),
            'attr_room_number': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g., Room 101',
                'required': 'required'
            }),
            'attr_ward': forms.TextInput(attrs={
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g., General Ward, ICU',
                'required': 'required'
            }),
            'attr_features': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'JSON format: {"oxygen": true, "monitor": true}'
            }),
        }

class PatientAdmissionForm(forms.ModelForm):
    class Meta:
        model = PatientAdmission
        fields = [
            'attr_patient', 'attr_bed', 'attr_admission_date', 'attr_reason',
            'attr_priority', 'attr_notes'
        ]
        widgets = {
            'attr_admission_date': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'required': 'required'
            }),
            'attr_reason': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Reason for admission...',
                'required': 'required'
            }),
            'attr_notes': forms.Textarea(attrs={
                'rows': 3,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Additional notes...'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only show available beds
        self.fields['attr_bed'].queryset = Bed.objects.filter(attr_is_occupied=False)
        
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'})

class EmergencyAlertForm(forms.ModelForm):
    class Meta:
        model = EmergencyAlert
        fields = [
            'attr_patient', 'attr_doctor', 'attr_priority', 'attr_message'
        ]
        widgets = {
            'attr_message': forms.Textarea(attrs={
                'rows': 4,
                'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Emergency details and required action...',
                'required': 'required'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'w-full rounded-lg bg-gray-700 border border-gray-600 text-white px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500'})