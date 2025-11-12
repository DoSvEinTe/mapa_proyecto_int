from django.db import models

class Ubicacion(models.Model):
    nombre = models.CharField(max_length=255)
    # Usamos DecimalField para precisión en latitud y longitud
    latitud = models.DecimalField(max_digits=10, decimal_places=7)
    longitud = models.DecimalField(max_digits=10, decimal_places=7)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} ({self.latitud}, {self.longitud})"
