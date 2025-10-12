from rest_framework import serializers
from .models import Dog, Breed

class BreedSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Breed
        fields = '__all__' # Include everything from the Breed model
        
class DogSerializer(serializers.ModelSerializer):
    
    breed_name = serializers.CharField(source='breed.name', read_only=True)
    
    class Meta:
        model = Dog
        fields = ['id', 'name', 'age', 'breed', 'breed_name', 'gender', 'color', 'favoritefood', 'favoritetoy']
        extra_kwargs = {
            'breed': {'write_only': True}
        }