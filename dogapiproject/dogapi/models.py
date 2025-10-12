from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Breed(models.Model):
    #Dog Breed Characteristics
    size_choices = [ # tuple to be used for size
        ('Tiny', 'Tiny'),
        ('Small', 'Small'),
        ('Medium', 'Medium'),
        ('Large', 'Large'),
    ]
    
    name = models.CharField(max_length=100, unique=True) # Different dog breeds have unique names
    size = models.CharField(max_length=10, choices=size_choices)
    
    # All these variables are rated 1 to 5
    friendliness = models.IntegerField (
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    trainability = models.IntegerField (
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    sheddingamount = models.IntegerField (
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    exerciseneeds = models.IntegerField (
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    
    def __str__(self):
        return self.name
    
class Dog(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    
    breed = models.ForeignKey(Breed, related_name='dogs', on_delete=models.CASCADE) # If the breed is deleted then every dog of that breed will also be deleted
    
    gender = models.CharField(max_length=50)
    color = models.CharField(max_length=50)
    favoritefood = models.CharField(max_length=100)
    favoritetoy = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name