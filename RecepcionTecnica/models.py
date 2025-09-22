from django.db import models

# Create your models here.

class Recepciontecnica(models.Model):
    id = models.BigAutoField(primary_key=True)
    fecha = models.DateField(blank=True, null=True)
    hora = models.TimeField(blank=True, null=True)
    numerofactura = models.CharField(db_column='numeroFactura', max_length=50, blank=True, null=True)  # Field name made lowercase.
    proveedor = models.CharField(max_length=30, blank=True, null=True)
    estadoembalaje = models.CharField(db_column='estadoEmbalaje', max_length=20, blank=True, null=True)  # Field name made lowercase.
    condiciontransporte = models.CharField(db_column='condicionTransporte', max_length=2, blank=True, null=True)  # Field name made lowercase.
    quienrealiza = models.CharField(db_column='quienRealiza', max_length=20, blank=True, null=True)  # Field name made lowercase.
    observaciones = models.CharField(max_length=200, blank=True, null=True)
    id_usuario = models.IntegerField(db_column='id_Usuario', blank=True, null=True)  # Field name made lowercase.
    create_at = models.DateTimeField(blank=True, null=True)
    update_at = models.DateTimeField(blank=True, null=True)
    update_by = models.IntegerField(blank=True, null=True)
    id_insumo = models.BigIntegerField(db_column='id_Insumo')  # Field name made lowercase.
    id_inventarioprincipal = models.CharField(db_column='id_InventarioPrincipal', max_length=50, blank=True, null=True)  # Field name made lowercase.
    id_lote = models.CharField(max_length=50, blank=True, null=True)
    tipoacta = models.CharField(db_column='tipoActa', max_length=20)  # Field name made lowercase.

    class Meta:
        managed = True
        db_table = 'Recepciontecnica'