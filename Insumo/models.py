from django.db import models

# Create your models here.
class Insumo(models.Model):
    tipoinsumo = models.CharField(db_column='tipoInsumo', max_length=30, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'insumo'

    def __str__(self):
        return self.tipoinsumo

#Entidades de Medicamentos

class Medicamento(models.Model):
    idinsumo = models.ForeignKey('Insumo', models.DO_NOTHING, db_column='idInsumo')  # Field name made lowercase.
    nombregenerico = models.CharField(db_column='nombreGenerico', max_length=100, blank=True, null=True)  # Field name made lowercase.
    estadoregistroinvima = models.CharField(db_column='estadoRegistroInvima', max_length=20, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'medicamento'

    def __str__(self):
        return self.nombregenerico


class Presentacion(models.Model):
    concentracion = models.CharField(max_length=50, blank=True, null=True)
    formulafarmaceutica = models.CharField(db_column='formulaFarmaceutica', max_length=50, blank=True, null=True)  # Field name made lowercase.
    presentacioncomercial = models.CharField(db_column='presentacionComercial', max_length=50, blank=True, null=True)  # Field name made lowercase.
    id_medicamento = models.ForeignKey('Medicamento', on_delete=models.CASCADE, db_column='id_Medicamento',)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Presentacion'

    def __str__(self):
        name = ""
        full_name_list = [self.id_medicamento, self.concentracion, self.presentacioncomercial, self.formulafarmaceutica]
        name = " ".join(str(i) for i in full_name_list if i not in (None, "", "None"))
        return name




#Entidades de Dispositivos Medicos
class Dm(models.Model):
    nombredm = models.CharField(db_column='nombreDM', unique=True, max_length=30)  # Field name made lowercase.
    idinsumo = models.ForeignKey('Insumo', models.DO_NOTHING, db_column='idInsumo')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'dm'

    def __str__(self):
        return self.nombredm

class Clasificaciondm(models.Model):
    clasificacionriesgo = models.CharField(db_column='clasificacionRiesgo', max_length=10, blank=True, null=True)  # Field name made lowercase.
    vidautil = models.CharField(db_column='vidaUtil', max_length=10, blank=True, null=True)  # Field name made lowercase.
    id_dm = models.ForeignKey('Dm', on_delete=models.CASCADE, db_column='id_DM', )  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ClasificacionDM'

    def __str__(self):
        return str(self.id_dm)



#Tablas catalogo
class Concentracion(models.Model):
    concentracion = models.CharField(max_length=70)

    class Meta:
        managed = False
        db_table = 'Concentracion'

    def __str__(self):
        return self.concentracion

class Formafarmaceutica(models.Model):
    nombreforma = models.CharField(db_column='nombreForma', max_length=70)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'FormaFarmaceutica'

    def __str__(self):
        return self.nombreforma

class Presentacioncomercial(models.Model):
    nombrepresentacion = models.CharField(db_column='nombrePresentacion', max_length=70)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PresentacionComercial'

    def __str__(self):
        return self.nombrepresentacion