from django.contrib import admin
from .models import Tarea

class tareaAdmin(admin.ModelAdmin):
    list_display=['id','titulo','descripcion','fecha_creacion']

# Register your models here.
admin.site.register(Tarea,tareaAdmin)