from . import utils as loteTools
#from RecepcionTecnica import selectors, utils
import pandas as pd
#importacion de tipos para notacion
from typing import List, Iterable, Literal

#campos para fecha de django
from datetime import date, timedelta
from dateutil.relativedelta import relativedelta 
from django.core.exceptions import ObjectDoesNotExist
#cmapos para concatenacion
from django.db.models import Value, CharField
from django.db.models.functions import Concat, Coalesce

import pandas as pd
from django.http import HttpResponse
from django.utils.dateparse import parse_date
from RecepcionTecnica.models import Recepciontecnica
from . import selectors as inv_selectors

#se importan lo modelos necesarios
from Lote.models import Lote, Loteinsumo
from Insumo.models import Presentacion, Clasificaciondm
from InventarioPrincipal.models import Tipoinventario, Inventarioprincipal

class InventarioPrincipalService:
    def __init__(self, nombre_tipo_inventario):
        self.nombre_tipo_inventario = nombre_tipo_inventario

    def get_inventory_rows_json(self):
        rows = loteTools.get_inventory_rows(self.nombre_tipo_inventario)
        loteRows = loteTools.get_list_inventory_lot_rows(self.nombre_tipo_inventario)

        

        return {
            'rows': rows,
            'loteRows': loteRows
        }


def get_reposicion_data(id_inventory: int) -> list[dict]:
    """Servicio que delega al selector y retorna la lista de objetos para reposición."""
    return inv_selectors.get_inventory_reposicion(id_inventory)

def reporte_reposicion(data):
    """Genera un archivo Excel a partir de la lista de objetos enviada por el front."""
    if not isinstance(data, list):
        data = []

    df = pd.DataFrame(data)

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        'attachment; filename="reporte_reposicion.xlsx"'
    )
    df.to_excel(response, index=False)
    return response
    
def reporte_reposicion_dm_copy(id_inventory):
    """Genera un archivo Excel a partir de la lista de objetos enviada por el front."""

    reposicon = Recepciontecnica.objects.filter(id_inventarioprincipal = id_inventory)

    qs = reposicon.values(
        'id_lote__loteinsumo__id_clasificaciondm__id_dm__nombredm',
        'id_lote__numerolote',
        'fecha',
        'id_lote__fechavencimiento',
        'id_lote__preciounitario',
        'id_lote__cantidadtotal',
        'id_lote__preciototal',
        'id_lote__registroinvima',
        'id_lote__fabricante',
        'id_lote__loteinsumo__id_clasificaciondm__vidautil',
        'id_lote__loteinsumo__id_clasificaciondm__clasificacionriesgo',
    )


    columns_map = {
        'id_lote__loteinsumo__id_clasificaciondm__id_dm__nombredm': 'NOMBRE DM',
        'id_lote__numerolote': 'LOTE',
        'fecha': 'FECHA',
        'id_lote__fechavencimiento': 'FECHA VENCIMIENTO',
        'id_lote__preciounitario': 'PRECIO UNITARIO',
        'id_lote__cantidadtotal': 'CANTIDAD TOTAL',
        'id_lote__preciototal': 'PRECIO TOTAL',
        'id_lote__registroinvima': 'REGISTRO INVIMA',
        'id_lote__fabricante': 'FABRICANTE',
        'id_lote__loteinsumo__id_clasificaciondm__vidautil': 'VIDA UTIL',
        'id_lote__loteinsumo__id_clasificaciondm__clasificacionriesgo': 'CLASIFICACION DE RIESGO',
    }

    df = pd.DataFrame(list(qs))
    df = df.rename(columns=columns_map)

    print(df)


    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        'attachment; filename="reporte_reposicion.xlsx"'
    )
    df.to_excel(response, index=False)
    return response

def reporte_reposicion_medicamento_copy(id_inventory):
    """Genera un archivo Excel a partir de la lista de objetos enviada por el front."""

    reposicon = Recepciontecnica.objects.filter(id_inventarioprincipal = id_inventory)

    qs = reposicon.values(
        'id_lote__loteinsumo__id_presentacion__id_medicamento__nombregenerico',
        'id_lote__loteinsumo__id_presentacion__concentracion',
        'id_lote__loteinsumo__id_presentacion__formulafarmaceutica',
        'id_lote__loteinsumo__id_presentacion__presentacioncomercial',
        'id_lote__numerolote',
        'fecha',
        'id_lote__fechavencimiento',
        'id_lote__preciounitario',
        'id_lote__cantidadtotal',
        'id_lote__preciototal',
        'id_lote__registroinvima',
        'id_lote__fabricante',
    )


    columns_map = {
        'id_lote__loteinsumo__id_presentacion__id_medicamento__nombregenerico': 'NOMBRE MEDICAMENTO',
        'id_lote__loteinsumo__id_presentacion__concentracion': 'CONCENTRACION',
        'id_lote__loteinsumo__id_presentacion__formulafarmaceutica': 'FORMA FARMACEUTICA',
        'id_lote__loteinsumo__id_presentacion__presentacioncomercial': 'PRESENTACION COMERCIAL',
        'id_lote__numerolote': 'LOTE',
        'fecha': 'FECHA',
        'id_lote__fechavencimiento': 'FECHA VENCIMIENTO',
        'id_lote__preciounitario': 'PRECIO UNITARIO',
        'id_lote__cantidadtotal': 'CANTIDAD TOTAL',
        'id_lote__preciototal': 'PRECIO TOTAL',
        'id_lote__registroinvima': 'REGISTRO INVIMA',
        'id_lote__fabricante': 'FABRICANTE',

    }

    df = pd.DataFrame(list(qs))
    df = df.rename(columns=columns_map)

    print(df)


    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        'attachment; filename="reporte_reposicion.xlsx"'
    )
    df.to_excel(response, index=False)
    return response
   

# Reporte desde lista de números de lote proporcionados por el front
def exportar_excel(startDate: str | None, endDate: str | None, lotNumbers):

    print(f'''
    starDate: {startDate}
    endDate: {endDate}
    lotNumbers: {lotNumbers}
    ''')

    lot_numbers = []    

    for loteArray in lotNumbers:
        for i in loteArray:
            lot_numbers.append(str(i["numero lote"]))

    # 1️⃣ Normalizar entrada
    # lot_numbers = [str(x) for x in (lotNumbers or []) if x not in (None, "")]
    start_date = pd.to_datetime(startDate) if startDate else None
    end_date = pd.to_datetime(endDate) if endDate else None

    from Lote.models import Loteinsumo  # import local

    # 2️⃣ Query de Loteinsumo navegando FKs y filtrando por números de lote
    queryset = Loteinsumo.objects.filter(
        id_presentacion__isnull=False,
        idlote__numerolote__in=lot_numbers,
    ).values(
        'id_presentacion__id_medicamento__nombregenerico',
        'id_presentacion__concentracion',
        'id_presentacion__formulafarmaceutica',
        'id_presentacion__presentacioncomercial',
        'idlote__numerolote',
        'idlote__fechavencimiento',
        'idlote__registroinvima',
        'idlote__fechavencimietnoinvima',
        'idlote__cantidadtotal',
        'idlote__preciounitario',
        'idlote__preciototal',
        'idlote__fabricante__nombrelaboratorio',
    )

    # 3️⃣ Filtro por rango de vencimiento (idlote__fechavencimiento)
    if start_date is not None and end_date is None:
        current_date = pd.Timestamp.today().normalize()
        queryset = queryset.filter(idlote__fechavencimiento__range=(start_date, current_date))
    if end_date is not None and start_date is None:
        fecha_inicio_defecto = pd.to_datetime("1970-01-01")
        queryset = queryset.filter(idlote__fechavencimiento__range=(fecha_inicio_defecto, end_date))
    if start_date is not None and end_date is not None:
        queryset = queryset.filter(idlote__fechavencimiento__range=(start_date, end_date))

    # 4️⃣ DataFrame y columnas
    # Salida requerida: una sola columna 'NOMBRE' que concatena los atributos del medicamento/presentación
    fields = [
        'NOMBRE',
        'LOTE',
        'FECHA VENCIMIENTO LOTE',
        'REGISTRO INVIMA',
        'FECHA VENCIMIENTO REGISTRO INVIMA',
        'CANTIDAD',
        'PRECIO UNITARIO',
        'PRECIO TOTAL',
        'LABORATORIO',
    ]

    columns_map = {
        'id_presentacion__id_medicamento__nombregenerico': 'NOMBRE GENERICO',
        'id_presentacion__concentracion': 'CONCENTRACION',
        'id_presentacion__formulafarmaceutica': 'FORMA FARMACEUTICA',
        'id_presentacion__presentacioncomercial': 'PRESENTACION COMERCIAL',
        'idlote__numerolote': 'LOTE',
        'idlote__fechavencimiento': 'FECHA VENCIMIENTO LOTE',
        'idlote__registroinvima': 'REGISTRO INVIMA',
        'idlote__fechavencimietnoinvima': 'FECHA VENCIMIENTO REGISTRO INVIMA',
        'idlote__cantidadtotal': 'CANTIDAD',
        'idlote__preciounitario': 'PRECIO UNITARIO',
        'idlote__preciototal': 'PRECIO TOTAL',
        'idlote__fabricante__nombrelaboratorio': 'LABORATORIO',
    }

    rows = list(queryset)
    df = pd.DataFrame(rows)
    if not df.empty:
        # Renombrar primero para trabajar con nombres finales
        df = df.rename(columns=columns_map)
        # Construir 'NOMBRE' a partir de columnas ya renombradas
        def build_name(row):
            parts = [
                row.get('NOMBRE GENERICO'),
                row.get('CONCENTRACION'),
                row.get('PRESENTACION COMERCIAL'),
                row.get('FORMA FARMACEUTICA'),
            ]
            parts = [str(p) for p in parts if p not in (None, '', 'None')]
            return " ".join(parts)

        df['NOMBRE'] = df.apply(build_name, axis=1)

        # Asegurar columnas requeridas y orden
        for col in fields:
            if col not in df.columns:
                df[col] = None
        df = df[fields]

    # 5️⃣ Excel response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        f'attachment; filename="reporte_inventario_lotes_filtrados_{startDate}_{endDate}.xlsx"'
    )
    df.to_excel(response, index=False)
    return response

def exportar_excel_correction(startDate: str | None, endDate: str | None, q: str | None, inventory: str):
    from Lote.models import Loteinsumo 

    print(f'entrando en servicio\n')

    queryset = Loteinsumo.objects.filter(
        id_presentacion__inventarioprincipal__id_tipoinventario__nombre=inventory,
        idlote__activate=1
    )
    query = Loteinsumo.objects.filter().first()

    print(f'lotes asociados: {queryset}')
    print(f'query: {query}')

    # 🔹 Filtro opcional por búsqueda
    if q:
        queryset = queryset.annotate(
            nombre_completo=Concat(
                Coalesce('id_presentacion__id_medicamento__nombregenerico', Value('')),
                Value(' '),
                Coalesce('id_presentacion__concentracion', Value('')),
                Value(' '),
                Coalesce('id_presentacion__presentacioncomercial', Value('')),
                Value(' '),
                Coalesce('id_presentacion__formulafarmaceutica', Value('')),
                output_field=CharField()
            )
        ).filter(nombre_completo__istartswith=q)


    # 🔹 Fechas
    start_date = pd.to_datetime(startDate) if startDate else None
    end_date = pd.to_datetime(endDate) if endDate else None

    if start_date and not end_date:
        current_date = pd.Timestamp.today().normalize()
        queryset = queryset.filter(idlote__fechavencimiento__range=(start_date, current_date))

    if end_date and not start_date:
        fecha_inicio_defecto = pd.to_datetime("1970-01-01")
        queryset = queryset.filter(idlote__fechavencimiento__range=(fecha_inicio_defecto, end_date))

    if start_date and end_date:
        queryset = queryset.filter(idlote__fechavencimiento__range=(start_date, end_date))

    # 🔹 Values al final
    queryset = queryset.values(
        'id_presentacion__id_medicamento__nombregenerico',
        'id_presentacion__concentracion',
        'id_presentacion__formulafarmaceutica',
        'id_presentacion__presentacioncomercial',
        'idlote__numerolote',
        'idlote__fechavencimiento',
        'idlote__registroinvima',
        'idlote__fechavencimietnoinvima',
        'idlote__cantidadtotal',
        'idlote__preciounitario',
        'idlote__preciototal',
        'idlote__fabricante__nombrelaboratorio',
    )
    # 4️⃣ DataFrame y columnas
    # Salida requerida: una sola columna 'NOMBRE' que concatena los atributos del medicamento/presentación
    fields = [
        'NOMBRE',
        'LOTE',
        'FECHA VENCIMIENTO LOTE',
        'REGISTRO INVIMA',
        'FECHA VENCIMIENTO REGISTRO INVIMA',
        'CANTIDAD',
        'PRECIO UNITARIO',
        'PRECIO TOTAL',
        'LABORATORIO',
    ]

    columns_map = {
        'id_presentacion__id_medicamento__nombregenerico': 'NOMBRE GENERICO',
        'id_presentacion__concentracion': 'CONCENTRACION',
        'id_presentacion__formulafarmaceutica': 'FORMA FARMACEUTICA',
        'id_presentacion__presentacioncomercial': 'PRESENTACION COMERCIAL',
        'idlote__numerolote': 'LOTE',
        'idlote__fechavencimiento': 'FECHA VENCIMIENTO LOTE',
        'idlote__registroinvima': 'REGISTRO INVIMA',
        'idlote__fechavencimietnoinvima': 'FECHA VENCIMIENTO REGISTRO INVIMA',
        'idlote__cantidadtotal': 'CANTIDAD',
        'idlote__preciounitario': 'PRECIO UNITARIO',
        'idlote__preciototal': 'PRECIO TOTAL',
        'idlote__fabricante__nombrelaboratorio': 'LABORATORIO',
    }

    rows = list(queryset)
    df = pd.DataFrame(rows)
    if not df.empty:
        # Renombrar primero para trabajar con nombres finales
        df = df.rename(columns=columns_map)
        # Construir 'NOMBRE' a partir de columnas ya renombradas
        def build_name(row):
            parts = [
                row.get('NOMBRE GENERICO'),
                row.get('CONCENTRACION'),
                row.get('PRESENTACION COMERCIAL'),
                row.get('FORMA FARMACEUTICA'),
            ]
            parts = [str(p) for p in parts if p not in (None, '', 'None')]
            return " ".join(parts)

        df['NOMBRE'] = df.apply(build_name, axis=1)

        # Asegurar columnas requeridas y orden
        for col in fields:
            if col not in df.columns:
                df[col] = None
        df = df[fields]

    # 5️⃣ Excel response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        f'attachment; filename="reporte_inventario_lotes_filtrados_{startDate}_{endDate}.xlsx"'
    )
    df.to_excel(response, index=False)
    return response

def exportar_excel_dm_correction(startDate: str | None, endDate: str | None, q: str | None, inventory: str):
    from Lote.models import Loteinsumo

    print('entrando en servicio DM correction')

    queryset = Loteinsumo.objects.filter(
        id_clasificaciondm__id_dm__idinsumo=2,
        id_clasificaciondm__inventarioprincipal__id_tipoinventario__nombre=inventory,
        idlote__activate=1,
    )

    print(f'queryset base DM: {queryset}')

    # 🔹 Filtro opcional por búsqueda (nombre del dispositivo médico)
    if q:
        queryset = queryset.annotate(
            nombre_completo=Coalesce('id_clasificaciondm__id_dm__nombredm', Value(''), output_field=CharField())
        ).filter(nombre_completo__istartswith=q)

    # 🔹 Fechas (rango sobre idlote__fechavencimiento)
    start_date = pd.to_datetime(startDate) if startDate else None
    end_date = pd.to_datetime(endDate) if endDate else None

    if start_date and not end_date:
        current_date = pd.Timestamp.today().normalize()
        queryset = queryset.filter(idlote__fechavencimiento__range=(start_date, current_date))

    if end_date and not start_date:
        fecha_inicio_defecto = pd.to_datetime("1970-01-01")
        queryset = queryset.filter(idlote__fechavencimiento__range=(fecha_inicio_defecto, end_date))

    if start_date and end_date:
        queryset = queryset.filter(idlote__fechavencimiento__range=(start_date, end_date))

    # 🔹 Values al final
    queryset = queryset.values(
        'id_clasificaciondm__id_dm__nombredm',
        'id_clasificaciondm__vidautil',
        'id_clasificaciondm__clasificacionriesgo',
        'idlote__numerolote',
        'idlote__fechavencimiento',
        'idlote__registroinvima',
        'idlote__fechavencimietnoinvima',
        'idlote__cantidadtotal',
        'idlote__preciounitario',
        'idlote__preciototal',
        'idlote__fabricante__nombrelaboratorio',
    )

    fields = [
        'NOMBRE DM',
        'VIDA UTIL',
        'CLASIFICACION DE RIESGO',
        'LOTE',
        'FECHA VENCIMIENTO LOTE',
        'REGISTRO INVIMA',
        'FECHA VENCIMIENTO REGISTRO INVIMA',
        'CANTIDAD',
        'PRECIO UNITARIO',
        'PRECIO TOTAL',
        'LABORATORIO',
    ]

    columns_map = {
        'id_clasificaciondm__id_dm__nombredm': 'NOMBRE DM',
        'id_clasificaciondm__vidautil': 'VIDA UTIL',
        'id_clasificaciondm__clasificacionriesgo': 'CLASIFICACION DE RIESGO',
        'idlote__numerolote': 'LOTE',
        'idlote__fechavencimiento': 'FECHA VENCIMIENTO LOTE',
        'idlote__registroinvima': 'REGISTRO INVIMA',
        'idlote__fechavencimietnoinvima': 'FECHA VENCIMIENTO REGISTRO INVIMA',
        'idlote__cantidadtotal': 'CANTIDAD',
        'idlote__preciounitario': 'PRECIO UNITARIO',
        'idlote__preciototal': 'PRECIO TOTAL',
        'idlote__fabricante__nombrelaboratorio': 'LABORATORIO',
    }

    rows = list(queryset)
    df = pd.DataFrame(rows)

    if not df.empty:
        df = df.rename(columns=columns_map)

        # Asegurar columnas requeridas y orden
        for col in fields:
            if col not in df.columns:
                df[col] = None
        df = df[fields]

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        f'attachment; filename="reporte_inventario_dm_filtrado_{startDate}_{endDate}.xlsx"'
    )
    df.to_excel(response, index=False)
    return response

def exportar_excel_dm(startDate: str | None, endDate: str | None, lotNumbers):

    print(f'''
    starDate: {startDate}
    endDate: {endDate}
    lotNumbers: {lotNumbers}
    ''')

    lot_numbers = []

    for loteArray in lotNumbers:
        for i in loteArray:
            lot_numbers.append(str(i["numero lote"]))


    start_date = pd.to_datetime(startDate) if startDate else None
    end_date = pd.to_datetime(endDate) if endDate else None

    from Lote.models import Loteinsumo  # import local


    queryset = Loteinsumo.objects.filter(
        id_clasificaciondm__isnull=False,
        idlote__numerolote__in=lot_numbers,
    ).values(
        'id_clasificaciondm__id_dm__nombredm',
        'idlote__numerolote',
        'idlote__fechavencimiento',
        'idlote__registroinvima',
        'idlote__fechavencimietnoinvima',
        'idlote__cantidadtotal',
        'idlote__preciounitario',
        'idlote__preciototal',
        'idlote__fabricante__nombrelaboratorio',
    )


    if start_date is not None and end_date is None:
        current_date = pd.Timestamp.today().normalize()
        queryset = queryset.filter(idlote__fechavencimiento__range=(start_date, current_date))
    if end_date is not None and start_date is None:
        fecha_inicio_defecto = pd.to_datetime("1970-01-01")
        queryset = queryset.filter(idlote__fechavencimiento__range=(fecha_inicio_defecto, end_date))
    if start_date is not None and end_date is not None:
        queryset = queryset.filter(idlote__fechavencimiento__range=(start_date, end_date))


    fields = [
        'NOMBRE DM',
        'LOTE',
        'FECHA VENCIMIENTO LOTE',
        'REGISTRO INVIMA',
        'FECHA VENCIMIENTO REGISTRO INVIMA',
        'CANTIDAD',
        'PRECIO UNITARIO',
        'PRECIO TOTAL',
        'LABORATORIO',
    ]

    columns_map = {
        'id_clasificaciondm__id_dm__nombredm': 'NOMBRE DM',
        'idlote__numerolote': 'LOTE',
        'idlote__fechavencimiento': 'FECHA VENCIMIENTO LOTE',
        'idlote__registroinvima': 'REGISTRO INVIMA',
        'idlote__fechavencimietnoinvima': 'FECHA VENCIMIENTO REGISTRO INVIMA',
        'idlote__cantidadtotal': 'CANTIDAD',
        'idlote__preciounitario': 'PRECIO UNITARIO',
        'idlote__preciototal': 'PRECIO TOTAL',
        'idlote__fabricante__nombrelaboratorio': 'LABORATORIO',
    }

    rows = list(queryset)
    df = pd.DataFrame(rows)
    if not df.empty:
        # Renombrar primero para trabajar con nombres finales
        df = df.rename(columns=columns_map)

        # Asegurar columnas requeridas y orden
        for col in fields:
            if col not in df.columns:
                df[col] = None
        df = df[fields]

    #  Excel response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        f'attachment; filename="reporte_inventario_lotes_filtrados_{startDate}_{endDate}.xlsx"'
    )
    df.to_excel(response, index=False)
    return response


def get_semaforizacion(id_inventory: int):
    default_date = date(1980, 1, 1)  
    current_date = date.today()
    #print(f'fecha actual: {current_date}')
    tres_meses = current_date + relativedelta(months=3)
    #print(f'tres meses: {tres_meses}')
    un_anno = current_date + relativedelta(years=1)
    #print(f'un año: {un_anno}')
    quince_dias = current_date + relativedelta(days=15)
    #print(f'quince dias: {quince_dias}')

    try:
        inventario = Tipoinventario.objects.get(id=id_inventory)
    except ObjectDoesNotExist:
        return Loteinsumo.objects.none().values()

    tipo = (inventario.tipo or '').strip().lower()

    queryset = Loteinsumo.objects.none()
    # Campos comunes del lote y asociados (ambos tipos devolverán estas llaves; las no aplicables irán como None)
    common_fields = [
        'idlote__numerolote',
        'idlote__fechavencimiento',
        'idlote__cantidadtotal',
        'idlote__preciounitario',
        'idlote__preciototal',
        'idlote__fabricante__nombrelaboratorio',
        'idlote__registroinvima',
        'idlote__fechavencimietnoinvima',
        
    ]
    med_fields = [
        'id_presentacion__id_medicamento__nombregenerico',
        'id_presentacion__concentracion',
        'id_presentacion__presentacioncomercial',
        'id_presentacion__formulafarmaceutica',
        #'id_presentacion__inventarioprincipal__id_tipoinventario__nombre',
    ]
    dm_fields = [
        'id_clasificaciondm__id_dm__nombredm',
        'id_clasificaciondm__clasificacionriesgo',
        'id_clasificaciondm__vidautil',
        #'id_clasificaciondm__inventarioprincipal__id_tipoinventario__nombre',
    ]

    if tipo in ["medicamentos", "control especial"]:
        queryset = Loteinsumo.objects.filter(
            id_presentacion__id_medicamento__idinsumo=1,
            idlote__fechavencimiento__range=(default_date, un_anno),
            id_presentacion__inventarioprincipal__id_tipoinventario=inventario,
            idlote__activate = 1
        ).select_related(
            'idlote',
            'id_presentacion__id_medicamento',
        )
        queryset = list(queryset.values(*common_fields, *med_fields))


        resultados_semaforizados = {
            "vencidos": [],
            "menos_15_dias": [],
            "menos_3_meses": [],
            "tres_meses_un_año": [],
        }

        for i in queryset:
            if i['idlote__fechavencimiento'] < current_date:
                resultados_semaforizados["vencidos"].append(i)
            elif i['idlote__fechavencimiento'] >= current_date and i['idlote__fechavencimiento'] <= quince_dias:
                resultados_semaforizados["menos_15_dias"].append(i)
            elif i["idlote__fechavencimiento"] > quince_dias and i["idlote__fechavencimiento"] < tres_meses:
                resultados_semaforizados["menos_3_meses"].append(i)
            elif i['idlote__fechavencimiento'] > tres_meses and i['idlote__fechavencimiento'] <= un_anno:
                resultados_semaforizados["tres_meses_un_año"].append(i)

        #print(f'cantidad: {len(resultados_semaforizados["vencidos"])}')
        #print(f'vencidos:{resultados_semaforizados["vencidos"]}')

        return resultados_semaforizados


    elif tipo in [
        "dispositivos medicos",
        "aseo",
        "bioseguridad",
        "varios",
        "respiratorio",
        "equipos biomedicos",
        "reactivo",
        "reactivos",
    ]:
        queryset = Loteinsumo.objects.filter(
            id_clasificaciondm__id_dm__idinsumo=2,
            idlote__fechavencimiento__range=(default_date, un_anno),
            id_clasificaciondm__inventarioprincipal__id_tipoinventario=inventario,
            idlote__activate = 1
        ).select_related(
            'idlote',
            'id_clasificaciondm__id_dm',
        )

        queryset = list(queryset.values(*common_fields,  *dm_fields))
        resultados_semaforizados = {
            "vencidos": [],
            "menos_15_dias": [],
            "menos_3_meses": [],
            "tres_meses_un_año": [],
        }

        for i in queryset:
            if i['idlote__fechavencimiento'] < current_date:
                resultados_semaforizados["vencidos"].append(i)
            elif i['idlote__fechavencimiento'] >= current_date and i['idlote__fechavencimiento'] <= quince_dias:
                resultados_semaforizados["menos_15_dias"].append(i)
            elif i["idlote__fechavencimiento"] > quince_dias and i["idlote__fechavencimiento"] < tres_meses:
                resultados_semaforizados["menos_3_meses"].append(i)
            elif i['idlote__fechavencimiento'] > tres_meses and i['idlote__fechavencimiento'] <= un_anno:
                resultados_semaforizados["tres_meses_un_año"].append(i)

        print(f'\n vencidos: {resultados_semaforizados["vencidos"]} \n con un total de {len(resultados_semaforizados["vencidos"])}\n')
        print(f'\n menos_15_dias: {resultados_semaforizados["menos_15_dias"]} \n con un total de {len(resultados_semaforizados["menos_15_dias"])} \n')
        print(f'\n menos 3 meses: {resultados_semaforizados["menos_3_meses"]} \n con un total de {len(resultados_semaforizados["menos_3_meses"])}\n')
        print(f'\n 3 meses a un año: {resultados_semaforizados["tres_meses_un_año"]} \n con un total de {len(resultados_semaforizados["tres_meses_un_año"])}\n')

        
        return resultados_semaforizados

        

def GenerarReporteSemaforizacion(data):
    vencidos = data['vencidos']
    menos_15_dias = data['menos_15_dias']
    menos_3_meses = data['menos_3_meses']
    tres_meses_un_año = data['tres_meses_un_año']


    full_data = (
        vencidos + menos_15_dias + menos_3_meses + tres_meses_un_año
    )

    df = pd.DataFrame(full_data)

    column_map = {
            "idlote__numerolote": "Lote",
            "idlote__fechavencimiento": "Fecha vencimiento",
            "id_presentacion__id_medicamento__nombregenerico": "Nombre",
            "id_presentacion__presentacioncomercial": "Presentacion",
            "id_presentacion__concentracion": "Concentracion",
            "id_presentacion__formulafarmaceutica": "Forma Farmaceutica",
            "idlote__fabricante__nombrelaboratorio": "Laboratorio",
            "idlote__cantidadtotal": "Cantidad total",
            "idlote__preciounitario": "Precio unitario",
            "idlote__preciototal": "Precio total",
            "idlote__registroinvima": "Invima",
            "idlote__fechavencimietnoinvima": "Vencimiento invima",
    }

    df = df.rename(columns=column_map)

    ordered_columns = [
        "Lote", "Fecha vencimiento", "Nombre", "Presentacion", "Concentracion",
        "Forma Farmaceutica", "Laboratorio", "Cantidad total",
        "Precio unitario", "Precio total", "Invima", "Vencimiento invima"
    ]
    df = df[ordered_columns]

    print(df)

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        f'attachment; filename="reporte_semaforizacion_medicamentos.xlsx"'
    )
    df.to_excel(response, index=False)
    return response

def GenerarReporteSemaforizacionCopy(inventory):
    default_date = date(1980, 1, 1)  
    current_date = date.today()
    #print(f'fecha actual: {current_date}')
    tres_meses = current_date + relativedelta(months=3)
    #print(f'tres meses: {tres_meses}')
    un_anno = current_date + relativedelta(years=1)
    #print(f'un año: {un_anno}')
    quince_dias = current_date + relativedelta(days=15)
    #print(f'quince dias: {quince_dias}')

    vencidos = Loteinsumo.objects.filter(
        idlote__fechavencimiento__lte=current_date, 
        id_presentacion__inventarioprincipal__id_tipoinventario__id=inventory,
        idlote__activate=1,
    )

    menos_15_dias = Loteinsumo.objects.filter(
        idlote__fechavencimiento__range=(current_date, quince_dias),
        id_presentacion__inventarioprincipal__id_tipoinventario__id=inventory,
        idlote__activate=1,
    )

    menos_3_meses = Loteinsumo.objects.filter(
        idlote__fechavencimiento__range=(quince_dias, tres_meses),
        id_presentacion__inventarioprincipal__id_tipoinventario__id=inventory,
        idlote__activate=1,
    )

    tres_meses_un_año  = Loteinsumo.objects.filter(
        idlote__fechavencimiento__range=(tres_meses, un_anno), 
        id_presentacion__inventarioprincipal__id_tipoinventario__id=inventory,
        idlote__activate=1,
    )

    marged_qs = (vencidos | menos_15_dias | menos_3_meses | tres_meses_un_año).distinct()

    qs_values = marged_qs.values(
        "idlote__numerolote",
        "idlote__fechavencimiento",
        "id_presentacion__id_medicamento__nombregenerico",
        "id_presentacion__presentacioncomercial",
        "id_presentacion__concentracion",
        "id_presentacion__formulafarmaceutica",
        "idlote__fabricante__nombrelaboratorio",
        "idlote__cantidadtotal",
        "idlote__preciounitario",
        "idlote__preciototal",
        "idlote__registroinvima",
        "idlote__fechavencimietnoinvima",
    )
    


    df = pd.DataFrame(list(qs_values))

    column_map = {
            "idlote__numerolote": "Lote",
            "idlote__fechavencimiento": "Fecha vencimiento",
            "id_presentacion__id_medicamento__nombregenerico": "Nombre",
            "id_presentacion__presentacioncomercial": "Presentacion",
            "id_presentacion__concentracion": "Concentracion",
            "id_presentacion__formulafarmaceutica": "Forma Farmaceutica",
            "idlote__fabricante__nombrelaboratorio": "Laboratorio",
            "idlote__cantidadtotal": "Cantidad total",
            "idlote__preciounitario": "Precio unitario",
            "idlote__preciototal": "Precio total",
            "idlote__registroinvima": "Invima",
            "idlote__fechavencimietnoinvima": "Vencimiento invima",
    }

    df = df.rename(columns=column_map)

    ordered_columns = [
        "Lote", "Fecha vencimiento", "Nombre", "Presentacion", "Concentracion",
        "Forma Farmaceutica", "Laboratorio", "Cantidad total",
        "Precio unitario", "Precio total", "Invima", "Vencimiento invima"
    ]
    df = df[ordered_columns]

    print(df)

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        f'attachment; filename="reporte_semaforizacion_medicamentos.xlsx"'
    )
    df.to_excel(response, index=False)
    return response


def GenerarReporteSemaforizacionDmCopy(inventory):
    
    current_date = date.today()
    #print(f'fecha actual: {current_date}')
    tres_meses = current_date + relativedelta(months=3)
    #print(f'tres meses: {tres_meses}')
    un_anno = current_date + relativedelta(years=1)
    #print(f'un año: {un_anno}')
    quince_dias = current_date + relativedelta(days=15)
    #print(f'quince dias: {quince_dias}')

    vencidos = Loteinsumo.objects.filter(
        idlote__fechavencimiento__lte=current_date, 
        id_clasificaciondm__inventarioprincipal__id_tipoinventario__id=inventory,
        idlote__activate=1,
    )

    menos_15_dias = Loteinsumo.objects.filter(
        idlote__fechavencimiento__range=(current_date, quince_dias),
        id_clasificaciondm__inventarioprincipal__id_tipoinventario__id=inventory,
        idlote__activate=1,
    )

    menos_3_meses = Loteinsumo.objects.filter(
        idlote__fechavencimiento__range=(quince_dias, tres_meses),
        id_clasificaciondm__inventarioprincipal__id_tipoinventario__id=inventory,
        idlote__activate=1,
    )

    tres_meses_un_año  = Loteinsumo.objects.filter(
        idlote__fechavencimiento__range=(tres_meses, un_anno), 
        id_clasificaciondm__inventarioprincipal__id_tipoinventario__id=inventory,
        idlote__activate=1,
    )

    marged_qs = (vencidos | menos_15_dias | menos_3_meses | tres_meses_un_año).distinct()

    qs_values = marged_qs.values(
        "idlote__numerolote",
            "idlote__fechavencimiento",
            "id_clasificaciondm__id_dm__nombredm",
            "idlote__fabricante__nombrelaboratorio",
            "idlote__cantidadtotal",
            "idlote__preciounitario",
            "idlote__preciototal",
            "idlote__registroinvima",
            "idlote__fechavencimietnoinvima",
            "id_clasificaciondm__clasificacionriesgo",
            "id_clasificaciondm__vidautil"
    )

    df = pd.DataFrame(list(qs_values))

    column_map = {
            "idlote__numerolote": "Lote",
            "idlote__fechavencimiento": "Fecha vencimiento",
            "id_clasificaciondm__id_dm__nombredm": "Nombre",
            "idlote__fabricante__nombrelaboratorio": "Laboratorio",
            "idlote__cantidadtotal": "Cantidad total",
            "idlote__preciounitario": "Precio unitario",
            "idlote__preciototal": "Precio total",
            "idlote__registroinvima": "Invima",
            "idlote__fechavencimietnoinvima": "Vencimiento invima",
            "id_clasificaciondm__clasificacionriesgo": "Clasificacion riesgo",
            "id_clasificaciondm__vidautil": "Vida util"
    }

    df = df.rename(columns=column_map)

    ordered_columns = [
        "Lote", "Fecha vencimiento", "Nombre", "Laboratorio", "Cantidad total",
        "Precio unitario", "Precio total", "Invima", "Vencimiento invima", "Clasificacion riesgo", "Vida util"
    ]
    df = df[ordered_columns]

    print(df)

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        f'attachment; filename="reporte_semaforizacion_dispositivos_medicos.xlsx"'
    )
    df.to_excel(response, index=False)
    return response

def GenerarReporteSemaforizacionDm(data):
    vencidos = data['vencidos']
    menos_15_dias = data['menos_15_dias']
    menos_3_meses = data['menos_3_meses']
    tres_meses_un_año = data['tres_meses_un_año']

    print("se guardan los datos")


    full_data = (
        vencidos + menos_15_dias + menos_3_meses + tres_meses_un_año
    )

    df = pd.DataFrame(full_data)

    column_map = {
            "idlote__numerolote": "Lote",
            "idlote__fechavencimiento": "Fecha vencimiento",
            "id_clasificaciondm__id_dm__nombredm": "Nombre",
            "idlote__fabricante__nombrelaboratorio": "Laboratorio",
            "idlote__cantidadtotal": "Cantidad total",
            "idlote__preciounitario": "Precio unitario",
            "idlote__preciototal": "Precio total",
            "idlote__registroinvima": "Invima",
            "idlote__fechavencimietnoinvima": "Vencimiento invima",
            "id_clasificaciondm__clasificacionriesgo": "Clasificacion riesgo",
            "id_clasificaciondm__vidautil": "Vida util"
    }

    df = df.rename(columns=column_map)

    ordered_columns = [
        "Lote", "Fecha vencimiento", "Nombre", "Laboratorio", "Cantidad total",
        "Precio unitario", "Precio total", "Invima", "Vencimiento invima", "Clasificacion riesgo", "Vida util"
    ]
    df = df[ordered_columns]

    print(df)

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = (
        f'attachment; filename="reporte_semaforizacion_dispositivos_medicos.xlsx"'
    )
    df.to_excel(response, index=False)
    return response

