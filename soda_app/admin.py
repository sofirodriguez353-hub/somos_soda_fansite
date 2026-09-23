from django.contrib import admin
from .models import Integrante, Album, Cancion, DatoCurioso, ComentarioFan

# Registro de la Zona Soda
@admin.register(Integrante)
class IntegranteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'rol')
    search_fields = ('nombre', 'rol')

@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'anio_lanzamiento', 'tipo')
    
    list_filter = ('tipo', 'anio_lanzamiento')
    
    search_fields = ('titulo', 'descripcion')

@admin.register(Cancion)
class CancionAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'album', 'duracion')
    list_filter = ('album',)
    search_fields = ('titulo',)

@admin.register(DatoCurioso)
class DatoCuriosoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'fecha_creacion')
    list_filter = ('categoria',)
    search_fields = ('titulo', 'contenido')

@admin.register(ComentarioFan)
class ComentarioFanAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'pais', 'cancion_favorita', 'fecha_publicacion')
    search_fields = ('nombre', 'mensaje', 'pais')