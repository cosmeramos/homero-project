from django.urls import path
from .views import AdaptacaoListView, AdaptacaoDetailView

urlpatterns = [
    path('adaptacoes/', AdaptacaoListView.as_view(), name='adaptacao-list'),
    path('adaptacoes/<int:pk>/', AdaptacaoDetailView.as_view(), name='adaptacao-detail'),
]