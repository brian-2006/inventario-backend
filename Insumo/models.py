from django.db import models

# Create your models here.
class Insumo(models.Model):
    tipoinsumo = models.CharField(db_column='tipoInsumo', max_length=30, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = True
        db_table = 'insumo'

#Entidades de Medicamentos

class Medicamento(models.Model):
    idinsumo = models.ForeignKey('Insumo', models.DO_NOTHING, db_column='idInsumo')  # Field name made lowercase.
    nombregenerico = models.CharField(db_column='nombreGenerico', max_length=100, blank=True, null=True)  # Field name made lowercase.
    estadoregistroinvima = models.CharField(db_column='estadoRegistroInvima', max_length=20, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = True
        db_table = 'medicamento'


class Presentacion(models.Model):
    concentracion = models.CharField(max_length=50, blank=True, null=True)
    formulafarmaceutica = models.CharField(db_column='formulaFarmaceutica', max_length=50, blank=True, null=True)  # Field name made lowercase.
    presentacioncomercial = models.CharField(db_column='presentacionComercial', max_length=50, blank=True, null=True)  # Field name made lowercase.
    id_medicamento = models.ForeignKey('Medicamento', models.DO_NOTHING, db_column='id_Medicamento')  # Field name made lowercase.

    class Meta:
        managed = True
        db_table = 'Presentacion'

#Entidades de Dispositivos Medicos
class Dm(models.Model):
    nombredm = models.CharField(db_column='nombreDM', unique=True, max_length=30)  # Field name made lowercase.
    idinsumo = models.ForeignKey('Insumo', models.DO_NOTHING, db_column='idInsumo')  # Field name made lowercase.

    class Meta:
        managed = True
        db_table = 'dm'

class Clasificaciondm(models.Model):
    clasificacionriesgo = models.CharField(db_column='clasificacionRiesgo', max_length=10, blank=True, null=True)  # Field name made lowercase.
    vidautil = models.CharField(db_column='vidaUtil', max_length=10, blank=True, null=True)  # Field name made lowercase.
    id_dm = models.ForeignKey('Dm', models.DO_NOTHING, db_column='id_DM')  # Field name made lowercase.

    class Meta:
        managed = True
        db_table = 'ClasificacionDM'