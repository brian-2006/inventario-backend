from django.db import models
from django.forms import ValidationError
from Insumo.models import Insumo


# Create your models here.
class Lote(models.Model):
    numerolote = models.CharField(db_column='numeroLote', max_length=25, blank=True, null=True)  # Field name made lowercase.
    cantidadtotal = models.IntegerField(db_column='cantidadTotal', blank=True, null=True)  # Field name made lowercase.
    fechavencimiento = models.DateField(db_column='fechaVencimiento', blank=True, null=True)  # Field name made lowercase.
    preciounitario = models.FloatField(db_column='precioUnitario', blank=True, null=True)  # Field name made lowercase.
    preciototal = models.FloatField(db_column='precioTotal', blank=True, null=True)  # Field name made lowercase.
    fabricante = models.CharField(max_length=50, blank=True, null=True)
    registroinvima = models.CharField(db_column='registroInvima', max_length=50, blank=True, null=True)  # Field name made lowercase.
    fechavencimietnoinvima = models.DateField(db_column='fechaVencimietnoInvima', blank=True, null=True)  # Field name made lowercase.7


    class Meta:
        managed = True
        db_table = 'Lote'

    @property
    def precio_total_calculado(self) -> float:
       
        if self.cantidadtotal is not None and self.preciounitario is not None:
            return self.cantidadtotal * self.preciounitario
        return None

    def clean(self):
        if self.cantidadtotal < 0:
            raise ValidationError('la cantidad en el lote no puede ser menor a 0')



class Loteinsumo(models.Model):
    idlote = models.IntegerField(db_column='idLote')  # Field name made lowercase.
    id_presentacion = models.ForeignKey('Insumo.Presentacion', models.DO_NOTHING, db_column='id_presentacion', blank=True, null=True)
    id_clasificaciondm = models.ForeignKey('Insumo.Clasificaciondm', models.DO_NOTHING, db_column='id_clasificaciondm', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'LoteInsumo'


class Inventarioprincipal(models.Model):
    cantidadtotal = models.IntegerField(db_column='cantidadTotal', blank=True, null=True)  # Field name made lowercase.
    preciototal = models.FloatField(db_column='precioTotal', blank=True, null=True)  # Field name made lowercase.
    cantidadporinsumo = models.IntegerField(db_column='cantidadPorInsumo', blank=True, null=True)  # Field name made lowercase.
    create_at = models.DateTimeField()
    update_at = models.DateTimeField()
    update_by = models.IntegerField(blank=True, null=True)
    deleted_at = models.DateTimeField()
    deleted_by = models.IntegerField(blank=True, null=True)
    is_deleted = models.IntegerField()
    id_tipoinventario = models.ForeignKey('Tipoinventario', models.DO_NOTHING, db_column='id_tipoInventario', blank=True, null=True)  # Field name made lowercase.
    nombrecompleto = models.CharField(db_column='nombreCompleto', max_length=70)  # Field name made lowercase.


    class Meta:
        managed = True
        db_table = 'InventarioPrincipal'


class Tipoinventario(models.Model):
    nombre = models.CharField(max_length=50)
    tipo = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'tipoInventario'