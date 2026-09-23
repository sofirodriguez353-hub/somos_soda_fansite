from django.db import models

# ==========================================
# ⚡ ZONA SODA (La Banda e Integrantes)
# ==========================================
class Integrante(models.Model):
    ROLES = [
        ('VOZ_GUITARRA', 'Voz y Guitarra Principal'),
        ('BAJO_COROS', 'Bajo y Coros'),
        ('BATERIA_PERCUSION', 'Batería y Percusión'),
    ]

    nombre = models.CharField(max_length=100, verbose_name="Nombre Completo")
    fecha_nacimiento = models.DateField(blank=True, null=True, verbose_name="Fecha de Nacimiento")
    lugar_nacimiento = models.CharField(max_length=100, blank=True, null=True, verbose_name="Lugar de Nacimiento")
    rol = models.CharField(max_length=20, choices=ROLES, verbose_name="Rol en la Banda")
    imagen_url = models.URLField(blank=True, null=True, verbose_name="URL de Foto del Integrante")
    biografia = models.TextField(verbose_name="Biografía Resumida")
    instrumentos = models.TextField(help_text="Lista de instrumentos icónicos", verbose_name="Instrumentos Principales")
    proyectos_post_soda = models.TextField(blank=True, null=True, verbose_name="Proyectos / Carrera Solista")

    class Meta:
        verbose_name = "Integrante"
        verbose_name_plural = "Integrantes"

    def __str__(self):
        return self.nombre


# ==========================================
# 📖 ZONA DE LECTURA (Discografía y Anécdotas)
# ==========================================

class Album(models.Model):
    # 📌 OPCIONES PARA EL DESPLEGABLE
    TIPOS_ALBUM = [
        ('ESTUDIO', 'Álbum de Estudio'),
        ('EN_VIVO', 'Álbum en Vivo'),
    ]

    titulo = models.CharField(max_length=150, verbose_name="Título del Álbum")
    anio_lanzamiento = models.IntegerField(verbose_name="Año de Lanzamiento")
    
    tipo = models.CharField(
        max_length=20, 
        choices=TIPOS_ALBUM, 
        default='ESTUDIO', 
        verbose_name="Tipo de Álbum"
    )
    
    descripcion = models.TextField(verbose_name="Descripción / Reseña")
    portada_url = models.URLField(blank=True, null=True, verbose_name="URL de Portada Principal")
    portada_url_2 = models.URLField(blank=True, null=True, verbose_name="URL de Segunda Portada (Opcional)")

    class Meta:
        verbose_name = "Álbum"
        verbose_name_plural = "Álbumes"
        ordering = ['anio_lanzamiento']

    def __str__(self):
        return f"{self.titulo} ({self.anio_lanzamiento})"

class Cancion(models.Model):
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='canciones', verbose_name="Álbum")
    titulo = models.CharField(max_length=100, verbose_name="Título de la Canción")
    duracion = models.CharField(max_length=10, help_text="Ejemplo: 3:45", verbose_name="Duración")
    comentario = models.TextField(blank=True, null=True, help_text="Datos curiosos o historia sobre el tema", verbose_name="Comentario / Historia")
    letra = models.TextField(blank=True, null=True, verbose_name="Letra de la Canción")
    link_yt_music = models.URLField(blank=True, null=True, verbose_name="Enlace a YouTube Music")

    class Meta:
        verbose_name = "Canción"
        verbose_name_plural = "Canciones"

    def __str__(self):
        return f"{self.titulo} - {self.album.titulo}"


class DatoCurioso(models.Model):
    CATEGORIAS = [
        ('HISTORIA', 'Historia y Hitos'),
        ('CONCIERTO', 'Conciertos y Giras'),
        ('MUSA', 'Inspiración y Musas'),
        ('EQUIPO', 'Instrumentos y Grabación'),
    ]

    titulo = models.CharField(max_length=150, verbose_name="Título del Dato")
    imagen_url = models.URLField(blank=True, null=True, verbose_name="URL de Imagen / Foto")
    contenido = models.TextField(verbose_name="Anécdota / Historia")
    categoria = models.CharField(
        max_length=20, 
        choices=CATEGORIAS, 
        default='HISTORIA',
        verbose_name="Categoría"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Publicación")

    class Meta:
        verbose_name = "Dato Curioso"
        verbose_name_plural = "Datos Curiosos"
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"[{self.get_categoria_display()}] {self.titulo}"

        # ==========================================
# 🎮 ZONA INTERACTIVA (Muro de Fans)
# ==========================================
class ComentarioFan(models.Model):
    nombre = models.CharField(max_length=50, verbose_name="Tu Nombre / Apodo")
    pais = models.CharField(max_length=50, blank=True, null=True, verbose_name="País / Ciudad")
    cancion_favorita = models.CharField(max_length=100, blank=True, null=True, verbose_name="Canción Favorita de Soda")
    mensaje = models.TextField(verbose_name="Tu Mensaje para la Comunidad")
    fecha_publicacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha")

    class Meta:
        verbose_name = "Comentario de Fan"
        verbose_name_plural = "Muro de Fans"
        ordering = ['-fecha_publicacion']

    def __str__(self):
        return f"Mensaje de {self.nombre} ({self.fecha_publicacion.strftime('%d/%m/%Y')})"