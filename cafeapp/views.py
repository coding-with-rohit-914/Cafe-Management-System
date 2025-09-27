from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from .models import CafeBookData, FeedbackData, BillData, PaymentData


def slide(request):
    return render (request,'slide.html')

#-----------Admin----------------------
def AdminSignupPage(request):
    if request.method=='POST':
        uname=request.POST.get('username')
        email=request.POST.get('email')
        pass1=request.POST.get('password1')
        pass2=request.POST.get('password2')

        if pass1!=pass2:
            return HttpResponse("Your password and confrom password are not Same!")
        else:
            my_user=User.objects.create_user(uname,email,pass1)
            my_user.save()
            return redirect('adminlogin')
    return render (request,'adminsignup.html')

def AdminLoginPage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        pass1=request.POST.get('pass')
        user=authenticate(request,username=username,password=pass1)
        if user is not None:
            login(request,user)
            return redirect('adminhome')
        else:
            return HttpResponse ("Username or Password is incorrect, Please Cheak your Username or Password otherwise Create a New Account?")
    return render (request,'adminlogin.html')

def AdminLogoutPage(request):
    logout(request)
    return redirect('slide')

def AdminHomePage(request):
    logout(request)
    return redirect('login')


#============================================================================

def SignupPage(request):
    if request.method=='POST':
        uname=request.POST.get('username')
        email=request.POST.get('email')
        pass1=request.POST.get('password1')
        pass2=request.POST.get('password2')

        if pass1!=pass2:
            return HttpResponse("Your password and confrom password are not Same!")
        else:
            my_user=User.objects.create_user(uname,email,pass1)
            my_user.save()
            return redirect('login')
    return render (request,'signup.html')

def LoginPage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        pass1=request.POST.get('pass')
        user=authenticate(request,username=username,password=pass1)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            return HttpResponse ("Username or Password is incorrect, Please Cheak your Username or Password otherwise Create a New Account?")
    return render (request,'login.html')

def LogoutPage(request):
    logout(request)
    return redirect('slide')

#===============================================================

@login_required(login_url='login')
def homePage(request):
    return render (request,'home.html')

@login_required(login_url='login')
def gallaryPage(request):
    return render (request,'gallary.html')

@login_required(login_url='login')
def bookingPage(request):
    if request.method == 'GET':
        return render(request, 'booking.html')
    else:
        CafeBookData(
        fullname = request.POST.get('Full_Name'),
        mobile = request.POST.get('Mobile_No'),
        persion = request.POST.get('Persion'),
        bookdate = request.POST.get('Book_In_Date'),
        booktime = request.POST.get('Book_In_Time')
        ).save()
        return redirect('booking')
        #return render (request,'viewbooking.html')

@login_required(login_url='login')
def viewbooking(request):
    data = CafeBookData.objects.all()
    return render(request, 'viewbooking.html',{'data':data})

@login_required(login_url='login')
def updatebooking(request, id):
    row = CafeBookData.objects.get(id=id)
    return render(request, 'updatebooking.html', {'row':row})

@login_required(login_url='login')
def updatebookingdata(request, id):
    data = CafeBookData.objects.get(id=id)
    data.fullname = request.POST.get('Full_Name')
    data.mobile = request.POST.get('Mobile_No')
    data.persion = request.POST.get('Persion')
    data.bookdate = request.POST.get('Book_In_Date')
    data.booktime = request.POST.get('Book_In_Time')
    data.save()
    return redirect('viewbooking')

@login_required(login_url='login')
def deletebooking(request, id):
    data = CafeBookData.objects.get(id=id)
    data.delete()
    return redirect('viewbooking')

@login_required(login_url='login')
def productPage(request):
    return render (request,'product.html')

# @login_required(login_url='login')
def adminhome(request):
    return render (request,'adminhome.html')

@login_required(login_url='login')
def contactPage(request):
    if request.method == 'GET':
        fbs = FeedbackData.objects.all()
        return render(request, 'contact.html', {'fbs':fbs})
    else:
        fb = request.POST.get('contact')

        FeedbackData(
        name = request.POST.get('Name'),
        email = request.POST.get('Email'),
        feedback = request.POST.get('Feedback')
        ).save()
        fbs = FeedbackData.objects.all()
        return render(request, 'contact.html', {'fbs':fbs})
        # return redirect('contact')

@login_required(login_url='login')
def bill(request):
    if request.method == 'GET':
        return render(request, 'bill.html')
    else:
        BillData(
        bill = request.POST.get('inv_no'),
        table = request.POST.get('table_no'),
        customer = request.POST.get('cust_na'),
        mobile = request.POST.get('mo_no'),
        address = request.POST.get('addr'),
        cheakindate = request.POST.get('cheak_in_date'),
        cheakintime = request.POST.get('cheak_in_time'),
        cheakouttime = request.POST.get('cheak_out_time'),
        decription = request.POST.get('item_nm'),
        # quntity = request.POST.get('qty'),
        # rate = request.POST.get('rate'),
        # amount = request.POST.get('amt'),
        totalamount = request.POST.get('total_amt'),
        gstamount = request.POST.get('gst_amt'),
        netamount = request.POST.get('net_amt')
        ).save()
        return redirect('bill')
    # return render (request,'bill.html')

@login_required(login_url='login')
def paymentpage(request):
    if request.method == 'GET':
        return render(request, 'paymentpage.html')
    else:
        PaymentData(
        fullname = request.POST.get('Full_Name'),
        email = request.POST.get('Email_ID'),
        address = request.POST.get('Address'),
        city = request.POST.get('City'),
        state = request.POST.get('State'),
        zipcode = request.POST.get('Zip_Code'),
        date = request.POST.get('Date'),
        time = request.POST.get('Time'),
        nameascard = request.POST.get('Name_On_Card')
        ).save()
        return redirect('paymentpage')
        # return HttpResponse('Payment SuccessFully!')
    # return render (request,'paymentpage.html')



@login_required(login_url='login')
def blogPage(request):
    return render (request,'blog.html')

@login_required(login_url='login')
def gallary(request):
    return render (request,'gallary.html')

@login_required(login_url='login')
def menuPage(request):
    return render (request,'menu.html')

@login_required(login_url='login')
def aboutPage(request):
    return render (request,'about.html')

@login_required(login_url='login')
def servicesPage(request):
    return render (request,'services.html')
