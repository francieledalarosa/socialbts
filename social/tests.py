from django.test import TestCase
from django.contrib.auth.models import User
from .models import Postagem


class PostagemTest(TestCase):

    def setUp(self):
        self.usuario = User.objects.create_user(
            username='army',
            password='123456'
        )

    def test_criar_postagem(self):

        post = Postagem.objects.create(
            autor=self.usuario,
            conteudo="Primeiro post BTS!"
        )

        self.assertEqual(post.autor.username, "army")
        self.assertEqual(post.conteudo, "Primeiro post BTS!")