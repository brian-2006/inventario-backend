from django.db import models

# Create your models here.

class Usuarios(models.Model):
    idusuario = models.IntegerField(primary_key=True)  # debe coincidir con la PK de tu tabla real
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=150)

    class Meta:
        managed = False              # Django NO debe crear ni modificar esta tabla
        db_table = 'usuario'        # nombre exacto de la tabla en MySQL
        app_label = 'Usuarios'


    def __str__(self):
        return f"{self.nombre} {self.apellido}"