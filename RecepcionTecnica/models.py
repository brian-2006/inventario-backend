from django.db import models
from django.utils import timezone
from Usuarios.models import Usuarios

# Create your models here.

class Proveedor(models.Model):
    nombreproveedor = models.CharField(db_column='nombreProveedor', max_length=70)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'proveedor'

    def __str__(self):
        return str(self.nombreproveedor)

class Recepciontecnica(models.Model):
    id = models.BigAutoField(primary_key=True)
    fecha = models.DateField(auto_now_add=True)
    hora = models.TimeField(auto_now = True)
    numerofactura = models.CharField(db_column='numeroFactura', max_length=50, blank=True, null=True)  # Field name made lowercase.
    proveedor = models.ForeignKey('Proveedor', models.DO_NOTHING, db_column='proveedor', blank=True, null=True)
    estadoembalaje = models.CharField(db_column='estadoEmbalaje', max_length=20, blank=True, null=True)  # Field name made lowercase.
    condiciontransporte = models.CharField(db_column='condicionTransporte', max_length=2, blank=True, null=True)  # Field name made lowercase.
    quienrealiza = models.ForeignKey(Usuarios, models.DO_NOTHING, db_column='quienrealiza', blank=True, null=True, related_name='recepciones')  # Field name made lowercase.
    observaciones = models.CharField(max_length=200, blank=True, null=True)
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    update_by = models.IntegerField(blank=True, null=True)
    id_inventarioprincipal = models.ForeignKey('InventarioPrincipal.Tipoinventario', models.DO_NOTHING, db_column='id_InventarioPrincipal', blank=True, null=True)  # Field name made lowercase.
    id_lote = models.ForeignKey('Lote.Lote', on_delete=models.CASCADE, db_column='id_lote', blank=True, null=True)
    tipoacta = models.CharField(db_column='tipoActa', max_length=20)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'RecepcionTecnica'