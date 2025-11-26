from django.db import models
from django.utils import timezone
# Create your models here.
from typing import Iterable
from decimal import Decimal
from Lote.models import Lote



class Inventarioprincipal(models.Model):
    cantidadtotal = models.IntegerField(db_column='cantidadTotal', blank=True, null=True)  # Field name made lowercase.
    preciototal = models.DecimalField(db_column='precioTotal', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now_add=True)
    update_by = models.IntegerField()
    deleted_at = models.DateTimeField(auto_now=True)
    deleted_by = models.IntegerField(blank=True, null=True)
    is_deleted = models.IntegerField(default=0)
    id_tipoinventario = models.ForeignKey('Tipoinventario', models.DO_NOTHING, db_column='id_tipoInventario', blank=True, null=True)  # Field name made lowercase.
    medicamento = models.ForeignKey('Insumo.Presentacion', models.DO_NOTHING, db_column='medicamento', blank=True, null=True)
    dm = models.ForeignKey('Insumo.Clasificaciondm', models.DO_NOTHING, db_column='dm', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'inventarioprincipal'

    @property
    def cantidadTotal(self, lotes: Iterable[Lote]):
        precio_total: Decimal = Decimal("0.00")  # inicializar como Decimal

        for i in lotes:
            if i.preciototal is not None:  # por si hay nulos en la BD
                precio_total += Decimal(i.preciototal)

        return precio_total



class Tipoinventario(models.Model):
    nombre = models.CharField(max_length=50)
    tipo = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tipoinventario'

    def __str__(self):
        return self.nombre