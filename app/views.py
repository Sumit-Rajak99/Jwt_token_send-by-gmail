from django.shortcuts import render
from .models import Employee
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password,check_password
from rest_framework.authtoken.models import Token
from django.core.mail import send_mail

# Create your views here.
def landing(req):
    if req.method=='POST':
        emp_name=req.POST.get('emp_name')
        emp_email=req.POST.get('emp_email')
        emp_department=req.POST.get('emp_department')
        emp_role=req.POST.get('emp_role')
        emp_pass=req.POST.get('emp_pass')
        
        Employee.objects.create(emp_name=emp_name,emp_email=emp_email,emp_department=emp_department,emp_role=emp_role,emp_pass=make_password(emp_pass))
        User.objects.create(username=emp_name,email=emp_email,password=make_password(emp_pass))
        req.session['email']=emp_email
        
        
        
        return render(req,'jwt123.html')
    return render(req,'landing.html')

def jen_token(req):
    e=req.session.get('email')
    user=User.objects.get(email=e)
    jwt_token=Token.objects.create(user=user)
    # print(jwt_token)
    send_mail(
            "JWT token",
            f"Your jwt token: {jwt_token}",
            "sumitrajaksumitrajak793@gmail.com",     
            [e],                    
            fail_silently=False,
        )
    return render(req,'landing.html')
    
