#import uuid
from django.db import models

# Create your models here.

class Usuario(models.Model):
    id=models.CharField(max_length=10, primary_key=True)
    nombre = models.CharField(max_length=50)
    
    def __str__(self):
        return self.nombre
    
class Video(models.Model):
   # id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100)
    nombre = models.CharField(max_length=100)
    archivo = models.FileField(upload_to="videos/%Y/%m/%d")
    extension = models.CharField(max_length=5)
    tamano = models.FloatField()
    
    def __str__(self):
        return self.titulo
    
    class Meta:
        ordering =['-id']
