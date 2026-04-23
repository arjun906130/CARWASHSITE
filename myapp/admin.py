from django.contrib import admin
from myapp.models import service,userreg,booking,feedback
class serviceadmin(admin.ModelAdmin):
    list_display = ('id','sname','scharge','photo')
admin.site.register(service,serviceadmin)
class userregadmin(admin.ModelAdmin):
    list_display = ('id','fname','email','phone','vno','vname')
admin.site.register(userreg,userregadmin)

admin.site.register(booking)
admin.site.register(feedback)
# Register your models here.
