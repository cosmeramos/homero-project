from rest_framework import serializers
from .models import PecaTeatral, Adaptacao, Figurino, Cenario

class FigurinoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Figurino
        fields = ['id', 'personagem', 'descricao', 'imagem']

class CenarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cenario
        fields = ['id', 'nome_do_ambiente', 'descricao', 'imagem']

class PecaTeatralSerializer(serializers.ModelSerializer):
    class Meta:
        model = PecaTeatral
        fields = ['id', 'titulo', 'autor', 'ano_original']

class AdaptacaoSerializer(serializers.ModelSerializer):
    # Aqui está a mágica: estamos incluindo os detalhes completos
    # dos objetos relacionados, em vez de apenas seus IDs.
    peca = PecaTeatralSerializer(read_only=True)
    figurinos = FigurinoSerializer(many=True, read_only=True)
    cenarios = CenarioSerializer(many=True, read_only=True)

    class Meta:
        model = Adaptacao
        # Definimos os campos que queremos expor na nossa API
        fields = [
            'id', 
            'diretor', 
            'ano', 
            'sinopse',
            'link_script_pdf', 
            'peca',
            'figurinos',
            'cenarios'
        ]