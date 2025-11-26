from django.db import models

# Create your models here.

class Usuarios(models.Model):
    id = models.IntegerField(primary_key=True)  # debe coincidir con la PK de tu tabla real
    name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=150)

    class Meta:
        managed = False              # Django NO debe crear ni modificar esta tabla
        db_table = 'users'        # nombre exacto de la tabla en MySQL
        app_label = 'Usuarios'


    def __str__(self):
        return f"{self.name} {self.last_name}"