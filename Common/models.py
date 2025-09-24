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
    fabricante = models.CharField(max_length=50, blank=True, null=True)
    registroinvima = models.CharField(db_column='registroInvima', max_length=50, blank=True, null=True)  # Field name made lowercase.
    fechavencimietnoinvima = models.DateField(db_column='fechaVencimietnoInvima', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = True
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
    id_clasificaciondm = models.ForeignKey('Insumo.Clasificaciondm', on_delete=models.CASCADE, db_column='id_clasificaciondm', blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'LoteInsumo'



class Inventarioprincipal(models.Model):
    cantidadtotal = models.IntegerField(db_column='cantidadTotal', blank=True, null=True)  # Field name made lowercase.
    preciototal = models.DecimalField(db_column='precioTotal', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    update_by = models.IntegerField(blank=True, null=True)
    deleted_at = models.DateTimeField(auto_now=True)
    deleted_by = models.IntegerField(blank=True, null=True)
    is_deleted = models.BooleanField(default = False)
    id_tipoinventario = models.ForeignKey('Tipoinventario', on_delete=models.CASCADE, db_column='id_tipoInventario', blank=True, null=True)  # Field name made lowercase.
    nombrecompleto = models.CharField(db_column='nombreCompleto', max_length=70)  # Field name made lowercase.

    class Meta:
        managed = True
        db_table = 'inventarioPrincipal'


class Tipoinventario(models.Model):
    nombre = models.CharField(max_length=50)
    tipo = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'tipoInventario'

    def __str__(self):
        return self.nombre