from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.http import HttpResponseForbidden
from .models import CurtidaComentario

from social.models import (
    Perfil,
    Postagem,
    Comentario,
    Curtida,
    Seguidor
)

# ---------------- HOME ----------------

def home(request):
    return render(request, 'home.html')


# ---------------- FEED ----------------

@login_required
def feed(request):
    postagens = Postagem.objects.all().order_by('-data_criacao')

    Perfil.objects.get_or_create(usuario=request.user)

    seguindo = request.user.seguindo.values_list('seguindo_id', flat=True)

    return render(request, 'feed.html', {
        'postagens': postagens,
        'seguindo': list(seguindo)
    })
# ---------------- PERFIL ----------------

@login_required
def perfil(request):
    perfil, created = Perfil.objects.get_or_create(usuario=request.user)

    seguindo = Seguidor.objects.filter(
        seguidor=request.user
    ).values_list('seguindo_id', flat=True)

    return render(request, 'perfil.html', {
        'perfil': perfil,
        'seguindo': list(seguindo)
    })

# ---------------- EDITAR PERFIL ----------------
@login_required
def editar_perfil(request):
    perfil = get_object_or_404(Perfil, usuario=request.user)

    if request.method == 'POST':
        perfil.bias = request.POST.get('bias')
        perfil.musica_favorita = request.POST.get('musica_favorita')
        perfil.bio = request.POST.get('bio')

        if request.FILES.get('foto'):
            perfil.foto = request.FILES.get('foto')

        perfil.save()
        return redirect('perfil')

    return render(request, 'editar_perfil.html', {'perfil': perfil})
# ---------------- DELETAR CONTA ----------------
@login_required
def deletar_conta(request):
    if request.method == 'POST':
        request.user.delete()
        return redirect('home')

    return render(request, 'deletar_conta.html')
# ---------------- REGISTRO ----------------

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()

            Perfil.objects.create(usuario=user)

            login(request, user)
            return redirect('feed')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


# ---------------- POSTAGEM ----------------

@login_required
def criar_postagem(request):
    if request.method == 'POST':
        conteudo = request.POST.get('conteudo')
        imagem = request.FILES.get('imagem')
        video = request.FILES.get('video')

        if conteudo or imagem or video:
            Postagem.objects.create(
                autor=request.user,
                conteudo=conteudo,
                imagem=imagem,
                video=video
            )

        return redirect('feed')

    return render(request, 'criar_postagem.html')


# ---------------- EDITAR POST ----------------

@login_required
def editar_post(request, post_id):
    post = get_object_or_404(Postagem, id=post_id)

    if post.autor != request.user:
        return HttpResponseForbidden()

    if request.method == 'POST':
        post.conteudo = request.POST.get('conteudo')
        post.save()
        return redirect('feed')

    return render(request, 'editar_post.html', {'post': post})


# ---------------- DELETAR POST ----------------

@login_required
def deletar_post(request, post_id):
    post = get_object_or_404(Postagem, id=post_id)

    if post.autor != request.user:
        return HttpResponseForbidden()

    post.delete()
    return redirect('feed')


# ---------------- CURTIR ----------------

@login_required
def curtir_post(request, post_id):
    post = get_object_or_404(Postagem, id=post_id)

    curtida, created = Curtida.objects.get_or_create(
        usuario=request.user,
        postagem=post
    )

    if not created:
        curtida.delete()

    return redirect('feed')


# ---------------- COMENTAR ----------------

@login_required
def comentar_post(request, post_id):
    post = get_object_or_404(Postagem, id=post_id)

    if request.method == 'POST':
        texto = request.POST.get('texto')

        if texto:
            Comentario.objects.create(
                postagem=post,
                autor=request.user,
                texto=texto
            )

    return redirect('feed')


# ---------------- DELETAR COMENTÁRIO ----------------

@login_required
def deletar_comentario(request, comentario_id):
    comentario = get_object_or_404(Comentario, id=comentario_id)

    if comentario.autor != request.user:
        return HttpResponseForbidden()

    comentario.delete()
    return redirect('feed')


# ---------------- SEGUIR ----------------

@login_required
def seguir_usuario(request, user_id):
    usuario_alvo = get_object_or_404(User, id=user_id)

    if usuario_alvo == request.user:
        return redirect('perfil')

    relacao = Seguidor.objects.filter(
        seguidor=request.user,
        seguindo=usuario_alvo
    ).first()

    if relacao:
        relacao.delete()
    else:
        Seguidor.objects.create(
            seguidor=request.user,
            seguindo=usuario_alvo
        )

    return redirect(request.META.get('HTTP_REFERER', 'perfil'))

@login_required
def curtir_comentario(request, comentario_id):
    comentario = get_object_or_404(
        Comentario,
        id=comentario_id
    )

    curtida, created = CurtidaComentario.objects.get_or_create(
        usuario=request.user,
        comentario=comentario
    )

    if not created:
        curtida.delete()

    return redirect('feed')

@login_required
def comentar_post(request, post_id):
    post = get_object_or_404(Postagem, id=post_id)

    if request.method == 'POST':
        texto = request.POST.get('texto')
        parent_id = request.POST.get('parent_id')

        parent = None
        if parent_id:
            parent = Comentario.objects.filter(id=parent_id).first()

        if texto:
            Comentario.objects.create(
                postagem=post,
                autor=request.user,
                texto=texto,
                parent=parent
            )

    return redirect('feed')

