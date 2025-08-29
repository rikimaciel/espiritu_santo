from django.db import models

class Inquilino(models.Model):
    nombre = models.CharField(max_length=100)
    piso = models.IntegerField()
    departamento = models.CharField(max_length=10)
    numero_nis = models.CharField(max_length=50, unique=True)
    fecha_pago_alquiler = models.DateField(null=True, blank=True)
    numero_factura = models.CharField(max_length=50, blank=True)

def __str__(self):
        return f"{self.nombre} - Piso {self.piso}, Departamento {self.departamento}"