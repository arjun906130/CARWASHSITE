from django.urls import path
from .import views
urlpatterns=[
    path('', views.myhomepage),
    path('hp/',views.myhomepage),
    path('sap/', views.showadminpanel),
    path('sas/', views.showadminaddservice),
    path('del/<int:id>/',views.removeservice),
    path('edit/<int:id>/', views.editservice),
    path('r/',views.userregistration),
    path('areg/',views.showadminuserreg),
    path('up/', views.showuserpage),
    path('sub/', views.showuserservicebooking),
    path('lg/',views.login),
    path('bk/<int:id>/',views.userbooking),
    path('alb/',views.showadminbookinglist),
    path('approve/<int:id>/',views.adminapprovebooking),
    path('reject/<int:id>/',views.adminrejectbooking),
    path('ubs/',views.showuserbooking),
    path('cpw/',views.changepassword),
    path('ufb/',views.updatefeedback),
    path('sbh/',views.AdminBookingHistory),
    path('lo/',views.logout),
]