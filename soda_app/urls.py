from django.urls import path
from . import views

urlpatterns = [
    # 🏠 Páginas Principales
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # ⚡ Zona Soda
    path('zona-soda/historia/', views.historia_banda, name='historia_banda'),
    path('zona-soda/integrantes/<int:pk>/', views.detalle_integrante, name='detalle_integrante'),

    # 📖 Zona de Lectura
    path('zona-lectura/albumes/', views.lista_albumes, name='lista_albumes'),
    path('zona-lectura/albumes/<int:pk>/', views.detalle_album, name='detalle_album'),
    path('zona-lectura/ecos/', views.datos_curiosos, name='datos_curiosos'),
    path('zona-lectura/ecos/<int:pk>/', views.detalle_dato, name='detalle_dato'),
    path('zona-lectura/randomizer/', views.randomizer, name='randomizer'),
    path('zona-lectura/cancion/<int:pk>/', views.detalle_cancion, name='detalle_cancion'),

    # 🎮 Zona Interactiva
    path('zona-interactiva/muro/', views.muro_fans, name='muro_fans'),
    path('zona-interactiva/trivia/', views.trivia, name='trivia'),

    # 🔐 Autenticación
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]