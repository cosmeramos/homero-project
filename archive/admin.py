from django.contrib import admin
from .models import PecaTeatral, Adaptacao, Figurino, Cenario

class FigurinoInline(admin.TabularInline):
    model = Figurino
    extra = 1 # Quantos campos vazios para adicionar um novo figurino devem aparecer

class CenarioInline(admin.TabularInline):
    model = Cenario
    extra = 1 # O mesmo para cenários

class AdaptacaoAdmin(admin.ModelAdmin):
    inlines = [
        FigurinoInline,
        CenarioInline,
    ]
    list_display = ('__str__', 'diretor', 'ano')
    list_filter = ('ano', 'diretor')

admin.site.register(PecaTeatral)
admin.site.register(Adaptacao, AdaptacaoAdmin)