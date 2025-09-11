from django.db import models

# Create your models here.

class Recepciontecnica(models.Model):
    fecha = models.DateField(blank=True, null=True)
    hora = models.TimeField(blank=True, null=True)
    numerofactura = models.CharField(db_column='numeroFactura', max_length=50, blank=True, null=True)  # Field name made lowercase.
    proveedor = models.CharField(max_length=30, blank=True, null=True)
    estadoembalaje = models.CharField(db_column='estadoEmbalaje', max_length=20, blank=True, null=True)  # Field name made lowercase.
    condiciontransporte = models.CharField(db_column='condicionTransporte', max_length=2, blank=True, null=True)  # Field name made lowercase.
    quienrealiza = models.CharField(db_column='quienRealiza', max_length=20, blank=True, null=True)  # Field name made lowercase.
    observaciones = models.CharField(max_length=200, blank=True, null=True)
    id_insumo = models.ForeignKey('Insumo.Insumo', models.DO_NOTHING, db_column='id_Insumo')  # Field name made lowercase.
    id_lote = models.ForeignKey('Common.Lote', models.DO_NOTHING, db_column='id_Lote')  # Field name made lowercase.
    id_inventarioprincipal = models.ForeignKey('Common.Inventarioprincipal', models.DO_NOTHING, db_column='id_InventarioPrincipal')  # Field name made lowercase.
    id_usuario = models.IntegerField(db_column='id_Usuario', blank=True, null=True)  # Field name made lowercase.
    create_at = models.DateTimeField(blank=True, null=True)
    update_at = models.DateTimeField(blank=True, null=True)
    update_by = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'RecepcionTecnica'