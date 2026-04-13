from django.shortcuts import render,redirect
from tawhidApp.models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.

def registerPage(req):
    if req.method == "POST":
        r_username =req.POST.get('username')
        r_email =req.POST.get('email')
        r_nid =req.POST.get('nid')
        r_phone =req.POST.get('phone')
        r_password =req.POST.get('password')
        r_confirm_password =req.POST.get('confirm_password')
        
        
        user_exist = UserModel.objects.filter(username = r_username).exists()
        email_exist = UserModel.objects.filter(email = r_email).exists()
        
        if user_exist and email_exist:
            messages.error(req,'User Already have')
            
        else:
            if r_password == r_confirm_password:
                UserModel.objects.create_user(
                    username= r_username,
                    email= r_email,
                    nid = r_nid,
                    phone = r_phone,
                    password=r_password
                )
                return redirect('login')
            else:
                messages.error(req,'password are not match')
    
    return render(req,'account/register.html')



def loginPage(req):
    if req.method == "POST":
        l_username = req.POST.get('username')
        l_password = req.POST.get('password')
        
        user = authenticate(req, username= l_username, password= l_password)
        
        if user:
            login(req, user)
            return redirect('home')
    
    return render(req, 'account/login.html')


def logoutPage(req):
    logout(req)
    return redirect('login')


def studentProfile(req):
    if req.method == "POST":
        r_name =req.POST.get('name')
        r_class_no =req.POST.get('class_no')
        r_batch =req.POST.get('batch')
        r_roll =req.POST.get('roll')
        
        StudentProfileModel.objects.create(
            name =r_name,
            class_no =r_class_no,
            batch =r_batch,
            roll =r_roll
        )
        
    data = StudentProfileModel.objects.all()
    
    context ={
        'studentProfile':data
    }
    
    return render(req, 'page/Student.html',context)


def teacherProfile(req):
    if req.method == "POST":
        r_name =req.POST.get('name')
        r_dept =req.POST.get('dept')
        r_mobile =req.POST.get('mobile')
        r_bio =req.POST.get('bio')
        
        
        TeacherProfileModel.objects.create(
            name =r_name,
            dept =r_dept,
            mobile =r_mobile,
            bio =r_bio
        )
        
    data = TeacherProfileModel.objects.all()
    
    context ={
        'teacherProfile':data
    }
    
    return render(req, 'page/teacher.html',context)
    
@login_required    
def homePage(req):
    return render(req, 'page/home.html')