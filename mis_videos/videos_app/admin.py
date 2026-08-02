from django.contrib import admin
from .models import Usuario, Video

# Register your models here.

@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre")
    search_fields = ("id", "nombre")


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "usuario", "extension", "tamano")
    search_fields = ("titulo", "usuario__id", "usuario__nombre", "extension")
    list_filter = ("extension", "usuario")
    ordering = ("-id",)
    

admin.site.site_header = "Administrador Mis Videos"
admin.site.site_title = "Panel Mis Videos"
admin.site.index_title = "Bienvenido al panel de administracion"
