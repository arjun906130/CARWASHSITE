from django.shortcuts import render, redirect
from myapp.models import service,userreg,booking,feedback
from django.contrib import messages
from django.db.models.functions import Coalesce
from django.db.models import  Sum
from django.db.models import Max,Value
from django.db.models import F
from django.http import JsonResponse
from datetime import datetime,timedelta,date

def myhomepage(request):
    rec=feedback.objects.all()
    return render(request,"homepage.html",{"rec":rec})

def userregistration(request):
    if request.method=="POST":
        fname=request.POST.get('fname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        vno = request.POST.get('vno')
        vname = request.POST.get('vname')
        uname = request.POST.get('uname')
        pword = request.POST.get('pword')
        if userreg.objects.filter(uname=uname).exists():
            messages.error(request, "Username already exists")
            return render(request,"userregistration.html")
        sa=userreg(fname=fname,email=email,phone=phone,vno=vno,vname=vname,uname=uname,pword=pword)
        sa.save()
        messages.success(request, "Registration successful. Please login.")
        return redirect("/lg/")
    return render(request,"userregistration.html")

def showadminpanel(request):
    if 'rights' not in request.session or request.session['rights'] != 'A':
        return redirect('/lg/')
    return render(request,"adminpanel.html")

def showadminaddservice(request):
    if 'rights' not in request.session or request.session['rights'] != 'A':
        return redirect('/lg/')
    srec = service.objects.all()
    if request.method=="POST":
        sname=request.POST.get('sname')
        scharge = request.POST.get('scharge')
        photo=request.FILES.get('photo')
        if sname and scharge and photo:
            sa=service(sname=sname,scharge=scharge,photo=photo)
            sa.save()
            messages.success(request, "Service added successfully")
            return redirect("/sas/")
    return render(request,"adminaddservice.html",{"srec":srec})

def removeservice(request,id):
    if 'rights' not in request.session or request.session['rights'] != 'A':
        return redirect('/lg/')
    service.objects.filter(id=id).delete()
    messages.success(request, "Service removed")
    return redirect("/sas/")

def editservice(request,id):
    if 'rights' not in request.session or request.session['rights'] != 'A':
        return redirect('/lg/')
    try:
        s_obj = service.objects.get(id=id)
    except service.DoesNotExist:
        return redirect("/sas/")
        
    if request.method=="POST":
        s_obj.sname = request.POST.get('sname')
        s_obj.scharge = request.POST.get('scharge')
        if 'photo' in request.FILES:
            s_obj.photo = request.FILES['photo']
        s_obj.save()
        messages.success(request, "Service updated")
        return redirect("/sas/")
    return render(request,"editadminservice.html",{"sname":s_obj.sname,"scharge":s_obj.scharge,"photo":s_obj.photo,"id":id})

def showadminuserreg(request):
    if 'rights' not in request.session or request.session['rights'] != 'A':
        return redirect('/lg/')
    srec = userreg.objects.all()
    return render(request,"Adminuserlist.html",{"srec":srec})

def showuserpage(request):
    if 'id' not in request.session:
        return redirect('/lg/')
    srec=service.objects.all()
    return render(request,"userpage.html",{"srec":srec})

def showuserservicebooking(request):
    if 'id' not in request.session:
        return redirect('/lg/')
    return render(request,"userservicebooking.html")

def userbooking(request,id):
    if 'id' not in request.session:
        return redirect('/lg/')
    
    uid = request.session['id']
    name = request.session['name']
    
    try:
        u_obj = userreg.objects.get(id=uid)
        vno = u_obj.vno
        vname = u_obj.vname
    except userreg.DoesNotExist:
        return redirect('/lg/')

    try:
        s_obj = service.objects.get(id=id)
        sname = s_obj.sname
        scharge = s_obj.scharge
    except service.DoesNotExist:
        return redirect('/up/')

    bdate = date.today()
    max_bno = booking.objects.aggregate(max_bno=Coalesce(Max('bno'), Value(0)))['max_bno']
    bno = int(max_bno) + 1

    if request.method=="POST":
        srdate=request.POST.get('srdate')
        sa=booking(bno=bno, bdate=bdate, cid=uid, cname=name, vno=vno, vname=vname, srdate=srdate, sname=sname, scharge=scharge)
        sa.save()
        messages.success(request, "Booking successful!")
        return redirect("/up/")
    
    return render(request,"userservicebooking.html",{"bno":bno,"bdate":bdate,"name":name,"vno":vno,"vname":vname,"sname":sname,"scharge":scharge})

def login(request):
    if request.method=="POST":
        uname=request.POST.get('uname')
        pword=request.POST.get('pword')
        srec=userreg.objects.filter(uname=uname,pword=pword)
        if srec.exists():
            user = srec.first()
            request.session['id']=user.id
            request.session['name']=user.fname
            request.session['uname']=user.uname
            request.session['pword']=user.pword
            request.session['rights']=user.rights
            if user.rights=="U":
                return redirect("/up/")
            elif user.rights=="A":
                return redirect("/sap/")
        else:
            messages.error(request, "Invalid username or password")

    return render(request,"login.html")

def showadminbookinglist(request):
    if 'rights' not in request.session or request.session['rights'] != 'A':
        return redirect('/lg/')
    srec=booking.objects.filter(status='New Booking')
    return render(request,"adminlistbooking.html",{"srec":srec})

def adminapprovebooking(request,id):
    if 'rights' not in request.session or request.session['rights'] != 'A':
        return redirect('/lg/')
    booking.objects.filter(id=id).update(status='Accept')
    messages.success(request, "Booking approved")
    return redirect("/alb/")

def adminrejectbooking(request,id):
    if 'rights' not in request.session or request.session['rights'] != 'A':
        return redirect('/lg/')
    booking.objects.filter(id=id).update(status='Rejected')
    messages.warning(request, "Booking rejected")
    return redirect("/alb/")

def AdminBookingHistory(request):
    if 'rights' not in request.session or request.session['rights'] != 'A':
        return redirect('/lg/')
    brec=booking.objects.all()
    return render(request,"AdminBookingHistory.html",{"brec":brec})

def showuserbooking(request):
    if 'id' not in request.session:
        return redirect('/lg/')
    srec=booking.objects.filter(cid=request.session['id'])
    return render(request,"userVSBS.html",{"srec":srec})

def changepassword(request):
    if 'id' not in request.session:
        return redirect('/lg/')
    old = request.session['pword']
    uname=request.session['uname']
    if request.method=="POST":
        t1=request.POST.get('t1')
        t2=request.POST.get('t2')
        t3=request.POST.get('t3')
        if old==t1:
            if t2==t3:
                userreg.objects.filter(uname=uname,pword=old).update(pword=t2)
                request.session['pword'] = t2
                messages.success(request, "Password changed successfully")
                return redirect("/up/")
            else:
                messages.error(request, "New passwords do not match")
        else:
            messages.error(request, "Old password is incorrect")
    return render(request,"changepass.html")

def updatefeedback(request):
    if 'id' not in request.session:
        return redirect('/lg/')
    name = request.session['name']
    uid = request.session['id']
    if request.method=="POST":
        remark=request.POST.get('feed')
        sa=feedback(cid=uid,cname=name,remark=remark)
        sa.save()
        messages.success(request, "Thank you for your feedback!")
        return redirect("/up/")
    return render(request,"userfeedback.html",{"name":name})

def logout(request):
    request.session.flush()
    messages.success(request, "You have been logged out.")
    return redirect("/")
