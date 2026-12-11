from django.urls import path
from usuarios import views

urlpatterns = [ 
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('perfil/<int:pk>', views.ver_perfil, name='perfil'),
]