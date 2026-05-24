from django.contrib import admin
from .models import Perfil, Postagem, Comentario, Curtida

admin.site.register(Perfil)
admin.site.register(Postagem)
admin.site.register(Comentario)
admin.site.register(Curtida)