import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'it_service_mgmt_system.settings')
django.setup()

from django.contrib.auth.models import User
from ims_app.models import CompanyProfile, StaffUser
from datetime import datetime, timedelta

# Create Demo Company
print("Creating demo company...")

# Check if demo company exists
if not User.objects.filter(username='demo@company.com').exists():
    user = User.objects.create_user(
        username='demo@company.com',
        email='demo@company.com',
        password='demo123'
    )
    
    company = CompanyProfile.objects.create(
        user=user,
        company_name='Demo Tech Solutions',
        email='demo@company.com',
        phone='9876543210',
        subscription_status=True,
        subscription_type='1-year',
        subscription_expiry=datetime.now() + timedelta(days=365)
    )
    
    print(f"✓ Company created: {company.company_name}")
    print(f"  Email: demo@company.com")
    print(f"  Password: demo123")
    
    # Create Staff Users
    staff_users = [
        {
            'user_id': 'emp001',
            'password': 'emp123',
            'name': 'John Employee',
            'email': 'john@demotech.com',
            'role': 'EMPLOYEE'
        },
        {
            'user_id': 'mgr001',
            'password': 'mgr123',
            'name': 'Sarah Manager',
            'email': 'sarah@demotech.com',
            'role': 'MANAGER'
        },
        {
            'user_id': 'isd001',
            'password': 'isd123',
            'name': 'Mike ISD',
            'email': 'mike@demotech.com',
            'role': 'ISD'
        }
    ]
    
    print("\n✓ Staff users created:")
    for staff_data in staff_users:
        staff = StaffUser.objects.create(
            company=company,
            **staff_data
        )
        print(f"  {staff.role}: {staff.name}")
        print(f"    User ID: {staff.user_id}")
        print(f"    Password: {staff_data['password']}")
    
    print("\n" + "="*50)
    print("DEMO CREDENTIALS SUMMARY")
    print("="*50)
    
    print("\n📊 COMPANY LOGIN:")
    print("  Email: demo@company.com")
    print("  Password: demo123")
    
    print("\n👥 STAFF LOGIN:")
    print("  Company: Demo Tech Solutions")
    print("\n  Employee Login:")
    print("    User ID: emp001")
    print("    Password: emp123")
    
    print("\n  Manager Login:")
    print("    User ID: mgr001")
    print("    Password: mgr123")
    
    print("\n  ISD Login:")
    print("    User ID: isd001")
    print("    Password: isd123")
    
    print("\n" + "="*50)
else:
    print("Demo data already exists!")
    print("\n" + "="*50)
    print("EXISTING DEMO CREDENTIALS")
    print("="*50)
    
    print("\n📊 COMPANY LOGIN:")
    print("  Email: demo@company.com")
    print("  Password: demo123")
    
    print("\n👥 STAFF LOGIN:")
    print("  Company: Demo Tech Solutions")
    print("\n  Employee:")
    print("    User ID: emp001")
    print("    Password: emp123")
    
    print("\n  Manager:")
    print("    User ID: mgr001")
    print("    Password: mgr123")
    
    print("\n  ISD:")
    print("    User ID: isd001")
    print("    Password: isd123")
    
    print("\n" + "="*50)
