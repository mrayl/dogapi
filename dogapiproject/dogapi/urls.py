from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DogViewSet, BreedViewSet

# router that dog and breed viewsets will be registered to
router = DefaultRouter()
router.register(r'dogs', DogViewSet, basename='dog')
router.register(r'breeds', BreedViewSet, basename='breed')

urlpatterns = [
    path('', include(router.urls)),
]