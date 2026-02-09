from .models import Presentacion, Clasificaciondm

def deactivate_presentacion(id: int):

    instnacia = Presentacion.objects.get(pk = id)
    instnacia.activate = 0 
    instnacia.save()
    
    return instnacia

def deactivate_clasificacion():

    instnacia = Clasificaciondm.objects.get(pk = id)
    instnacia.activate = 0 
    instnacia.save()
    
    return instnacia