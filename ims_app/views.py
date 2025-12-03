from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from datetime import datetime, timedelta
from .models import CompanyProfile, StaffUser, Ticket
from .forms import CompanyRegistrationForm, StaffUserForm, TicketForm, TicketUpdateForm
import razorpay

def index(request):
    return render(request, 'index.html')

def pricing(request):
    return render(request, 'pricing.html')

def company_register(request):
    if request.method == 'POST':
        form = CompanyRegistrationForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['email'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            company = form.save(commit=False)
            company.user = user
            company.save()
            messages.success(request, 'Registration successful! Please select a subscription plan.')
            login(request, user)
            return redirect('pricing')
    else:
        form = CompanyRegistrationForm()
    return render(request, 'company_register.html', {'form': form})

def company_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        
        if user and hasattr(user, 'company_profile'):
            login(request, user)
            return redirect('company_dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'company_login.html')

def company_logout(request):
    logout(request)
    return redirect('index')

@login_required
def company_dashboard(request):
    if not hasattr(request.user, 'company_profile'):
        return redirect('company_login')
    
    company = request.user.company_profile
    staff_users = company.staff_users.all()
    tickets = company.tickets.all()
    
    context = {
        'company': company,
        'staff_users': staff_users,
        'tickets': tickets,
        'total_staff': staff_users.count(),
        'total_tickets': tickets.count(),
        'pending_tickets': tickets.filter(status='PENDING').count(),
    }
    return render(request, 'company_admin_dashboard.html', context)

@login_required
def create_razorpay_order(request):
    if not hasattr(request.user, 'company_profile'):
        return redirect('company_login')
    
    plan = request.GET.get('plan', '6-month')
    
    if plan == '6-month':
        amount = 499900
        duration_months = 6
    else:
        amount = 899900
        duration_months = 12
    
    client = razorpay.Client(auth=(settings.RAZORPAY_API_KEY, settings.RAZORPAY_API_SECRET))
    
    order_data = {
        'amount': amount,
        'currency': 'INR',
        'receipt': f'receipt_{plan}_{request.user.id}',
        'notes': {'plan': plan}
    }
    
    try:
        order = client.order.create(data=order_data)
        company = request.user.company_profile
        company.razorpay_order_id = order['id']
        company.save()
        
        context = {
            'order_id': order['id'],
            'amount': amount,
            'plan': plan,
            'api_key': settings.RAZORPAY_API_KEY,
            'company': company,
        }
        return render(request, 'razorpay_checkout.html', context)
    except Exception as e:
        messages.error(request, f'Payment error: {str(e)}')
        return redirect('pricing')

@login_required
def payment_success(request):
    if request.method == 'POST':
        payment_id = request.POST.get('razorpay_payment_id')
        order_id = request.POST.get('razorpay_order_id')
        signature = request.POST.get('razorpay_signature')
        plan = request.POST.get('plan')
        
        company = request.user.company_profile
        company.razorpay_payment_id = payment_id
        company.subscription_status = True
        company.subscription_type = plan
        
        if plan == '6-month':
            company.subscription_expiry = datetime.now() + timedelta(days=180)
        else:
            company.subscription_expiry = datetime.now() + timedelta(days=365)
        
        company.save()
        messages.success(request, 'Subscription activated successfully!')
        return redirect('company_dashboard')
    
    return redirect('pricing')

@login_required
def add_staff_user(request):
    if not hasattr(request.user, 'company_profile'):
        return redirect('company_login')
    
    if request.method == 'POST':
        form = StaffUserForm(request.POST)
        if form.is_valid():
            staff = form.save(commit=False)
            staff.company = request.user.company_profile
            staff.save()
            messages.success(request, 'Staff user added successfully!')
            return redirect('company_dashboard')
    else:
        form = StaffUserForm()
    
    return render(request, 'add_staff_user.html', {'form': form})

@login_required
def delete_staff_user(request, user_id):
    if not hasattr(request.user, 'company_profile'):
        return redirect('company_login')
    
    staff = get_object_or_404(StaffUser, id=user_id, company=request.user.company_profile)
    staff.delete()
    messages.success(request, 'Staff user deleted successfully!')
    return redirect('company_dashboard')

def staff_login(request):
    companies = CompanyProfile.objects.filter(subscription_status=True)
    
    if request.method == 'POST':
        company_id = request.POST.get('company')
        user_id = request.POST.get('user_id')
        password = request.POST.get('password')
        
        try:
            company = CompanyProfile.objects.get(id=company_id)
            staff = StaffUser.objects.get(company=company, user_id=user_id, password=password, is_active=True)
            
            request.session['staff_id'] = staff.id
            request.session['company_id'] = company.id
            
            if staff.role == 'EMPLOYEE':
                return redirect('employee_dashboard')
            elif staff.role == 'MANAGER':
                return redirect('manager_dashboard')
            elif staff.role == 'ISD':
                return redirect('isd_dashboard')
        except (CompanyProfile.DoesNotExist, StaffUser.DoesNotExist):
            messages.error(request, 'Invalid credentials')
    
    return render(request, 'staff_login.html', {'companies': companies})

def staff_logout(request):
    request.session.flush()
    return redirect('index')

def employee_dashboard(request):
    staff_id = request.session.get('staff_id')
    if not staff_id:
        return redirect('staff_login')
    
    staff = get_object_or_404(StaffUser, id=staff_id)
    tickets = Ticket.objects.filter(created_by=staff)
    
    if request.method == 'POST':
        form = TicketForm(request.POST, request.FILES)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.company = staff.company
            ticket.created_by = staff
            ticket.save()
            messages.success(request, 'Ticket created successfully!')
            return redirect('employee_dashboard')
    else:
        form = TicketForm()
    
    context = {
        'staff': staff,
        'tickets': tickets,
        'form': form,
    }
    return render(request, 'employee_dashboard.html', context)

def manager_dashboard(request):
    staff_id = request.session.get('staff_id')
    if not staff_id:
        return redirect('staff_login')
    
    staff = get_object_or_404(StaffUser, id=staff_id)
    tickets = Ticket.objects.filter(company=staff.company)
    isd_users = StaffUser.objects.filter(company=staff.company, role='ISD')
    
    context = {
        'staff': staff,
        'tickets': tickets,
        'isd_users': isd_users,
    }
    return render(request, 'manager_dashboard.html', context)

def isd_dashboard(request):
    staff_id = request.session.get('staff_id')
    if not staff_id:
        return redirect('staff_login')
    
    staff = get_object_or_404(StaffUser, id=staff_id)
    tickets = Ticket.objects.filter(assigned_to=staff)
    
    context = {
        'staff': staff,
        'tickets': tickets,
    }
    return render(request, 'isd_dashboard.html', context)

def assign_ticket(request, ticket_id):
    staff_id = request.session.get('staff_id')
    if not staff_id:
        return redirect('staff_login')
    
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    if request.method == 'POST':
        isd_id = request.POST.get('isd_id')
        isd = get_object_or_404(StaffUser, id=isd_id)
        ticket.assigned_to = isd
        ticket.status = 'ASSIGNED'
        ticket.save()
        messages.success(request, 'Ticket assigned successfully!')
        return redirect('manager_dashboard')
    
    return redirect('manager_dashboard')

def update_ticket(request, ticket_id):
    staff_id = request.session.get('staff_id')
    if not staff_id:
        return redirect('staff_login')
    
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    if request.method == 'POST':
        progress_notes = request.POST.get('progress_notes')
        status = request.POST.get('status')
        
        ticket.progress_notes = progress_notes
        ticket.status = status
        
        if status == 'RESOLVED':
            ticket.resolved_at = datetime.now()
        
        ticket.save()
        messages.success(request, 'Ticket updated successfully!')
        return redirect('isd_dashboard')
    
    return redirect('isd_dashboard')
