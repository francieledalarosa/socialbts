from django.db import models
from django.contrib.auth.models import User
import uuid
import os



class Perfil(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)

    bias = models.CharField(max_length=100, blank=True)
    musica_favorita = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)

    foto = models.ImageField(upload_to='perfis/', blank=True, null=True)

    class Meta:
        verbose_name = "Perfil"
        verbose_name_plural = "Perfis"

    def __str__(self):
        return self.usuario.username


def upload_post_image(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{uuid.uuid4()}.{ext}"
    return os.path.join('posts/imagens/', filename)


def upload_post_video(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{uuid.uuid4()}.{ext}"
    return os.path.join('posts/videos/', filename)


class Postagem(models.Model):
    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='postagens'
    )
    conteudo = models.TextField()
    imagem = models.ImageField(
        upload_to=upload_post_image,
        blank=True,
        null=True
    )
    video = models.FileField(
        upload_to=upload_post_video,
        blank=True,
        null=True
    )
    data_criacao = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Postagem"
        verbose_name_plural = "Postagens"
        ordering = ['-data_criacao']

    def __str__(self):
        return f"Post de {self.autor.username}"


class Comentario(models.Model):
    postagem = models.ForeignKey(
        Postagem,
        on_delete=models.CASCADE,
        related_name='comentarios'
    )

    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='comentarios'
    )

    texto = models.TextField()
    data = models.DateTimeField(auto_now_add=True)

    # resposta (reply)
    parent = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='respostas'
    )

    class Meta:
        verbose_name = "Comentário"
        verbose_name_plural = "Comentários"
        ordering = ['data']

    def __str__(self):
        return f"{self.autor.username}: {self.texto[:20]}"

class Curtida(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='curtidas'
    )
    postagem = models.ForeignKey(
        Postagem,
        on_delete=models.CASCADE,
        related_name='curtidas'
    )

    class Meta:
        verbose_name = "Curtida"
        verbose_name_plural = "Curtidas"
        constraints = [
            models.UniqueConstraint(
                fields=['usuario', 'postagem'],
                name='unique_curtida'
            )
        ]

    def __str__(self):
        return f"{self.usuario.username} curtiu"
    
class Seguidor(models.Model):
    seguidor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='seguindo'
    )
    seguindo = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='seguidores'
    )
    data = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('seguidor', 'seguindo')

    def __str__(self):
        return f"{self.seguidor.username} segue {self.seguindo.username}"
    
class CurtidaComentario(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    comentario = models.ForeignKey(
        Comentario,
        on_delete=models.CASCADE,
        related_name='curtidas'
    )

    class Meta:
        verbose_name = "Curtida de Comentário"
        verbose_name_plural = "Curtidas de Comentários"
        constraints = [
            models.UniqueConstraint(
                fields=['usuario', 'comentario'],
                name='unique_curtida_comentario'
            )
        ]

    def __str__(self):
        return f"{self.usuario.username} curtiu um comentário"

