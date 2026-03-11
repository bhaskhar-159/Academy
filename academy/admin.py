from django.contrib import admin
from .models import *

admin.site.register(Course)

class TrainerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email')
    
admin.site.register(Trainer, TrainerAdmin)    

class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'is_active')
    
admin.site.register(Student, StudentAdmin)    


