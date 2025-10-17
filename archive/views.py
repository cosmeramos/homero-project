from rest_framework import generics
from .models import Adaptacao
from .serializers import AdaptacaoSerializer

# Esta View é para a lista de todas as adaptações.
class AdaptacaoListView(generics.ListAPIView):
    """
    Retorna uma lista de todas as adaptações cadastradas,
    ordenadas pelo ano mais recente primeiro.
    """
    queryset = Adaptacao.objects.all().order_by('-ano')
    serializer_class = AdaptacaoSerializer

# Esta View é para os detalhes de UMA adaptação específica.
class AdaptacaoDetailView(generics.RetrieveAPIView):
    """
    Retorna os detalhes de uma adaptação específica,
    incluindo seus figurinos e cenários.
    """
    queryset = Adaptacao.objects.all()
    serializer_class = AdaptacaoSerializer