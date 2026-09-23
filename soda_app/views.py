import random
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from .models import Integrante, Album, Cancion, DatoCurioso, ComentarioFan
from .forms import ComentarioFanForm, RegistroForm


# ==========================================
# 🏠 LANDING & DASHBOARD
# ==========================================
def home(request):
    """Página de inicio pública con presentación del sitio."""
    return render(request, 'home.html')


def dashboard(request):
    """Panel principal post-login para seleccionar zonas."""
    return render(request, 'dashboard.html')


# ==========================================
# ⚡ ZONA SODA (La Banda e Integrantes)
# ==========================================
def historia_banda(request):
    integrantes = Integrante.objects.all()
    return render(request, 'historia.html', {'integrantes': integrantes})


def detalle_integrante(request, pk):
    integrante = get_object_or_404(Integrante, pk=pk)
    return render(request, 'integrante_detalle.html', {'integrante': integrante})


# ==========================================
# 📖 ZONA DE LECTURA (Discografía y Anécdotas)
# ==========================================

# 💿 Discografía
def lista_albumes(request):
    albumes = Album.objects.all()
    return render(request, 'lista_albumes.html', {'albumes': albumes})


def detalle_album(request, pk):
    album = get_object_or_404(Album, pk=pk)
    return render(request, 'detalle_album.html', {'album': album})


# 💡 Ecos y Anécdotas
def datos_curiosos(request):
    datos = DatoCurioso.objects.all()
    return render(request, 'datos_curiosos.html', {'datos': datos})


def detalle_dato(request, pk):
    dato = get_object_or_404(DatoCurioso, pk=pk)
    return render(request, 'detalle_dato.html', {'dato': dato})


# 🎲 Soda Randomizer & Canciones
def randomizer(request):
    canciones = Cancion.objects.all()
    cancion_aleatoria = random.choice(canciones) if canciones.exists() else None
    return render(request, 'randomizer.html', {'cancion': cancion_aleatoria})


def detalle_cancion(request, pk):
    cancion = get_object_or_404(Cancion, pk=pk)
    return render(request, 'detalle_cancion.html', {'cancion': cancion})


# ==========================================
# 🎮 ZONA INTERACTIVA (Muro y Trivia)
# ==========================================

# 💬 Muro de Fans
def muro_fans(request):
    comentarios = ComentarioFan.objects.all()
    
    if request.method == 'POST':
        form = ComentarioFanForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('muro_fans')
    else:
        form = ComentarioFanForm()

    contexto = {
        'comentarios': comentarios,
        'form': form,
    }
    return render(request, 'muro_fans.html', contexto)


# 🏆 Trivia Soda
def trivia(request):
    puntaje = None
    total_preguntas = 5

    if request.method == 'POST':
        puntuacion = 0
        
        if request.POST.get('p1') == '1984':
            puntuacion += 1
        if request.POST.get('p2') == 'Canción Animal':
            puntuacion += 1
        if request.POST.get('p3') == 'El Último Concierto':
            puntuacion += 1
        if request.POST.get('p4') == 'Charly Alberti':
            puntuacion += 1
        if request.POST.get('p5') == 'Nueva York':
            puntuacion += 1
            
        puntaje = puntuacion

    return render(request, 'trivia.html', {
        'puntaje': puntaje,
        'total': total_preguntas
    })


# ==========================================
# 🔐 AUTENTICACIÓN DE USUARIOS
# ==========================================

# 📝 Registro de Usuario
def signup_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegistroForm()
    return render(request, 'signup.html', {'form': form})


# 🔑 Inicio de Sesión
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


# 🚪 Cierre de Sesión
def logout_view(request):
    logout(request)
    return redirect('home')