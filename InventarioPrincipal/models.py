from django.db import models

# Create your models here.
class Inventarioprincipal(models.Model):
    cantidadtotal = models.IntegerField(db_column='cantidadTotal', blank=True, null=True)  # Field name made lowercase.
    preciototal = models.DecimalField(db_column='precioTotal', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    create_at = models.DateTimeField()
    update_at = models.DateTimeField()
    update_by = models.IntegerField(blank=True, null=True)
    deleted_at = models.DateTimeField()
    deleted_by = models.IntegerField(blank=True, null=True)
    is_deleted = models.IntegerField()
    id_tipoinventario = models.ForeignKey('Tipoinventario', models.DO_NOTHING, db_column='id_tipoInventario', blank=True, null=True)  # Field name made lowercase.
    nombrecompleto = models.CharField(db_column='nombreCompleto', max_length=70)  # Field name made lowercase.
    medicamento = models.ForeignKey('Insumo.Presentacion', models.DO_NOTHING, db_column='medicamento', blank=True, null=True)
    dm = models.ForeignKey('Insumo.Clasificaciondm', models.DO_NOTHING, db_column='dm', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'InventarioPrincipal'


class Inventarioprincipal(models.Model):
    cantidadtotal = models.IntegerField(db_column='cantidadTotal', blank=True, null=True)  # Field name made lowercase.
    preciototal = models.DecimalField(db_column='precioTotal', max_digits=10, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    create_at = models.DateTimeField()
    update_at = models.DateTimeField()
    update_by = models.IntegerField(blank=True, null=True)
    deleted_at = models.DateTimeField()
    deleted_by = models.IntegerField(blank=True, null=True)
    is_deleted = models.IntegerField()
    id_tipoinventario = models.ForeignKey('Tipoinventario', models.DO_NOTHING, db_column='id_tipoInventario', blank=True, null=True)  # Field name made lowercase.
    medicamento = models.ForeignKey('Insumo.Presentacion', models.DO_NOTHING, db_column='medicamento', blank=True, null=True)
    dm = models.ForeignKey('Insumo.Clasificaciondm', models.DO_NOTHING, db_column='dm', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'InventarioPrincipal'



class Tipoinventario(models.Model):
    nombre = models.CharField(max_length=50)
    tipo = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tipoInventario'

    def __str__(self):
        return self.nombre