from django.db.models import F
from .models import Tipoinventario, Inventarioprincipal
from typing import List, Iterable

from Lote.models import Lote, Loteinsumo

#importamos modelos necesarios
from RecepcionTecnica.models import Recepciontecnica

def list_type_inventory_options():
    return Tipoinventario.objects.all()

def get_inventory_list(tipo_inventario: Tipoinventario) -> Iterable[Inventarioprincipal]:
    registros = Inventarioprincipal.objects.select_related("id_tipoinventario").filter(id_tipoinventario = tipo_inventario)
    return registros

def get_inventory_reposicion(id_inventory: int) -> List[dict]:
    """
    Recorre Recepciontecnica (compatible con MySQL), toma el Lote y su Loteinsumo
    para determinar si es Medicamento o Dispositivo Médico, y retorna los objetos
    con llaves EXACTAS más la fecha de la recepción (llave 'fecha').
    """
    resultados: List[dict] = []

    recepciones = (
        Recepciontecnica.objects
        .select_related(
            "id_lote",
            "id_lote__fabricante",
            "id_inventarioprincipal",
        )
        .filter(id_inventarioprincipal=id_inventory).order_by('-fecha')
    )

    # Mapeo para evitar duplicados exactos (opcional): clave por (lote_id, fecha)
    vistos = set()

    for rec in recepciones:
        lote = rec.id_lote
        if not lote:
            continue

        # Buscar el Loteinsumo de ese lote
        li = (
            Loteinsumo.objects
            .select_related(
                "id_presentacion",
                "id_presentacion__id_medicamento",
                "id_clasificaciondm",
                "id_clasificaciondm__id_dm",
            )
            .filter(idlote=lote)
            .first()
        )
        if not li:
            continue

        # Evitar duplicados exactos
        key = (lote.id, rec.fecha)
        if key in vistos:
            continue
        vistos.add(key)

        # Medicamento
        if li.id_presentacion_id:
            presentacion = li.id_presentacion
            med = presentacion.id_medicamento if presentacion else None
            nombre = " ".join(
                str(x) for x in [
                    getattr(med, "nombregenerico", None),
                    getattr(presentacion, "presentacioncomercial", None),
                    getattr(presentacion, "concentracion", None),
                    getattr(presentacion, "formulafarmaceutica", None),
                ] if x not in (None, "", "None")
            ).strip()

            resultados.append({
                "fecha": rec.fecha,
                "Nombre medicamento": nombre or "",
                "lote": getattr(lote, "numerolote", None),
                "fecha de vencimiento": getattr(lote, "fechavencimiento", None),
                "precio unitario": getattr(lote, "preciounitario", None),
                "cantidad total": getattr(lote, "cantidadtotal", None),
                "precio total": getattr(lote, "preciototal", None),
                "registro Invima": getattr(lote, "registroinvima", None),
                "fecha vencimiento invima": getattr(lote, "fechavencimietnoinvima", None),
                "fabricante": getattr(getattr(lote, "fabricante", None), "nombrelaboratorio", None),
            })
            continue

        # Dispositivo Médico
        if li.id_clasificaciondm_id:
            clas = li.id_clasificaciondm
            dm = getattr(clas, "id_dm", None)
            resultados.append({
                "fecha": rec.fecha,
                "Nombre dm": getattr(dm, "nombredm", None),
                "lote": getattr(lote, "numerolote", None),
                "fecha de vencimiento": getattr(lote, "fechavencimiento", None),
                "precio unitario": getattr(lote, "preciounitario", None),
                "cantidad total": getattr(lote, "cantidadtotal", None),
                "precio total": getattr(lote, "preciototal", None),
                "registro Invima": getattr(lote, "registroinvima", None),
                "fecha vencimiento invima": getattr(lote, "fechavencimietnoinvima", None),
                "fabricante": getattr(getattr(lote, "fabricante", None), "nombrelaboratorio", None),
                "vida util": getattr(clas, "vidautil", None),
                "clasificaion riesgo": getattr(clas, "clasificacionriesgo", None),
            })

    return resultados
