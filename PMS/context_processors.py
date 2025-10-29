from .models import *

def user_profile_context(request):
    if not request.user.is_authenticated:
        return {}

    user = request.user
    profile_data = {}

    try:
        staff = Staff.objects.get(attr_user=user)
        profile_data = {
            'full_name': f"{staff.attr_first_name} {staff.attr_last_name}",
            'email': staff.attr_email,
            'role': staff.attr_role.attr_role_name,
            'initials': f"{staff.attr_first_name[0]}{staff.attr_last_name[0]}".upper(),
        }
    except Staff.DoesNotExist:
        try:
            patient = Patient.objects.get(attr_user=user)
            profile_data = {
                'full_name': f"{patient.attr_first_name} {patient.attr_last_name}",
                'email': patient.attr_email,
                'role': "Patient",
                'initials': f"{patient.attr_first_name[0]}{patient.attr_last_name[0]}".upper(),
            }
        except Patient.DoesNotExist:
            pass

    return {'user_profile': profile_data}

def sidebar_context(request):
    if not request.user.is_authenticated:
        return {}
    
    context = {
        'admissions_count': PatientAdmission.objects.filter(attr_status='ADMITTED').count(),
        'available_beds_count': Bed.objects.filter(attr_is_occupied=False).count(),
        'emergency_alerts_count': EmergencyAlert.objects.filter(attr_is_acknowledged=False).count(),
    }
    
    return context