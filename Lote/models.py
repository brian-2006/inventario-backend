from django.db import models

# Create your models here.
from django.db import models
from django.forms import ValidationError
from Insumo.models import Insumo
from decimal import Decimal

# Create your models here.
class Lote(models.Model):
    numerolote = models.CharField(db_column='numeroLote', max_length=25, blank=True, null=True)  # Field name made lowercase.
    cantidadtotal = models.IntegerField(db_column='cantidadTotal', blank=True, null=True)  # Field name made lowercase.
    fechavencimiento = models.DateField(db_column='fechaVencimiento', blank=True, null=True)  # Field name made lowercase.
    preciounitario = models.DecimalField(db_column='precioUnitario', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    preciototal = models.DecimalField(db_column='precioTotal', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.  
    fabricante = models.ForeignKey('Laboratorio', models.DO_NOTHING, db_column='fabricante', blank=True, null=True)
    registroinvima = models.CharField(db_column='registroInvima', max_length=50, null=True, blank=True, default=None)  # Field name made lowercase.
    fechavencimietnoinvima = models.DateField(db_column='fechaVencimietnoInvima', null=True, blank=True, default=None)  # Field name made lowercase.
    activate = models.BooleanField(default=True)

    class Meta:
        managed = False
        db_table = 'lote'

    def __str__(self):
        return self.numerolote

    @property
    def precio_total_calculado(self) -> Decimal:
       
        if self.cantidadtotal is not None and self.preciounitario is not None:
            return Decimal(self.cantidadtotal * self.preciounitario)
        return None

    def clean(self):
        if self.cantidadtotal < 0:
            raise ValidationError('la cantidad en el lote no puede ser menor a 0')



class Loteinsumo(models.Model):
    idlote = models.ForeignKey('Lote', on_delete=models.CASCADE, db_column='idLote')  # Field name made lowercase.
    id_presentacion = models.ForeignKey('Insumo.Presentacion',on_delete=models.CASCADE, db_column='id_presentacion', blank=True, null=True)
    id_clasificaciondm  = models.ForeignKey('Insumo.Clasificaciondm', on_delete=models.CASCADE, db_column='id_clasificaciondm', blank=True, null=True)
    activate = models.BooleanField(default=True)

    class Meta:
        managed = False
        db_table = 'loteinsumo'
        unique_together = ('idlote', 'id_presentacion')

    

class Laboratorio(models.Model):
    nombrelaboratorio = models.CharField(db_column='nombreLaboratorio', max_length=70)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'laboratorio'

    def __str__(self):
        return str(self.nombrelaboratorio)