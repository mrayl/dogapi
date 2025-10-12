from django.shortcuts import render
from rest_framework import viewsets
from .models import Dog, Breed
from .serializers import DogSerializer, BreedSerializer

# Create your views here.
class BreedViewSet(viewsets.ModelViewSet):
    # Allows Breeds to be edited
    
    queryset = Breed.objects.all()
    serializer_class = BreedSerializer
    
class DogViewSet(viewsets.ModelViewSet):
    # Allos dogs to be edited
    
    queryset = Dog.objects.all()
    serializer_class = DogSerializer