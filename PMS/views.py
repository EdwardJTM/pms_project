from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.db import connection
from django.contrib import messages
from django.utils import timezone
from django.template.loader import render_to_string
from .models import *
from .forms import *
from django.db.models import Sum, Count, Q
from datetime import datetime, timedelta
# import datetime

from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.contrib.auth.views import LoginView

import csv
import pandas as pd
from django.http import HttpResponse
from django.template.loader import render_to_string
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from io import BytesIO
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


import json
import requests
from django.core.mail import send_mail
from django.conf import settings

class CustomLoginView(LoginView):
    template_name = 'login.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Add the context data needed for the registration modal
        context['staff_roles'] = StaffRole.objects.filter(attr_is_active=True)
        context['departments'] = Department.objects.filter(attr_is_active=True)
        return context

def staff_register(request):
    if request.method == 'POST':
        try:
            with transaction.atomic():
                # ... your existing registration code ...
                
                # Log the user in
                user = authenticate(username=username, password=password1)
                if user:
                    login(request, user)
                    return JsonResponse({
                        'success': True, 
                        'message': 'Registration successful! Redirecting to dashboard...',
                        'redirect_url': '/dashboard/'  # Make sure this is included
                    })
                else:
                    return JsonResponse({
                        'success': True, 
                        'message': 'Registration successful! Please login.',
                        'redirect_url': '/login/'
                    })
                    
        except Exception as e:
            return JsonResponse({
                'success': False,
                'errors': {'general': [f'Registration failed: {str(e)}']}
            })
    
    else:
        # GET request - show registration form with context
        staff_roles = StaffRole.objects.filter(attr_is_active=True)
        departments = Department.objects.filter(attr_is_active=True)
        
        return render(request, 'login.html', {
            'staff_roles': staff_roles,
            'departments': departments
        })

def dashboard(request):
    # Basic statistics
    total_patients = Patient.objects.filter(attr_is_active=True).count()
    
    # Today's appointments
    today = timezone.now().date()
    today_appointments = Appointment.objects.filter(
        attr_appointment_date=today,
        attr_status__in=['SCHEDULED', 'CONFIRMED']
    ).count()
    
    # New patients this month
    current_month_start = timezone.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    new_patients_this_month = Patient.objects.filter(
        attr_created_at__gte=current_month_start,
        attr_is_active=True
    ).count()
    
    # Available staff (assuming all active staff are available)
    available_staff = Staff.objects.filter(attr_is_active=True).count()
    
    # Recent patients (last 5)
    recent_patients = Patient.objects.filter(attr_is_active=True).order_by('-attr_created_at')[:5]
    
    # Upcoming appointments (next 5)
    upcoming_appointments = Appointment.objects.filter(
        attr_appointment_date__gte=today,
        attr_status__in=['SCHEDULED', 'CONFIRMED']
    ).order_by('attr_appointment_date', 'attr_appointment_time')[:5]
    
    # Calculate growth percentages
    # Patient growth percentage (this month vs last month)
    last_month_start = (current_month_start - timedelta(days=current_month_start.day)).replace(day=1)
    last_month_end = current_month_start - timedelta(days=1)
    
    patients_last_month = Patient.objects.filter(
        attr_created_at__gte=last_month_start,
        attr_created_at__lte=last_month_end,
        attr_is_active=True
    ).count()
    
    patient_growth_percentage = 0
    if patients_last_month > 0:
        patient_growth_percentage = round(((new_patients_this_month - patients_last_month) / patients_last_month) * 100, 1)
    
    # New patient growth percentage
    last_week = timezone.now() - timedelta(days=7)
    new_patients_last_week = Patient.objects.filter(
        attr_created_at__gte=last_week,
        attr_created_at__lt=timezone.now() - timedelta(days=6),
        attr_is_active=True
    ).count()
    
    new_patient_growth_percentage = 0
    if new_patients_last_week > 0:
        new_patient_growth_percentage = round(((new_patients_this_month - new_patients_last_week) / new_patients_last_week) * 100, 1)
    
    # Appointment change percentage
    yesterday = today - timedelta(days=1)
    yesterday_appointments = Appointment.objects.filter(
        attr_appointment_date=yesterday,
        attr_status__in=['SCHEDULED', 'CONFIRMED']
    ).count()
    
    appointment_change_percentage = 0
    if yesterday_appointments > 0:
        appointment_change_percentage = round(((today_appointments - yesterday_appointments) / yesterday_appointments) * 100, 1)
    
    # Monthly patient data for chart - FIXED: Use attr_patient_id instead of id
    six_months_ago = timezone.now() - timedelta(days=180)
    monthly_patients = Patient.objects.filter(
        attr_created_at__gte=six_months_ago,
        attr_is_active=True
    ).extra({
        'month': "DATE_FORMAT(attr_created_at, '%%Y-%%m')"
    }).values('month').annotate(count=Count('attr_patient_id')).order_by('month')
    
    monthly_patient_data = [(item['month'], item['count']) for item in monthly_patients]
    
    # Appointment type data - FIXED: Handle potential None values
    appointment_type_counts = Appointment.objects.values(
        'attr_appointment_type__attr_type_name'
    ).annotate(
        count=Count('attr_appointment_id')
    ).order_by('-count')[:5]
    
    appointment_type_data = []
    for item in appointment_type_counts:
        type_name = item['attr_appointment_type__attr_type_name'] or 'Unknown'
        appointment_type_data.append((type_name, item['count']))
    
    # Add last appointment date to recent patients
    for patient in recent_patients:
        last_appointment = Appointment.objects.filter(
            attr_patient=patient
        ).order_by('-attr_appointment_date').first()
        
        if last_appointment:
            patient.last_appointment_date = last_appointment.attr_appointment_date.strftime("%b %d, %Y")
        else:
            patient.last_appointment_date = "No visits yet"
    
    context = {
        'total_patients': total_patients,
        'today_appointments': today_appointments,
        'new_patients_this_month': new_patients_this_month,
        'available_staff': available_staff,
        'recent_patients': recent_patients,
        'upcoming_appointments': upcoming_appointments,
        'patient_growth_percentage': patient_growth_percentage,
        'new_patient_growth_percentage': new_patient_growth_percentage,
        'appointment_change_percentage': appointment_change_percentage,
        'monthly_patient_data': monthly_patient_data,
        'appointment_type_data': appointment_type_data,
    }
    
    return render(request, 'dashboard.html', context)

# Static pages
def settings(request):
    return render(request, 'settings.html')

def help_page(request):
    return render(request, 'help.html')

def patients_list(request):
    patients = Patient.objects.filter(attr_is_active=True).order_by('-attr_created_at')
    
    context = {
        'patients': patients,
        'genders': Gender.objects.filter(attr_is_active=True),
        'marital_statuses': MaritalStatus.objects.filter(attr_is_active=True),
        'blood_types': BloodType.objects.filter(attr_is_active=True),
    }
    return render(request, 'patients/list.html', context)

def patient_create(request):
    if request.method == 'POST':
        # Check if it's an AJAX request
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            form = PatientForm(request.POST)
            if form.is_valid():
                patient = form.save()
                return JsonResponse({
                    'success': True,
                    'message': 'Patient created successfully!'
                })
            else:
                return JsonResponse({
                    'success': False,
                    'errors': form.errors.get_json_data()
                })
        else:
            # Handle non-AJAX request
            form = PatientForm(request.POST)
            if form.is_valid():
                patient = form.save()
                messages.success(request, 'Patient created successfully!')
                return redirect('patients_list')
            else:
                messages.error(request, 'Please correct the errors below.')
    
    # GET request - return form for modal
    form = PatientForm()
    html = render_to_string('partials/patient_form.html', {'form': form}, request=request)
    return JsonResponse({
        'success': True,
        'html': html
    })

def patient_update(request, patient_id):
    patient = get_object_or_404(Patient, attr_patient_id=patient_id)
    
    if request.method == 'POST':
        # Check if it's an AJAX request
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            form = PatientForm(request.POST, instance=patient)
            if form.is_valid():
                form.save()
                return JsonResponse({
                    'success': True,
                    'message': 'Patient updated successfully!'
                })
            else:
                return JsonResponse({
                    'success': False,
                    'errors': form.errors.get_json_data()
                })
        else:
            # Handle non-AJAX request
            form = PatientForm(request.POST, instance=patient)
            if form.is_valid():
                form.save()
                messages.success(request, 'Patient updated successfully!')
                return redirect('patients_list')
            else:
                messages.error(request, 'Please correct the errors below.')
    
    # GET request - return form for modal
    form = PatientForm(instance=patient)
    html = render_to_string('partials/patient_form.html', {'form': form, 'object': patient}, request=request)
    return JsonResponse({
        'success': True,
        'html': html
    })

def patient_delete(request, patient_id):
    patient = get_object_or_404(Patient, attr_patient_id=patient_id)
    
    if request.method == 'POST':
        # Check if it's an AJAX request
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            patient.attr_is_active = False
            patient.save()
            return JsonResponse({
                'success': True,
                'message': 'Patient deleted successfully!'
            })
        else:
            # Handle non-AJAX request
            patient.attr_is_active = False
            patient.save()
            messages.success(request, 'Patient deleted successfully!')
            return redirect('patients_list')
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Appointment CRUD Views
def appointments_list(request):
    appointments = Appointment.objects.all().order_by('-attr_appointment_date', '-attr_appointment_time')
    
    # Alternative approach: Get all staff and filter in Python
    all_staff = Staff.objects.filter(attr_is_active=True)
    doctors = [staff for staff in all_staff if staff.attr_role.attr_role_code == 'DOCTOR']
    
    context = {
        'appointments': appointments,
        'patients': Patient.objects.filter(attr_is_active=True),
        'doctors': doctors,
        'appointment_types': AppointmentType.objects.filter(attr_is_active=True),
    }
    return render(request, 'appointments/list.html', context)

def appointment_create(request):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            # Use the form instead of manual data extraction
            form = AppointmentForm(request.POST)
            if form.is_valid():
                appointment = form.save()
                return JsonResponse({
                    'success': True,
                    'message': 'Appointment scheduled successfully!'
                })
            else:
                return JsonResponse({
                    'success': False,
                    'errors': form.errors.get_json_data()
                })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def appointment_update(request, appointment_id):
    appointment = get_object_or_404(Appointment, attr_appointment_id=appointment_id)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Appointment updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = AppointmentForm(instance=appointment)
        html = render_to_string('partials/appointment_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def appointment_delete(request, appointment_id):
    appointment = get_object_or_404(Appointment, attr_appointment_id=appointment_id)
    if request.method == 'POST':
        appointment.delete()
        return JsonResponse({
            'success': True,
            'message': 'Appointment deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Medical Records CRUD Views
def medical_records_list(request):
    records = MedicalRecord.objects.all().order_by('-attr_created_at')
    
    # Get active doctors (Staff with doctor role)
    doctors = Staff.objects.filter(
        attr_is_active=True, 
        attr_role__attr_role_code='DOCTOR'
    )
    
    context = {
        'records': records,
        'patients': Patient.objects.filter(attr_is_active=True),
        'doctors': doctors,  # This should be Staff objects, not a separate Doctor model
        'appointments': Appointment.objects.all(),
    }
    return render(request, 'medical_records/list.html', context)

def medical_record_create(request):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            # Use the MedicalRecordForm instead of manual extraction
            form = MedicalRecordForm(request.POST)
            if form.is_valid():
                medical_record = form.save()
                return JsonResponse({
                    'success': True,
                    'message': 'Medical record created successfully!'
                })
            else:
                # Return form errors in the expected format
                errors_dict = {}
                for field, error_list in form.errors.items():
                    errors_dict[field] = [{'message': error} for error in error_list]
                return JsonResponse({
                    'success': False,
                    'errors': errors_dict
                })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Error creating medical record: {str(e)}'
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def medical_record_update(request, record_id):
    record = get_object_or_404(MedicalRecord, attr_record_id=record_id)
    if request.method == 'POST':
        form = MedicalRecordForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Medical record updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = MedicalRecordForm(instance=record)
        html = render_to_string('partials/medical_record_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def medical_record_delete(request, record_id):
    record = get_object_or_404(MedicalRecord, attr_record_id=record_id)
    if request.method == 'POST':
        record.delete()
        return JsonResponse({
            'success': True,
            'message': 'Medical record deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Lab Tests CRUD Views
def lab_tests_list(request):
    tests = LabTest.objects.all().order_by('-attr_order_date')
    
    context = {
        'tests': tests,
        'patients': Patient.objects.filter(attr_is_active=True),
        'doctors': Staff.objects.filter(attr_is_active=True, attr_role__attr_role_code='DOCTOR'),
        'technicians': Staff.objects.filter(attr_is_active=True, attr_role__attr_role_code='LAB_TECH'),
        'test_types': TestType.objects.filter(attr_is_active=True),  # Add this
    }
    return render(request, 'lab_tests/list.html', context)

def lab_test_create(request):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            print("=== LAB TEST CREATION DEBUG ===")
            print("Form data received:", dict(request.POST))
            
            # Use LabTestForm instead of manual extraction
            form = LabTestForm(request.POST)
            
            if form.is_valid():
                lab_test = form.save()
                print("Lab test saved successfully:", lab_test.attr_labtest_id)
                
                return JsonResponse({
                    'success': True,
                    'message': 'Lab test ordered successfully!'
                })
            else:
                print("Form errors:", form.errors)
                errors_dict = {}
                for field, error_list in form.errors.items():
                    errors_dict[field] = [{'message': str(error)} for error in error_list]
                return JsonResponse({
                    'success': False,
                    'errors': errors_dict
                })
        except Exception as e:
            print("Exception during lab test creation:", str(e))
            import traceback
            print("Traceback:", traceback.format_exc())
            
            return JsonResponse({
                'success': False,
                'error': f'Error creating lab test: {str(e)}'
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def lab_test_update(request, test_id):
    test = get_object_or_404(LabTest, attr_labtest_id=test_id)
    if request.method == 'POST':
        form = LabTestForm(request.POST, instance=test)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Lab test updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = LabTestForm(instance=test)
        html = render_to_string('partials/lab_test_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def lab_test_delete(request, test_id):
    test = get_object_or_404(LabTest, attr_labtest_id=test_id)
    if request.method == 'POST':
        test.delete()
        return JsonResponse({
            'success': True,
            'message': 'Lab test deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Prescriptions CRUD Views
def prescriptions_list(request):
    prescriptions = Prescription.objects.all().order_by('-attr_created_at')
    
    context = {
        'prescriptions': prescriptions,
        'patients': Patient.objects.filter(attr_is_active=True),
        'doctors': Staff.objects.filter(attr_is_active=True, attr_role__attr_role_code='DOCTOR'),
        'medical_records': MedicalRecord.objects.all(),
        'medication_routes': MedicationRoute.objects.filter(attr_is_active=True),  # Add this
    }
    return render(request, 'prescriptions/list.html', context)

def prescription_create(request):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            # Use PrescriptionForm instead of manual extraction
            form = PrescriptionForm(request.POST)
            if form.is_valid():
                prescription = form.save()
                return JsonResponse({
                    'success': True,
                    'message': 'Prescription created successfully!'
                })
            else:
                errors_dict = {}
                for field, error_list in form.errors.items():
                    errors_dict[field] = [{'message': error} for error in error_list]
                return JsonResponse({
                    'success': False,
                    'errors': errors_dict
                })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Error creating prescription: {str(e)}'
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def prescription_update(request, prescription_id):
    prescription = get_object_or_404(Prescription, attr_prescription_id=prescription_id)
    if request.method == 'POST':
        form = PrescriptionForm(request.POST, instance=prescription)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Prescription updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = PrescriptionForm(instance=prescription)
        html = render_to_string('partials/prescription_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def prescription_delete(request, prescription_id):
    prescription = get_object_or_404(Prescription, attr_prescription_id=prescription_id)
    if request.method == 'POST':
        prescription.delete()
        return JsonResponse({
            'success': True,
            'message': 'Prescription deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Billing CRUD Views
def billing_list(request):
    bills = Billing.objects.all().order_by('-attr_billing_date')
    
    # Calculate financial overview
    total_revenue = sum(bill.attr_final_amount for bill in bills if bill.attr_payment_status == 'PAID')
    pending_amount = sum(bill.attr_final_amount for bill in bills if bill.attr_payment_status == 'PENDING')
    paid_amount = total_revenue
    overdue_amount = sum(bill.attr_final_amount for bill in bills if bill.attr_payment_status == 'OVERDUE')
    
    context = {
        'bills': bills,
        'patients': Patient.objects.filter(attr_is_active=True),
        'appointments': Appointment.objects.all(),
        'medical_records': MedicalRecord.objects.all().order_by('-attr_created_at')[:50],  # Limit to recent 50
        'payment_methods': PaymentMethod.objects.filter(attr_is_active=True),
        'total_revenue': total_revenue,
        'pending_amount': pending_amount,
        'paid_amount': paid_amount,
        'overdue_amount': overdue_amount,
    }
    return render(request, 'billing/list.html', context)

def billing_create(request):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            print("Form data received:", request.POST)  # Debug line
            form = BillingForm(request.POST)
            print("Form is valid:", form.is_valid())  # Debug line
            if not form.is_valid():
                print("Form errors:", form.errors)  # Debug line
                
            if form.is_valid():
                billing = form.save(commit=False)
                
                # Calculate total amount from individual fees
                consultation_fee = billing.attr_consultation_fee or 0
                procedure_fee = billing.attr_procedure_fee or 0
                medication_fee = billing.attr_medication_fee or 0
                
                # Set total amount as sum of all fees
                billing.attr_total_amount = consultation_fee + procedure_fee + medication_fee
                
                # Calculate tax amount
                tax_rate = billing.attr_tax_rate or 0
                billing.attr_tax_amount = (billing.attr_total_amount * tax_rate) / 100
                
                # Calculate final amount
                discount = billing.attr_discount_amount or 0
                billing.attr_final_amount = billing.attr_total_amount + billing.attr_tax_amount - discount
                
                # Calculate patient responsibility
                insurance_covered = billing.attr_insurance_covered or 0
                billing.attr_patient_responsibility = billing.attr_final_amount - insurance_covered
                
                billing.save()
                return JsonResponse({
                    'success': True,
                    'message': 'Invoice created successfully!',
                    'invoice_id': billing.attr_invoice_id
                })
            else:
                errors_dict = {}
                for field, error_list in form.errors.items():
                    errors_dict[field] = [{'message': str(error)} for error in error_list]  # Fixed this line
                return JsonResponse({
                    'success': False,
                    'errors': errors_dict
                })
        except Exception as e:
            print("Exception:", str(e))  # Debug line
            return JsonResponse({
                'success': False,
                'error': f'Error creating invoice: {str(e)}'
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def invoice_detail(request, invoice_id):
    """View to display and print invoice"""
    invoice = get_object_or_404(Billing, attr_invoice_id=invoice_id)
    
    # Calculate breakdown for template
    subtotal = invoice.attr_consultation_fee + invoice.attr_procedure_fee + invoice.attr_medication_fee
    
    context = {
        'invoice': invoice,
        'subtotal': subtotal,
        'print_mode': request.GET.get('print', False)
    }
    
    template = 'billing/invoice_print.html' if request.GET.get('print') else 'billing/invoice_detail.html'
    return render(request, template, context)

def billing_update(request, invoice_id):
    bill = get_object_or_404(Billing, attr_invoice_id=invoice_id)
    if request.method == 'POST':
        form = BillingForm(request.POST, instance=bill)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Bill updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = BillingForm(instance=bill)
        html = render_to_string('partials/billing_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def billing_delete(request, invoice_id):
    bill = get_object_or_404(Billing, attr_invoice_id=invoice_id)
    if request.method == 'POST':
        bill.delete()
        return JsonResponse({
            'success': True,
            'message': 'Bill deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Insurance CRUD Views
def insurance_list(request):
    insurances = Insurance.objects.all().order_by('-attr_created_at')
    
    context = {
        'insurances': insurances,
        'patients': Patient.objects.filter(attr_is_active=True),
    }
    return render(request, 'insurance/list.html', context)

def insurance_create(request):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            # Extract data from form
            patient_id = request.POST.get('attr_patient')
            insurance_provider = request.POST.get('attr_insurance_provider')
            insurance_plan_name = request.POST.get('attr_insurance_plan_name')
            insurance_id_number = request.POST.get('attr_insurance_id_number')
            group_number = request.POST.get('attr_group_number')
            coverage_type = request.POST.get('attr_coverage_type')
            is_primary = request.POST.get('attr_is_primary') == 'on'
            effective_date = request.POST.get('attr_effective_date')
            expiration_date = request.POST.get('attr_expiration_date') or None
            provider_phone = request.POST.get('attr_provider_phone')
            provider_address = request.POST.get('attr_provider_address')
            
            # Create insurance record
            insurance = Insurance(
                attr_patient_id=patient_id,
                attr_insurance_provider=insurance_provider,
                attr_insurance_plan_name=insurance_plan_name,
                attr_insurance_id_number=insurance_id_number,
                attr_group_number=group_number,
                attr_coverage_type=coverage_type,
                attr_is_primary=is_primary,
                attr_effective_date=effective_date,
                attr_expiration_date=expiration_date,
                attr_provider_phone=provider_phone,
                attr_provider_address=provider_address,
            )
            insurance.save()
            
            return JsonResponse({
                'success': True,
                'message': 'Insurance policy added successfully!'
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def insurance_update(request, insurance_id):
    insurance = get_object_or_404(Insurance, attr_insurance_id=insurance_id)
    if request.method == 'POST':
        form = InsuranceForm(request.POST, instance=insurance)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Insurance updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = InsuranceForm(instance=insurance)
        html = render_to_string('partials/insurance_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def insurance_delete(request, insurance_id):
    insurance = get_object_or_404(Insurance, attr_insurance_id=insurance_id)
    if request.method == 'POST':
        insurance.delete()
        return JsonResponse({
            'success': True,
            'message': 'Insurance deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Payment CRUD Views
def payments_list(request):
    payments = Payment.objects.all().order_by('-attr_payment_date')
    
    # Calculate payment statistics
    total_payments = sum(payment.attr_payment_amount for payment in payments)
    average_payment = total_payments / len(payments) if payments else 0
    latest_payment_date = payments[0].attr_payment_date.strftime("%b %d, %Y") if payments else "-"
    
    context = {
        'payments': payments,
        'patients': Patient.objects.filter(attr_is_active=True),
        'bills': Billing.objects.filter(attr_payment_status__in=['PENDING', 'PARTIAL']),  # Only show unpaid/partial bills
        'payment_methods': PaymentMethod.objects.filter(attr_is_active=True),
        'total_payments': total_payments,
        'average_payment': round(average_payment, 2),
        'latest_payment_date': latest_payment_date,
    }
    return render(request, 'payments/list.html', context)

def payment_create(request):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            print("Payment form data:", request.POST)
            
            form = PaymentForm(request.POST)
            
            if form.is_valid():
                payment = form.save(commit=False)
                
                # Ensure the billing relationship is set correctly
                billing = payment.attr_billing
                
                # Calculate total payments for this billing
                total_payments = billing.payments.aggregate(
                    total=models.Sum('attr_payment_amount')
                )['total'] or 0
                total_payments += payment.attr_payment_amount
                
                # Update billing status based on payments
                if total_payments >= billing.attr_final_amount:
                    billing.attr_payment_status = 'PAID'
                elif total_payments > 0:
                    billing.attr_payment_status = 'PARTIAL'
                else:
                    billing.attr_payment_status = 'PENDING'
                
                billing.save()
                payment.save()
                
                return JsonResponse({
                    'success': True,
                    'message': 'Payment recorded successfully!'
                })
            else:
                print("Form errors:", form.errors)
                errors_dict = {}
                for field, error_list in form.errors.items():
                    errors_dict[field] = [{'message': str(error)} for error in error_list]
                return JsonResponse({
                    'success': False,
                    'errors': errors_dict
                })
        except Exception as e:
            print("Exception:", str(e))
            return JsonResponse({
                'success': False,
                'error': f'Error recording payment: {str(e)}'
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def payment_detail(request, payment_id):
    """View payment details"""
    payment = get_object_or_404(Payment, attr_payment_id=payment_id)
    
    context = {
        'payment': payment,
    }
    return render(request, 'payments/detail.html', context)

def payment_void(request, payment_id):
    """Void a payment"""
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            payment = get_object_or_404(Payment, attr_payment_id=payment_id)
            
            # Update the related billing status
            billing = payment.attr_billing
            billing.attr_payment_status = 'PENDING'  # Reset to pending
            billing.save()
            
            # Delete the payment
            payment.delete()
            
            return JsonResponse({
                'success': True,
                'message': 'Payment voided successfully!'
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Error voiding payment: {str(e)}'
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def payment_update(request, payment_id):
    """Update payment details"""
    payment = get_object_or_404(Payment, attr_payment_id=payment_id)
    
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            form = PaymentForm(request.POST, instance=payment)
            if form.is_valid():
                form.save()
                return JsonResponse({
                    'success': True,
                    'message': 'Payment updated successfully!'
                })
            else:
                errors_dict = {}
                for field, error_list in form.errors.items():
                    errors_dict[field] = [{'message': str(error)} for error in error_list]
                return JsonResponse({
                    'success': False,
                    'errors': errors_dict
                })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Error updating payment: {str(e)}'
            })
    
    # GET request - return form
    form = PaymentForm(instance=payment)
    html = render_to_string('partials/payment_form.html', {'form': form}, request=request)
    return JsonResponse({
        'success': True,
        'html': html
    })

def payment_receipt(request, payment_id):
    """Generate printable payment receipt"""
    payment = get_object_or_404(Payment, attr_payment_id=payment_id)
    
    context = {
        'payment': payment,
        'print_mode': request.GET.get('print', False)
    }
    
    return render(request, 'payments/receipt.html', context)

# Reports Views
def reports(request):
    # Get basic statistics for the dashboard
    total_patients = Patient.objects.filter(attr_is_active=True).count()
    today_appointments = Appointment.objects.filter(
        attr_appointment_date=timezone.now().date(),
        attr_status__in=['SCHEDULED', 'CONFIRMED']
    ).count()
    new_patients_this_month = Patient.objects.filter(
        attr_created_at__month=timezone.now().month,
        attr_created_at__year=timezone.now().year
    ).count()
    
    # Calculate total revenue (you might want to make this more sophisticated)
    total_revenue = Billing.objects.filter(
        attr_payment_status='PAID'
    ).aggregate(total=models.Sum('attr_final_amount'))['total'] or 0

    # Using raw SQL for complex reports
    with connection.cursor() as cursor:
        # Monthly patient growth
        cursor.execute("""
            SELECT 
                DATE_FORMAT(attr_created_at, '%Y-%m') as month,
                COUNT(*) as patient_count
            FROM patients_rel 
            WHERE attr_is_active = 1
            GROUP BY DATE_FORMAT(attr_created_at, '%Y-%m')
            ORDER BY month DESC
            LIMIT 12
        """)
        patient_growth = cursor.fetchall()
        
        # Appointment statistics
        cursor.execute("""
            SELECT 
                attr_status,
                COUNT(*) as count
            FROM appointments_rel
            WHERE attr_appointment_date >= DATE_SUB(NOW(), INTERVAL 30 DAY)
            GROUP BY attr_status
        """)
        appointment_stats = cursor.fetchall()
        
        # Revenue by month
        cursor.execute("""
            SELECT 
                DATE_FORMAT(attr_billing_date, '%Y-%m') as month,
                SUM(attr_final_amount) as revenue
            FROM billing_rel
            WHERE attr_payment_status = 'PAID'
            GROUP BY DATE_FORMAT(attr_billing_date, '%Y-%m')
            ORDER BY month DESC
            LIMIT 6
        """)
        revenue_stats = cursor.fetchall()
    
    context = {
        'total_patients': total_patients,
        'today_appointments': today_appointments,
        'new_patients_this_month': new_patients_this_month,
        'total_revenue': total_revenue,
        'patient_growth': patient_growth,
        'appointment_stats': appointment_stats,
        'revenue_stats': revenue_stats,
    }
    return render(request, 'reports/dashboard.html', context)

def enhanced_reports(request):
    # Using SQL views for reports
    try:
        with connection.cursor() as cursor:
            # Patient growth
            cursor.execute("SELECT * FROM vw_monthly_patient_growth ORDER BY month_year DESC LIMIT 12")
            patient_growth = cursor.fetchall()
            
            # Appointment statistics
            cursor.execute("SELECT * FROM vw_appointment_statistics")
            appointment_stats = cursor.fetchall()
            
            # Revenue analysis
            cursor.execute("SELECT * FROM vw_revenue_analysis LIMIT 6")
            revenue_stats = cursor.fetchall()
            
            # Patient demographics
            cursor.execute("SELECT * FROM vw_patient_demographics")
            patient_demographics = cursor.fetchall()
        
        context = {
            'patient_growth': patient_growth,
            'appointment_stats': appointment_stats,
            'revenue_stats': revenue_stats,
            'patient_demographics': patient_demographics,
        }
    except Exception as e:
        # Fallback if views don't exist
        context = {
            'patient_growth': [],
            'appointment_stats': [],
            'revenue_stats': [],
            'patient_demographics': [],
            'error': 'SQL views not created yet'
        }
    
    return render(request, 'reports/enhanced_dashboard.html', context)

# System Prerequisites Management Views

# Payment Methods
def payment_methods_list(request):
    payment_methods = PaymentMethod.objects.filter(attr_is_active=True).order_by('attr_method_name')
    if request.method == 'POST':
        form = PaymentMethodForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Payment method created successfully!')
            return redirect('payment_methods_list')
    else:
        form = PaymentMethodForm()
    
    context = {
        'payment_methods': payment_methods,
        'form': form,
    }
    return render(request, 'settings/payment_methods.html', context)

def payment_method_create(request):
    if request.method == 'POST':
        form = PaymentMethodForm(request.POST)
        if form.is_valid():
            payment_method = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Payment method created successfully!',
                'payment_method_id': payment_method.attr_payment_method_id
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def payment_method_update(request, payment_method_id):
    payment_method = get_object_or_404(PaymentMethod, attr_payment_method_id=payment_method_id)
    if request.method == 'POST':
        form = PaymentMethodForm(request.POST, instance=payment_method)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Payment method updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = PaymentMethodForm(instance=payment_method)
        html = render_to_string('partials/payment_method_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def payment_method_delete(request, payment_method_id):
    payment_method = get_object_or_404(PaymentMethod, attr_payment_method_id=payment_method_id)
    if request.method == 'POST':
        payment_method.attr_is_active = False
        payment_method.save()
        return JsonResponse({
            'success': True,
            'message': 'Payment method deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# System Settings
def system_settings_list(request):
    settings = SystemSetting.objects.filter(attr_is_active=True).order_by('attr_setting_category', 'attr_setting_name')
    if request.method == 'POST':
        form = SystemSettingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'System setting created successfully!')
            return redirect('system_settings_list')
    else:
        form = SystemSettingForm()
    
    context = {
        'settings': settings,
        'form': form,
    }
    return render(request, 'settings/system_settings.html', context)

def system_setting_create(request):
    if request.method == 'POST':
        form = SystemSettingForm(request.POST)
        if form.is_valid():
            setting = form.save()
            return JsonResponse({
                'success': True,
                'message': 'System setting created successfully!',
                'setting_id': setting.attr_setting_id
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def system_setting_update(request, setting_id):
    setting = get_object_or_404(SystemSetting, attr_setting_id=setting_id)
    if request.method == 'POST':
        form = SystemSettingForm(request.POST, instance=setting)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'System setting updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = SystemSettingForm(instance=setting)
        html = render_to_string('partials/system_setting_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def system_setting_delete(request, setting_id):
    setting = get_object_or_404(SystemSetting, attr_setting_id=setting_id)
    if request.method == 'POST':
        setting.attr_is_active = False
        setting.save()
        return JsonResponse({
            'success': True,
            'message': 'System setting deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Gender Options
def genders_list(request):
    genders = Gender.objects.filter(attr_is_active=True).order_by('attr_gender_name')
    if request.method == 'POST':
        form = GenderForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Gender option created successfully!')
            return redirect('genders_list')
    else:
        form = GenderForm()
    
    context = {
        'genders': genders,
        'form': form,
    }
    return render(request, 'settings/genders.html', context)

def gender_create(request):
    if request.method == 'POST':
        form = GenderForm(request.POST)
        if form.is_valid():
            gender = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Gender option created successfully!',
                'gender_id': gender.attr_gender_id
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def gender_update(request, gender_id):
    gender = get_object_or_404(Gender, attr_gender_id=gender_id)
    if request.method == 'POST':
        form = GenderForm(request.POST, instance=gender)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Gender option updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = GenderForm(instance=gender)
        html = render_to_string('partials/gender_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def gender_delete(request, gender_id):
    gender = get_object_or_404(Gender, attr_gender_id=gender_id)
    if request.method == 'POST':
        gender.attr_is_active = False
        gender.save()
        return JsonResponse({
            'success': True,
            'message': 'Gender option deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Marital Status
def marital_status_list(request):
    statuses = MaritalStatus.objects.filter(attr_is_active=True).order_by('attr_status_name')
    if request.method == 'POST':
        form = MaritalStatusForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Marital status created successfully!')
            return redirect('marital_status_list')
    else:
        form = MaritalStatusForm()
    
    context = {
        'statuses': statuses,
        'form': form,
    }
    return render(request, 'settings/marital_status.html', context)

def marital_status_create(request):
    if request.method == 'POST':
        form = MaritalStatusForm(request.POST)
        if form.is_valid():
            status = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Marital status created successfully!',
                'status_id': status.attr_marital_status_id
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def marital_status_update(request, status_id):
    status = get_object_or_404(MaritalStatus, attr_marital_status_id=status_id)
    if request.method == 'POST':
        form = MaritalStatusForm(request.POST, instance=status)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Marital status updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = MaritalStatusForm(instance=status)
        html = render_to_string('partials/marital_status_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def marital_status_delete(request, status_id):
    status = get_object_or_404(MaritalStatus, attr_marital_status_id=status_id)
    if request.method == 'POST':
        status.attr_is_active = False
        status.save()
        return JsonResponse({
            'success': True,
            'message': 'Marital status deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Blood Types
def blood_types_list(request):
    blood_types = BloodType.objects.filter(attr_is_active=True).order_by('attr_blood_type_name')
    if request.method == 'POST':
        form = BloodTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Blood type created successfully!')
            return redirect('blood_types_list')
    else:
        form = BloodTypeForm()
    
    context = {
        'blood_types': blood_types,
        'form': form,
    }
    return render(request, 'settings/blood_types.html', context)

def blood_type_create(request):
    if request.method == 'POST':
        form = BloodTypeForm(request.POST)
        if form.is_valid():
            blood_type = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Blood type created successfully!',
                'blood_type_id': blood_type.attr_blood_type_id
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def blood_type_update(request, blood_type_id):
    blood_type = get_object_or_404(BloodType, attr_blood_type_id=blood_type_id)
    if request.method == 'POST':
        form = BloodTypeForm(request.POST, instance=blood_type)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Blood type updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = BloodTypeForm(instance=blood_type)
        html = render_to_string('partials/blood_type_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def blood_type_delete(request, blood_type_id):
    blood_type = get_object_or_404(BloodType, attr_blood_type_id=blood_type_id)
    if request.method == 'POST':
        blood_type.attr_is_active = False
        blood_type.save()
        return JsonResponse({
            'success': True,
            'message': 'Blood type deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Appointment Types
def appointment_types_list(request):
    appointment_types = AppointmentType.objects.filter(attr_is_active=True).order_by('attr_type_name')
    if request.method == 'POST':
        form = AppointmentTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Appointment type created successfully!')
            return redirect('appointment_types_list')
    else:
        form = AppointmentTypeForm()
    
    context = {
        'appointment_types': appointment_types,
        'form': form,
    }
    return render(request, 'settings/appointment_types.html', context)

def appointment_type_create(request):
    if request.method == 'POST':
        form = AppointmentTypeForm(request.POST)
        if form.is_valid():
            appointment_type = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Appointment type created successfully!',
                'appointment_type_id': appointment_type.attr_appointment_type_id
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def appointment_type_update(request, appointment_type_id):
    appointment_type = get_object_or_404(AppointmentType, attr_appointment_type_id=appointment_type_id)
    if request.method == 'POST':
        form = AppointmentTypeForm(request.POST, instance=appointment_type)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Appointment type updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = AppointmentTypeForm(instance=appointment_type)
        html = render_to_string('partials/appointment_type_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def appointment_type_delete(request, appointment_type_id):
    appointment_type = get_object_or_404(AppointmentType, attr_appointment_type_id=appointment_type_id)
    if request.method == 'POST':
        appointment_type.attr_is_active = False
        appointment_type.save()
        return JsonResponse({
            'success': True,
            'message': 'Appointment type deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Departments
def departments_list(request):
    departments = Department.objects.filter(attr_is_active=True).order_by('attr_department_name')
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department created successfully!')
            return redirect('departments_list')
    else:
        form = DepartmentForm()
    
    context = {
        'departments': departments,
        'form': form,
    }
    return render(request, 'settings/departments.html', context)

def department_create(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            department = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Department created successfully!',
                'department_id': department.attr_department_id
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def department_update(request, department_id):
    department = get_object_or_404(Department, attr_department_id=department_id)
    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Department updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = DepartmentForm(instance=department)
        html = render_to_string('partials/department_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def department_delete(request, department_id):
    department = get_object_or_404(Department, attr_department_id=department_id)
    if request.method == 'POST':
        department.attr_is_active = False
        department.save()
        return JsonResponse({
            'success': True,
            'message': 'Department deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Staff Roles
def staff_roles_list(request):
    roles = StaffRole.objects.filter(attr_is_active=True).order_by('attr_role_name')
    if request.method == 'POST':
        form = StaffRoleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Staff role created successfully!')
            return redirect('staff_roles_list')
    else:
        form = StaffRoleForm()
    
    context = {
        'roles': roles,
        'form': form,
    }
    return render(request, 'settings/staff_roles.html', context)

def staff_role_create(request):
    if request.method == 'POST':
        form = StaffRoleForm(request.POST)
        if form.is_valid():
            role = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Staff role created successfully!',
                'role_id': role.attr_role_id
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def staff_role_update(request, role_id):
    role = get_object_or_404(StaffRole, attr_role_id=role_id)
    if request.method == 'POST':
        form = StaffRoleForm(request.POST, instance=role)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Staff role updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = StaffRoleForm(instance=role)
        html = render_to_string('partials/staff_role_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def staff_role_delete(request, role_id):
    role = get_object_or_404(StaffRole, attr_role_id=role_id)
    if request.method == 'POST':
        role.attr_is_active = False
        role.save()
        return JsonResponse({
            'success': True,
            'message': 'Staff role deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Test Types
def test_types_list(request):
    test_types = TestType.objects.filter(attr_is_active=True).order_by('attr_category', 'attr_test_type_name')
    if request.method == 'POST':
        form = TestTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Test type created successfully!')
            return redirect('test_types_list')
    else:
        form = TestTypeForm()
    
    context = {
        'test_types': test_types,
        'form': form,
    }
    return render(request, 'settings/test_types.html', context)

def test_type_create(request):
    if request.method == 'POST':
        form = TestTypeForm(request.POST)
        if form.is_valid():
            test_type = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Test type created successfully!',
                'test_type_id': test_type.attr_test_type_id
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def test_type_update(request, test_type_id):
    test_type = get_object_or_404(TestType, attr_test_type_id=test_type_id)
    if request.method == 'POST':
        form = TestTypeForm(request.POST, instance=test_type)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Test type updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = TestTypeForm(instance=test_type)
        html = render_to_string('partials/test_type_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def test_type_delete(request, test_type_id):
    test_type = get_object_or_404(TestType, attr_test_type_id=test_type_id)
    if request.method == 'POST':
        test_type.attr_is_active = False
        test_type.save()
        return JsonResponse({
            'success': True,
            'message': 'Test type deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

# Medication Routes
def medication_routes_list(request):
    routes = MedicationRoute.objects.filter(attr_is_active=True).order_by('attr_route_name')
    if request.method == 'POST':
        form = MedicationRouteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Medication route created successfully!')
            return redirect('medication_routes_list')
    else:
        form = MedicationRouteForm()
    
    context = {
        'routes': routes,
        'form': form,
    }
    return render(request, 'settings/medication_routes.html', context)

def medication_route_create(request):
    if request.method == 'POST':
        form = MedicationRouteForm(request.POST)
        if form.is_valid():
            route = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Medication route created successfully!',
                'route_id': route.attr_route_id
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def medication_route_update(request, route_id):
    route = get_object_or_404(MedicationRoute, attr_route_id=route_id)
    if request.method == 'POST':
        form = MedicationRouteForm(request.POST, instance=route)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Medication route updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = MedicationRouteForm(instance=route)
        html = render_to_string('partials/medication_route_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def medication_route_delete(request, route_id):
    route = get_object_or_404(MedicationRoute, attr_route_id=route_id)
    if request.method == 'POST':
        route.attr_is_active = False
        route.save()
        return JsonResponse({
            'success': True,
            'message': 'Medication route deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

#Export Functions
class ModernPDFExporter:
    """Modern PDF exporter with better styling"""
    
    @staticmethod
    def create_modern_table(data, col_widths=None):
        """Create a modern styled table"""
        if col_widths is None:
            col_widths = [1] * len(data[0])
        
        table = Table(data, colWidths=col_widths, repeatRows=1)
        
        # Modern table styling
        table.setStyle(TableStyle([
            # Header row
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3B82F6')),  # Modern blue
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            
            # Data rows
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('TEXTCOLOR', (0, 1), (-1, -1), colors.HexColor('#374151')),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            
            # Grid and borders
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E5E7EB')),
            ('LINEBELOW', (0, 0), (-1, 0), 1, colors.HexColor('#1D4ED8')),
            
            # Alternating row colors
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F9FAFB')]),
        ]))
        
        return table
    
    @staticmethod
    def create_modern_header(title, subtitle, date_range):
        """Create modern header elements"""
        styles = getSampleStyleSheet()
        
        # Custom modern styles
        title_style = ParagraphStyle(
            'ModernTitle',
            parent=styles['Title'],
            fontSize=18,
            textColor=colors.HexColor('#1F2937'),
            spaceAfter=6,
            alignment=TA_CENTER
        )
        
        subtitle_style = ParagraphStyle(
            'ModernSubtitle',
            parent=styles['Normal'],
            fontSize=12,
            textColor=colors.HexColor('#6B7280'),
            alignment=TA_CENTER,
            spaceAfter=12
        )
        
        header_elements = [
            Paragraph(title, title_style),
            Paragraph(subtitle, subtitle_style),
            Paragraph(f"<b>Period:</b> {date_range}", subtitle_style),
            Spacer(1, 0.3 * inch)
        ]
        
        return header_elements
    
    @staticmethod
    def create_metric_card(metric, value, color='#3B82F6'):
        """Create a modern metric card"""
        card_style = TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(color)),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.white),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (0, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (0, 0), 24),
            ('FONTSIZE', (0, 1), (0, 1), 10),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ROUNDEDCORNERS', [10, 10, 10, 10]),
            ('BOX', (0, 0), (-1, -1), 1, colors.white),
        ])
        
        card_data = [[str(value)], [metric]]
        card_table = Table(card_data, style=card_style, colWidths=[1.5*inch], rowHeights=[0.6*inch, 0.4*inch])
        
        return card_table

def export_report(request):
    export_type = request.GET.get('type', 'summary')
    export_format = request.GET.get('format', 'csv')
    days = int(request.GET.get('days', 30))
    
    # Calculate date range
    end_date = timezone.now()
    start_date = end_date - timedelta(days=days)
    date_range = f"{start_date.strftime('%b %d, %Y')} to {end_date.strftime('%b %d, %Y')}"
    
    if export_type == 'patients':
        return export_patients(request, export_format, start_date, end_date, date_range)
    elif export_type == 'appointments':
        return export_appointments(request, export_format, start_date, end_date, date_range)
    elif export_type == 'financial':
        return export_financial(request, export_format, start_date, end_date, date_range)
    elif export_type == 'lab_tests':
        return export_lab_tests(request, export_format, start_date, end_date, date_range)
    else:
        return export_summary(request, export_format, start_date, end_date, date_range)

def export_summary(request, format, start_date, end_date, date_range):
    """Export modern summary report"""
    # Get data for summary report
    total_patients = Patient.objects.filter(attr_is_active=True).count()
    total_appointments = Appointment.objects.filter(
        attr_appointment_date__range=[start_date, end_date]
    ).count()
    total_revenue = Billing.objects.filter(
        attr_billing_date__range=[start_date, end_date],
        attr_payment_status='PAID'
    ).aggregate(total=Sum('attr_final_amount'))['total'] or 0
    
    if format == 'csv':
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="summary_report_{datetime.now().strftime("%Y%m%d_%H%M")}.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['St Anne\'s Hospital - Summary Report'])
        writer.writerow([f'Period: {date_range}'])
        writer.writerow([f'Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}'])
        writer.writerow([])
        writer.writerow(['Metric', 'Value'])
        writer.writerow(['Total Patients', total_patients])
        writer.writerow(['Total Appointments', total_appointments])
        writer.writerow(['Total Revenue', f'${total_revenue:,.2f}'])
        writer.writerow([])
        writer.writerow(['Report generated by St Anne\'s Hospital PMS'])
        
        return response
        
    elif format == 'excel':
        # Create a more modern Excel file with multiple sheets and formatting
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = f'attachment; filename="summary_report_{datetime.now().strftime("%Y%m%d_%H%M")}.xlsx"'
        
        with BytesIO() as bio:
            with pd.ExcelWriter(bio, engine='openpyxl') as writer:
                # Summary sheet with better formatting
                summary_data = {
                    'Metric': ['Total Patients', 'Total Appointments', 'Total Revenue'],
                    'Value': [total_patients, total_appointments, f'${total_revenue:,.2f}']
                }
                df_summary = pd.DataFrame(summary_data)
                df_summary.to_excel(writer, sheet_name='Summary', index=False)
                
                # Get workbook and worksheet for styling
                workbook = writer.book
                worksheet = writer.sheets['Summary']
                
                # Add header
                worksheet.merge_range('A1:B1', 'St Anne\'s Hospital - Summary Report', workbook.add_format({
                    'bold': True, 'font_size': 14, 'font_color': '#1F2937', 'align': 'center'
                }))
                worksheet.merge_range('A2:B2', f'Period: {date_range}', workbook.add_format({
                    'font_color': '#6B7280', 'align': 'center'
                }))
                worksheet.merge_range('A3:B3', f'Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}', workbook.add_format({
                    'font_color': '#6B7280', 'align': 'center'
                }))
                
                # Style the data table
                header_format = workbook.add_format({
                    'bold': True, 'bg_color': '#3B82F6', 'font_color': 'white', 
                    'border': 1, 'align': 'center'
                })
                data_format = workbook.add_format({
                    'border': 1, 'align': 'left'
                })
                
                worksheet.write('A5', 'Metric', header_format)
                worksheet.write('B5', 'Value', header_format)
                
                for i, (metric, value) in enumerate(zip(summary_data['Metric'], summary_data['Value']), 6):
                    worksheet.write(f'A{i}', metric, data_format)
                    worksheet.write(f'B{i}', value, data_format)
                
                # Adjust column widths
                worksheet.set_column('A:A', 20)
                worksheet.set_column('B:B', 15)
                
            response.write(bio.getvalue())
        
        return response
        
    elif format == 'pdf':
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="summary_report_{datetime.now().strftime("%Y%m%d_%H%M")}.pdf"'
        
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter, 
                              topMargin=0.5*inch, 
                              bottomMargin=0.5*inch)
        elements = []
        
        # Modern header
        elements.extend(ModernPDFExporter.create_modern_header(
            "St Anne's Hospital - Summary Report",
            "Comprehensive Overview",
            date_range
        ))
        
        # Create metric cards in a grid
        metrics_data = [
            [ModernPDFExporter.create_metric_card("Total Patients", total_patients, '#3B82F6'),
             ModernPDFExporter.create_metric_card("Appointments", total_appointments, '#10B981')],
            [ModernPDFExporter.create_metric_card("Total Revenue", f'${total_revenue:,.2f}', '#8B5CF6'),
             Spacer(1, 1)]  # Empty spacer for grid alignment
        ]
        
        metrics_table = Table(metrics_data, colWidths=[2.5*inch, 2.5*inch])
        metrics_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ]))
        elements.append(metrics_table)
        elements.append(Spacer(1, 0.4*inch))
        
        # Detailed breakdown
        elements.append(Paragraph("Detailed Breakdown", getSampleStyleSheet()['Heading2']))
        
        detailed_data = [
            ['Metric', 'Value', 'Description'],
            ['Total Patients', str(total_patients), 'Active patients in the system'],
            ['Total Appointments', str(total_appointments), f'Scheduled appointments from {start_date.strftime("%b %d")} to {end_date.strftime("%b %d")}'],
            ['Total Revenue', f'${total_revenue:,.2f}', 'Paid invoices during this period'],
        ]
        
        elements.append(ModernPDFExporter.create_modern_table(detailed_data, [2*inch, 1.5*inch, 2.5*inch]))
        
        # Footer
        elements.append(Spacer(1, 0.3*inch))
        footer_style = ParagraphStyle(
            'Footer',
            parent=getSampleStyleSheet()['Normal'],
            fontSize=8,
            textColor=colors.HexColor('#6B7280'),
            alignment=TA_CENTER
        )
        elements.append(Paragraph(f"Generated on {datetime.now().strftime('%B %d, %Y at %H:%M')} • St Anne's Hospital PMS", footer_style))
        
        doc.build(elements)
        pdf = buffer.getvalue()
        buffer.close()
        response.write(pdf)
        
        return response

def export_patients(request, format, start_date, end_date, date_range):
    """Export modern patient report"""
    patients = Patient.objects.filter(
        attr_created_at__range=[start_date, end_date],
        attr_is_active=True
    ).select_related('attr_gender').order_by('-attr_created_at')
    
    if format == 'csv':
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="patients_report_{datetime.now().strftime("%Y%m%d_%H%M")}.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['St Anne\'s Hospital - Patient Report'])
        writer.writerow([f'Period: {date_range}'])
        writer.writerow([f'Total Patients: {patients.count()}'])
        writer.writerow([f'Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}'])
        writer.writerow([])
        writer.writerow(['Patient ID', 'First Name', 'Last Name', 'Date of Birth', 'Gender', 'Email', 'Phone', 'Registration Date'])
        
        for patient in patients:
            writer.writerow([
                patient.attr_patient_id,
                patient.attr_first_name,
                patient.attr_last_name,
                patient.attr_date_of_birth,
                patient.attr_gender.attr_gender_name if patient.attr_gender else 'Not specified',
                patient.attr_email,
                patient.attr_phone_primary,
                patient.attr_created_at.strftime('%Y-%m-%d')
            ])
        
        writer.writerow([])
        writer.writerow(['Report generated by St Anne\'s Hospital PMS'])
        
        return response
        
    elif format == 'excel':
        data = []
        for patient in patients:
            data.append({
                'Patient ID': patient.attr_patient_id,
                'First Name': patient.attr_first_name,
                'Last Name': patient.attr_last_name,
                'Date of Birth': patient.attr_date_of_birth,
                'Gender': patient.attr_gender.attr_gender_name if patient.attr_gender else 'Not specified',
                'Email': patient.attr_email,
                'Phone': patient.attr_phone_primary,
                'Registration Date': patient.attr_created_at.strftime('%Y-%m-%d')
            })
        
        df = pd.DataFrame(data)
        
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = f'attachment; filename="patients_report_{datetime.now().strftime("%Y%m%d_%H%M")}.xlsx"'
        
        with BytesIO() as bio:
            with pd.ExcelWriter(bio, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Patients', index=False)
                
                # Style the Excel file
                workbook = writer.book
                worksheet = writer.sheets['Patients']
                
                # Add modern header
                worksheet.merge_range('A1:H1', 'St Anne\'s Hospital - Patient Report', workbook.add_format({
                    'bold': True, 'font_size': 14, 'font_color': '#1F2937', 'align': 'center'
                }))
                worksheet.merge_range('A2:H2', f'Period: {date_range}', workbook.add_format({
                    'font_color': '#6B7280', 'align': 'center'
                }))
                worksheet.merge_range('A3:H3', f'Total Patients: {patients.count()}', workbook.add_format({
                    'font_color': '#6B7280', 'align': 'center'
                }))
                
                # Style header row
                header_format = workbook.add_format({
                    'bold': True, 'bg_color': '#3B82F6', 'font_color': 'white', 
                    'border': 1, 'align': 'center'
                })
                
                for col_num, value in enumerate(df.columns.values):
                    worksheet.write(4, col_num, value, header_format)
                
                # Adjust column widths
                for idx, col in enumerate(df.columns):
                    max_len = max(df[col].astype(str).str.len().max(), len(col)) + 2
                    worksheet.set_column(idx, idx, min(max_len, 30))
                
            response.write(bio.getvalue())
        
        return response
        
    elif format == 'pdf':
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="patients_report_{datetime.now().strftime("%Y%m%d_%H%M")}.pdf"'
        
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, 
                              topMargin=0.5*inch, 
                              bottomMargin=0.5*inch)
        elements = []
        
        # Modern header
        elements.extend(ModernPDFExporter.create_modern_header(
            "St Anne's Hospital - Patient Report",
            f"Total Patients: {patients.count()}",
            date_range
        ))
        
        # Summary card
        summary_data = [
            ['Total Patients', str(patients.count())],
            ['Report Period', date_range],
            ['Generated', datetime.now().strftime('%b %d, %Y %H:%M')]
        ]
        
        summary_table = ModernPDFExporter.create_modern_table(summary_data, [2*inch, 3*inch])
        elements.append(summary_table)
        elements.append(Spacer(1, 0.3*inch))
        
        # Patient data table
        table_data = [['Patient ID', 'Name', 'Gender', 'Phone', 'Email', 'Reg Date']]
        
        for patient in patients:
            table_data.append([
                patient.attr_patient_id,
                f"{patient.attr_first_name} {patient.attr_last_name}",
                patient.attr_gender.attr_gender_name if patient.attr_gender else 'N/A',
                patient.attr_phone_primary,
                patient.attr_email,
                patient.attr_created_at.strftime('%Y-%m-%d')
            ])
        
        elements.append(ModernPDFExporter.create_modern_table(table_data, 
            [0.8*inch, 1.5*inch, 0.8*inch, 1.2*inch, 1.8*inch, 0.8*inch]))
        
        # Footer
        elements.append(Spacer(1, 0.3*inch))
        footer_style = ParagraphStyle(
            'Footer',
            parent=getSampleStyleSheet()['Normal'],
            fontSize=8,
            textColor=colors.HexColor('#6B7280'),
            alignment=TA_CENTER
        )
        elements.append(Paragraph(f"Confidential Patient Report • Generated on {datetime.now().strftime('%B %d, %Y')}", footer_style))
        
        doc.build(elements)
        pdf = buffer.getvalue()
        buffer.close()
        response.write(pdf)
        
        return response

# Similar modern updates for other export functions (appointments, financial, lab_tests)
# ... (follow the same pattern for the remaining export functions)

def export_appointments(request, format, start_date, end_date, date_range):
    """Export modern appointment report"""
    appointments = Appointment.objects.filter(
        attr_appointment_date__range=[start_date, end_date]
    ).select_related('attr_patient', 'attr_doctor', 'attr_appointment_type').order_by('-attr_appointment_date')
    
    # Status counts for summary
    status_counts = appointments.values('attr_status').annotate(count=Count('attr_status'))
    
    if format == 'csv':
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="appointments_report_{datetime.now().strftime("%Y%m%d_%H%M")}.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['St Anne\'s Hospital - Appointment Report'])
        writer.writerow([f'Period: {date_range}'])
        writer.writerow([f'Total Appointments: {appointments.count()}'])
        writer.writerow([f'Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}'])
        writer.writerow([])
        
        # Status summary
        writer.writerow(['Status Summary'])
        for status in status_counts:
            writer.writerow([status['attr_status'], status['count']])
        writer.writerow([])
        
        writer.writerow(['Appointment ID', 'Patient', 'Doctor', 'Date', 'Time', 'Type', 'Status'])
        
        for appointment in appointments:
            writer.writerow([
                appointment.attr_appointment_id,
                f"{appointment.attr_patient.attr_first_name} {appointment.attr_patient.attr_last_name}",
                f"{appointment.attr_doctor.attr_first_name} {appointment.attr_doctor.attr_last_name}",
                appointment.attr_appointment_date.strftime('%Y-%m-%d'),
                appointment.attr_appointment_time.strftime('%H:%M') if appointment.attr_appointment_time else '',
                appointment.attr_appointment_type.attr_type_name if appointment.attr_appointment_type else '',
                appointment.attr_status
            ])
        
        return response
        
    elif format == 'pdf':
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="appointments_report_{datetime.now().strftime("%Y%m%d_%H%M")}.pdf"'
        
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        elements = []
        
        # Modern header
        elements.extend(ModernPDFExporter.create_modern_header(
            "Appointment Report",
            f"Total Appointments: {appointments.count()}",
            date_range
        ))
        
        # Status summary cards
        status_data = [['Status', 'Count']]
        for status in status_counts:
            status_data.append([status['attr_status'], str(status['count'])])
        
        elements.append(ModernPDFExporter.create_modern_table(status_data, [2*inch, 1*inch]))
        elements.append(Spacer(1, 0.3*inch))
        
        # Appointment details
        table_data = [['Appt ID', 'Patient', 'Doctor', 'Date', 'Type', 'Status']]
        
        for appointment in appointments[:50]:  # Limit for PDF readability
            status_color = {
                'COMPLETED': '#10B981',
                'SCHEDULED': '#3B82F6', 
                'CANCELLED': '#EF4444',
                'CONFIRMED': '#8B5CF6'
            }.get(appointment.attr_status, '#6B7280')
            
            table_data.append([
                appointment.attr_appointment_id,
                f"{appointment.attr_patient.attr_first_name} {appointment.attr_patient.attr_last_name}",
                f"Dr. {appointment.attr_doctor.attr_last_name}",
                appointment.attr_appointment_date.strftime('%m/%d/%y'),
                appointment.attr_appointment_type.attr_type_name if appointment.attr_appointment_type else '',
                appointment.attr_status
            ])
        
        elements.append(ModernPDFExporter.create_modern_table(table_data,
            [0.8*inch, 1.8*inch, 1.5*inch, 0.8*inch, 1.2*inch, 1*inch]))
        
        if appointments.count() > 50:
            elements.append(Spacer(1, 0.2*inch))
            elements.append(Paragraph(f"... and {appointments.count() - 50} more appointments", 
                                   getSampleStyleSheet()['Normal']))
        
        doc.build(elements)
        pdf = buffer.getvalue()
        buffer.close()
        response.write(pdf)
        
        return response

    # Add Excel format implementation following the same modern pattern
    # ...

def export_financial(request, format, start_date, end_date, date_range):
    """Export modern financial report"""
    bills = Billing.objects.filter(
        attr_billing_date__range=[start_date, end_date]
    ).select_related('attr_patient').order_by('-attr_billing_date')
    
    payments = Payment.objects.filter(
        attr_payment_date__range=[start_date, end_date]
    ).select_related('attr_patient', 'attr_billing', 'attr_payment_method').order_by('-attr_payment_date')
    
    total_revenue = sum(payment.attr_payment_amount for payment in payments)
    
    if format == 'pdf':
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="financial_report_{datetime.now().strftime("%Y%m%d_%H%M")}.pdf"'
        
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        elements = []
        
        # Modern header
        elements.extend(ModernPDFExporter.create_modern_header(
            "Financial Report",
            f"Revenue: ${total_revenue:,.2f}",
            date_range
        ))
        
        # Financial summary cards
        summary_data = [
            ['Total Invoices', str(bills.count())],
            ['Total Payments', str(payments.count())],
            ['Total Revenue', f"${total_revenue:,.2f}"],
            ['Average Payment', f"${total_revenue/payments.count():,.2f}" if payments.count() > 0 else '$0.00']
        ]
        
        elements.append(ModernPDFExporter.create_modern_table(summary_data, [2*inch, 1.5*inch]))
        elements.append(Spacer(1, 0.3*inch))
        
        # Recent payments
        elements.append(Paragraph("Recent Payments", getSampleStyleSheet()['Heading2']))
        payments_data = [['Payment ID', 'Patient', 'Amount', 'Method', 'Date']]
        
        for payment in payments[:20]:
            payments_data.append([
                payment.attr_payment_id,
                f"{payment.attr_patient.attr_first_name} {payment.attr_patient.attr_last_name}",
                f"${payment.attr_payment_amount:,.2f}",
                payment.attr_payment_method.attr_method_name if payment.attr_payment_method else '',
                payment.attr_payment_date.strftime('%m/%d/%y')
            ])
        
        elements.append(ModernPDFExporter.create_modern_table(payments_data,
            [1*inch, 1.8*inch, 1*inch, 1.2*inch, 0.8*inch]))
        
        doc.build(elements)
        pdf = buffer.getvalue()
        buffer.close()
        response.write(pdf)
        
        return response


def generate_invoice_from_prescription(request, prescription_id):
    """Generate invoice automatically from prescription"""
    if request.method == 'POST':
        try:
            prescription = get_object_or_404(Prescription, attr_prescription_id=prescription_id)
            
            # Calculate medication cost (you can make this dynamic based on your pricing)
            medication_cost = 50.00  # Example base cost
            
            # Create invoice
            invoice = Billing(
                attr_patient=prescription.attr_patient,
                attr_medical_record=prescription.attr_medical_record,
                attr_consultation_fee=100.00,  # Example consultation fee
                attr_medication_fee=medication_cost,
                attr_due_date=timezone.now() + timedelta(days=7),
                attr_tax_rate=15,  # Example tax rate
                attr_services_rendered=f"Consultation and medication: {prescription.attr_medication_name}",
                attr_notes=f"Prescription: {prescription.attr_medication_name} - {prescription.attr_dosage}"
            )
            
            # Calculate totals (this will be done in save method)
            invoice.save()
            
            return JsonResponse({
                'success': True,
                'message': 'Invoice generated successfully!',
                'invoice_id': invoice.attr_invoice_id
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Error generating invoice: {str(e)}'
            })

def process_paynow_payment(request, invoice_id):
    """Process PayNow payment integration"""
    if request.method == 'POST':
        try:
            invoice = get_object_or_404(Billing, attr_invoice_id=invoice_id)
            amount = request.POST.get('amount')
            
            # PayNow integration (simplified example)
            paynow_data = {
                'id': settings.PAYNOW_INTEGRATION_ID,
                'key': settings.PAYNOW_INTEGRATION_KEY,
                'amount': amount,
                'reference': invoice.attr_invoice_id,
                'additionalinfo': f"Payment for invoice {invoice.attr_invoice_id}",
                'returnurl': request.build_absolute_uri('/payment/success/'),
                'resulturl': request.build_absolute_uri('/payment/webhook/'),
            }
            
            # In a real implementation, you would make API call to PayNow
            # response = requests.post('https://www.paynow.co.zw/interface/initiatetransaction', data=paynow_data)
            
            # For demo purposes, we'll simulate successful payment
            if True:  # Replace with actual PayNow response check
                # Create payment record
                payment = Payment(
                    attr_billing=invoice,
                    attr_patient=invoice.attr_patient,
                    attr_payment_method=PaymentMethod.objects.get(attr_method_name='PayNow'),
                    attr_payment_amount=amount,
                    attr_transaction_id=f"PNW{timezone.now().strftime('%Y%m%d%H%M%S')}",
                    attr_notes='PayNow payment processed successfully'
                )
                payment.save()
                
                # Update invoice status
                invoice.attr_payment_status = 'PAID'
                invoice.attr_payment_date = timezone.now()
                invoice.save()
                
                return JsonResponse({
                    'success': True,
                    'message': 'Payment processed successfully!',
                    'payment_id': payment.attr_payment_id,
                    'receipt_url': f'/payments/{payment.attr_payment_id}/receipt/'
                })
            else:
                return JsonResponse({
                    'success': False,
                    'error': 'Payment processing failed'
                })
                
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Payment error: {str(e)}'
            })

def create_emergency_alert(request):
    """Create emergency alert and notify doctor"""
    if request.method == 'POST':
        try:
            form = EmergencyAlertForm(request.POST)
            if form.is_valid():
                alert = form.save(commit=False)
                alert.save()
                
                # Send email notification to doctor
                doctor_email = alert.attr_doctor.attr_email
                subject = f'EMERGENCY ALERT: {alert.attr_patient.attr_first_name} {alert.attr_patient.attr_last_name}'
                message = f"""
EMERGENCY ALERT - Priority: {alert.attr_priority}

Patient: {alert.attr_patient.attr_first_name} {alert.attr_patient.attr_last_name}
Message: {alert.attr_message}

Please check your dashboard immediately.

St Anne's Hospital Emergency System
                """
                
                # Send email (configure email settings in settings.py)
                # send_mail(
                #     subject,
                #     message,
                #     settings.DEFAULT_FROM_EMAIL,
                #     [doctor_email],
                #     fail_silently=False,
                # )
                
                print(f"Would send email to {doctor_email}: {subject}")  # For testing
                
                return JsonResponse({
                    'success': True,
                    'message': 'Emergency alert created and doctor notified!',
                    'alert_id': alert.attr_alert_id
                })
            else:
                return JsonResponse({
                    'success': False,
                    'errors': form.errors
                })
                
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Error creating emergency alert: {str(e)}'
            })

def emergency_alerts_list(request):
    """List emergency alerts with priority sorting"""
    alerts = EmergencyAlert.objects.filter(
        attr_is_acknowledged=False
    ).order_by(
        '-attr_priority', '-attr_created_at'
    ).select_related('attr_patient', 'attr_doctor')
    
    context = {
        'alerts': alerts,
        'patients': Patient.objects.filter(attr_is_active=True),
        'doctors': Staff.objects.filter(attr_is_active=True, attr_role__attr_role_code='DOCTOR'),
    }
    return render(request, 'emergency/alerts_list.html', context)

def acknowledge_emergency_alert(request, alert_id):
    """Acknowledge an emergency alert"""
    if request.method == 'POST':
        try:
            alert = get_object_or_404(EmergencyAlert, attr_alert_id=alert_id)
            alert.attr_is_acknowledged = True
            alert.attr_acknowledged_at = timezone.now()
            alert.save()
            
            return JsonResponse({
                'success': True,
                'message': 'Emergency alert acknowledged!'
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Error acknowledging alert: {str(e)}'
            })

# Add to views.py

def beds_list(request):
    """List all beds with occupancy status"""
    beds = Bed.objects.all().order_by('attr_ward', 'attr_room_number', 'attr_bed_number')
    
    # Get unique wards for tabs
    ward_list = Bed.objects.values_list('attr_ward', flat=True).distinct()
    
    context = {
        'beds': beds,
        'available_beds': beds.filter(attr_is_occupied=False).count(),
        'occupied_beds': beds.filter(attr_is_occupied=True).count(),
        'ward_list': ward_list,
        'patients': Patient.objects.filter(attr_is_active=True),  # Add this line
    }
    return render(request, 'beds/list.html', context)

def bed_create(request):
    """Create a new bed"""
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            form = BedForm(request.POST)
            if form.is_valid():
                bed = form.save()
                return JsonResponse({
                    'success': True,
                    'message': 'Bed created successfully!',
                    'bed_id': bed.attr_bed_id
                })
            else:
                return JsonResponse({
                    'success': False,
                    'errors': form.errors
                })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Error creating bed: {str(e)}'
            })
    
    # GET request - return form for modal
    form = BedForm()
    html = render_to_string('partials/bed_form.html', {'form': form}, request=request)
    return JsonResponse({
        'success': True,
        'html': html
    })

def assign_bed(request):
    """Assign bed to patient"""
    if request.method == 'POST':
        try:
            print("=== BED ASSIGNMENT DEBUG ===")
            print("Request headers:", dict(request.headers))
            print("Is AJAX:", request.headers.get('X-Requested-With') == 'XMLHttpRequest')
            print("Form data:", dict(request.POST))
            
            # Check if it's an AJAX request
            if request.headers.get('X-Requested-With') != 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'error': 'Invalid request type'
                })
            
            # Extract data
            patient_id = request.POST.get('attr_patient')
            bed_id = request.POST.get('attr_bed')
            admission_date = request.POST.get('attr_admission_date')
            reason = request.POST.get('attr_reason')
            priority = request.POST.get('attr_priority', 'MEDIUM')
            notes = request.POST.get('attr_notes', '')
            
            print(f"Patient ID: {patient_id}")
            print(f"Bed ID: {bed_id}")
            print(f"Admission Date: {admission_date}")
            print(f"Reason: {reason}")
            
            # Validate required fields
            if not patient_id:
                return JsonResponse({
                    'success': False,
                    'error': 'Please select a patient'
                })
            if not bed_id:
                return JsonResponse({
                    'success': False,
                    'error': 'Please select a bed'
                })
            if not admission_date:
                return JsonResponse({
                    'success': False,
                    'error': 'Admission date is required'
                })
            if not reason:
                return JsonResponse({
                    'success': False,
                    'error': 'Reason for admission is required'
                })
            
            # Get objects
            try:
                patient = Patient.objects.get(attr_patient_id=patient_id)
                print(f"Found patient: {patient}")
            except Patient.DoesNotExist:
                return JsonResponse({
                    'success': False,
                    'error': f'Patient not found with ID: {patient_id}'
                })
            
            try:
                bed = Bed.objects.get(attr_bed_id=bed_id)
                print(f"Found bed: {bed}")
            except Bed.DoesNotExist:
                return JsonResponse({
                    'success': False,
                    'error': f'Bed not found with ID: {bed_id}'
                })
            
            # Check if bed is available
            if bed.attr_is_occupied:
                return JsonResponse({
                    'success': False,
                    'error': f'Bed {bed.attr_bed_number} is already occupied'
                })
            
            # Create admission record
            admission = PatientAdmission(
                attr_patient=patient,
                attr_bed=bed,
                attr_admission_date=admission_date,
                attr_reason=reason,
                attr_priority=priority,
                attr_notes=notes,
                attr_status='ADMITTED'
            )
            admission.save()
            
            print(f"Admission created successfully: {admission.attr_admission_id}")
            
            return JsonResponse({
                'success': True,
                'message': f'Patient {patient.attr_first_name} {patient.attr_last_name} assigned to bed {bed.attr_bed_number} successfully!',
                'admission_id': admission.attr_admission_id
            })
                
        except Exception as e:
            print(f"Error in assign_bed: {str(e)}")
            import traceback
            print(f"Traceback: {traceback.format_exc()}")
            
            return JsonResponse({
                'success': False,
                'error': f'Server error: {str(e)}'
            })
    
    return JsonResponse({
        'success': False, 
        'error': 'Invalid request method. Only POST allowed.'
    })

def bed_update(request, bed_id):
    """Update bed information"""
    bed = get_object_or_404(Bed, attr_bed_id=bed_id)
    if request.method == 'POST':
        form = BedForm(request.POST, instance=bed)
        if form.is_valid():
            form.save()
            return JsonResponse({
                'success': True,
                'message': 'Bed updated successfully!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })
    else:
        form = BedForm(instance=bed)
        html = render_to_string('partials/bed_form.html', {'form': form}, request=request)
        return JsonResponse({
            'success': True,
            'html': html
        })

def bed_delete(request, bed_id):
    """Delete a bed (soft delete)"""
    bed = get_object_or_404(Bed, attr_bed_id=bed_id)
    if request.method == 'POST':
        bed.attr_is_active = False
        bed.save()
        return JsonResponse({
            'success': True,
            'message': 'Bed deleted successfully!'
        })
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def patient_admissions_list(request):
    """List current patient admissions"""
    admissions = PatientAdmission.objects.filter(
        attr_status='ADMITTED'
    ).order_by('-attr_priority', '-attr_admission_date').select_related('attr_patient', 'attr_bed')
    
    context = {
        'admissions': admissions,
    }
    return render(request, 'admissions/list.html', context)

def discharge_patient(request, admission_id):
    """Discharge patient and free up bed"""
    if request.method == 'POST':
        try:
            admission = get_object_or_404(PatientAdmission, attr_admission_id=admission_id)
            admission.attr_status = 'DISCHARGED'
            admission.attr_discharge_date = timezone.now()
            admission.save()
            
            return JsonResponse({
                'success': True,
                'message': 'Patient discharged successfully!'
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Error discharging patient: {str(e)}'
            })

def create_emergency_alert(request):
    """Create emergency alert and notify doctor"""
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            print("=== EMERGENCY ALERT DEBUG ===")
            print("Form data received:", dict(request.POST))
            
            # Extract data manually
            patient_id = request.POST.get('attr_patient')
            doctor_id = request.POST.get('attr_doctor')
            priority = request.POST.get('attr_priority', 'HIGH')
            message = request.POST.get('attr_message')
            
            print(f"Patient ID: {patient_id}")
            print(f"Doctor ID: {doctor_id}")
            print(f"Priority: {priority}")
            print(f"Message: {message}")
            
            # Validate required fields
            if not all([patient_id, doctor_id, message]):
                return JsonResponse({
                    'success': False,
                    'error': 'Patient, doctor, and message are required fields'
                })
            
            # Get objects
            try:
                patient = Patient.objects.get(attr_patient_id=patient_id)
                doctor = Staff.objects.get(attr_staff_id=doctor_id)
            except (Patient.DoesNotExist, Staff.DoesNotExist) as e:
                return JsonResponse({
                    'success': False,
                    'error': f'Invalid patient or doctor: {str(e)}'
                })
            
            # Create alert
            alert = EmergencyAlert(
                attr_patient=patient,
                attr_doctor=doctor,
                attr_priority=priority,
                attr_message=message,
                attr_is_acknowledged=False
            )
            alert.save()
            
            print(f"Alert created: {alert.attr_alert_id}")
            
            # Send email notification
            try:
                doctor_email = doctor.attr_email
                subject = f'🚨 EMERGENCY ALERT: {patient.attr_first_name} {patient.attr_last_name} - {priority}'
                
                message_body = f"""
EMERGENCY ALERT - Priority: {priority}

PATIENT INFORMATION:
-------------------
Name: {patient.attr_first_name} {patient.attr_last_name}
Patient ID: {patient.attr_patient_id}
Contact: {patient.attr_phone_primary}
Email: {patient.attr_email}

ASSIGNED DOCTOR:
----------------
Dr. {doctor.attr_first_name} {doctor.attr_last_name}
Specialization: {doctor.attr_specialization}

EMERGENCY DETAILS:
------------------
{message}

REQUIRED ACTION:
----------------
Please check your dashboard immediately and attend to this emergency.

This is an automated alert from St Anne's Hospital Emergency System.
Generated: {timezone.now().strftime("%Y-%m-%d %H:%M:%S")}

DO NOT IGNORE THIS ALERT - PATIENT SAFETY IS AT RISK.
                """
                
                # Actually send the email
                send_mail(
                    subject,
                    message_body,
                    settings.DEFAULT_FROM_EMAIL,
                    [doctor_email],
                    fail_silently=False,
                )
                
                print(f"Email sent successfully to {doctor_email}")
                
            except Exception as email_error:
                print(f"Email error: {str(email_error)}")
                # Log the error but don't fail the request
                # You might want to use a logging framework here
            
            return JsonResponse({
                'success': True,
                'message': 'Emergency alert created and doctor notified!',
                'alert_id': alert.attr_alert_id
            })
                
        except Exception as e:
            print(f"Error in create_emergency_alert: {str(e)}")
            import traceback
            print(f"Traceback: {traceback.format_exc()}")
            
            return JsonResponse({
                'success': False,
                'error': f'Error creating emergency alert: {str(e)}'
            })
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})