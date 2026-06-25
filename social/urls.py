from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('feed/', views.feed, name='feed'),
    path('perfil/', views.perfil, name='perfil'),
    path('nova-postagem/', views.criar_postagem, name='criar_postagem'),
    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(template_name='login.html'),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),
    path('post/deletar/<int:post_id>/', views.deletar_post, name='deletar_post'),
    path('post/editar/<int:post_id>/', views.editar_post, name='editar_post'),
    path('post/curtir/<int:post_id>/', views.curtir_post, name='curtir_post'),
    path('post/comentar/<int:post_id>/', views.comentar_post, name='comentar_post'),
    path('comentario/deletar/<int:comentario_id>/', views.deletar_comentario, name='deletar_comentario'),
    path('seguir/<int:user_id>/', views.seguir_usuario, name='seguir_usuario'),
    path('perfil/editar/', views.editar_perfil, name='editar_perfil'),
    path('perfil/deletar/', views.deletar_conta, name='deletar_conta'),
    path(
    'curtir-comentario/<int:comentario_id>/',
    views.curtir_comentario,
    name='curtir_comentario'),
]