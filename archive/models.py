from django.db import models

class PecaTeatral(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)
    ano_original = models.PositiveIntegerField()

    def __str__(self):
        return f'{self.titulo} ({self.autor})'

class Adaptacao(models.Model):
    peca = models.ForeignKey(PecaTeatral, on_delete=models.CASCADE, related_name='adaptacoes')
    diretor = models.CharField(max_length=150)
    ano = models.PositiveIntegerField()
    sinopse = models.TextField(blank=True)

    def __str__(self):
        return f'{self.peca.titulo} - Adaptação ({self.ano})'
    
    link_script_pdf = models.URLField(max_length=500, blank=True, null=True, help_text="Cole aqui o link de compartilhamento (Drive, MediaFire, etc.)")

# Modelo para o Figurino
class Figurino(models.Model):
    # Link para a Adaptação a que este figurino pertence
    adaptacao = models.ForeignKey(Adaptacao, on_delete=models.CASCADE, related_name='figurinos')
    personagem = models.CharField(max_length=100)
    descricao = models.TextField()
    # Campo para upload de imagem. As imagens serão salvas na pasta 'uploads/figurinos/'
    imagem = models.ImageField(upload_to='figurinos/', blank=True, null=True)

    def __str__(self):
        return f'Figurino para {self.personagem} ({self.adaptacao})'

# Modelo para o Cenário
class Cenario(models.Model):
    # Link para a Adaptação
    adaptacao = models.ForeignKey(Adaptacao, on_delete=models.CASCADE, related_name='cenarios')
    nome_do_ambiente = models.CharField(max_length=150, help_text="Ex: Sala de Estar, Floresta Encantada")
    descricao = models.TextField()
    imagem = models.ImageField(upload_to='cenarios/', blank=True, null=True)
    
    def __str__(self):
        return f'{self.nome_do_ambiente} ({self.adaptacao})'