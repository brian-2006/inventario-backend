from rest_framework.views import APIView
from django.shortcuts import render
from rest_framework.response import Response
from django.http import JsonResponse
from .services import (
    InventarioPrincipalService,
    exportar_excel,
    exportar_excel_correction,
    exportar_excel_dm,
    exportar_excel_dm_correction,
    get_semaforizacion,
    GenerarReporteSemaforizacion,
    GenerarReporteSemaforizacionCopy,
    GenerarReporteSemaforizacionDm,
    GenerarReporteSemaforizacionDmCopy,
    reporte_reposicion_dm_copy,
    reporte_reposicion_medicamento_copy,
    get_reposicion_data,
    reporte_reposicion as servicio_reporte_reposicion,
)

import json

#se importan los servicios para manejar logica del negocio

# Create your views here.
from rest_framework import viewsets
from InventarioPrincipal.models import Tipoinventario, Inventarioprincipal
from InventarioPrincipal.serealizers import TipoinventarioSerializer, InventarioprincipalSerealizer

from rest_framework.decorators import api_view
from django.views.decorators.csrf import csrf_exempt

class TipoinventarioViewSet(viewsets.ModelViewSet):
    queryset = Tipoinventario.objects.all()
    serializer_class = TipoinventarioSerializer


class InventarioprincipalViewSet(viewsets.ModelViewSet):
    queryset = Inventarioprincipal.objects.all()
    serializer_class = InventarioprincipalSerealizer

class InventoryApiView(APIView):
    def get(self, request, nombre_tipo_inventario):
        try:
            servicio = InventarioPrincipalService(nombre_tipo_inventario)
            informacion = servicio.get_inventory_rows_json()
            
            return Response(informacion)
            
        except Exception as e:
            return Response({'error': str(e)}, status=500)


def reposicion(request, id_inventory: int):
    try:
        data = get_reposicion_data(int(id_inventory))
        return JsonResponse(data, safe=False)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def reporte_reposicion(request):
    try:
        if request.method != 'GET':
            return JsonResponse({'detail': 'Method not allowed'}, status=405)

        data_str = request.GET.get('data', '[]')
        data = json.loads(data_str)

        # Retornar directamente el HttpResponse con el Excel
        return servicio_reporte_reposicion(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def reporte_reposicion_dm(request, id_inventory):
    try:
        if request.method != 'GET':
            return JsonResponse({'detail': 'Method not allowed'}, status=405)

        # Retornar directamente el HttpResponse con el Excel
        return reporte_reposicion_dm_copy(id_inventory)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def reporte_reposicion_medicamento(request, id_inventory):
    try:
        if request.method != 'GET':
            return JsonResponse({'detail': 'Method not allowed'}, status=405)

        # Retornar directamente el HttpResponse con el Excel
        return reporte_reposicion_medicamento_copy(id_inventory)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def generar_reporte_inventario_medicamentos(request):
    start_date = request.GET.get('start')
    end_date = request.GET.get('end')
    lot_numbers_row = request.GET.get('lotNumbers')
    try:
        lot_numbers = json.loads(lot_numbers_row)
    except json.JSONDecodeError:
        lot_numbers = []
    response = exportar_excel(startDate = start_date,  endDate =end_date, lotNumbers = lot_numbers)
    return response
    
def generar_reporte_inventario_medicamentos_copy(request):
    print('peticion entrando e intentara ejecutar la accion \n')
    try:
        start_date = request.GET.get('start')
        print(f'valor de feca de inicio: {start_date, "nada"}\n')
        end_date = request.GET.get('end')
        print(f'valor de feca de final: {end_date, "nada"}\n')
        inventory = request.GET.get('inventory')
        print(f'valor de inventario: {inventory, "nada"}\n')
        q = request.GET.get('searchTerm')
        print(f'valor de busqueda: {q, "nada"}\n')
        
        response = exportar_excel_correction(startDate = start_date,  endDate =end_date, q = q, inventory = inventory)
        return response
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def generar_reporte_inventario_dispositivos_medicos(request):
    start_date = request.GET.get('start')
    end_date = request.GET.get('end')
    lot_numbers_row = request.GET.get('lotNumbers')
    try:
        lot_numbers = json.loads(lot_numbers_row)
    except json.JSONDecodeError:
        lot_numbers = []
    response = exportar_excel_dm(startDate = start_date,  endDate =end_date, lotNumbers = lot_numbers)
    return response

def generar_reporte_inventario_dispositivos_medicos_copy(request):


    try:
        start_date = request.GET.get('start')
        end_date = request.GET.get('end')
        inventory = request.GET.get('inventory')
        q = request.GET.get('searchTerm')

        print(f'start={start_date}, end={end_date}, inventory={inventory}, q={q}')

        response = exportar_excel_dm_correction(
            startDate=start_date,
            endDate=end_date,
            q=q,
            inventory=inventory,
        )
        return response
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
    
def semaforizacion(request, id_inventory):
    try:
        data = get_semaforizacion(int(id_inventory))
        # Devolver JSON válido según el tipo (lista o dict)
        if isinstance(data, dict):
            return JsonResponse(data, safe=True)
        return JsonResponse(data, safe=False)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

    
    # Usar DRF para request.data y Response
def generar_reporte_semaforizacion(request):
    try:
        if request.method != 'GET':
            return JsonResponse({'detail': 'Method not allowed'}, status=405)


        data_str = request.GET.get('data', '{}')
        data = json.loads(data_str)
        # Retornar directamente el HttpResponse con el Excel
        return GenerarReporteSemaforizacion(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

def generar_reporte_semaforizacion_copy(request, id_inventory):
    try:
        if request.method != 'GET':
            return JsonResponse({'detail': 'Method not allowed'}, status=405)
        # Retornar directamente el HttpResponse con el Excel
        return GenerarReporteSemaforizacionCopy(int(id_inventory))
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

def generar_reporte_semaforizacion_dm(request):

    try:
        if request.method != 'GET':
            return JsonResponse({'detail': 'Method not allowed'}, status=405)

        data_str = request.GET.get('data', '{}')
        data = json.loads(data_str)
        # Retornar directamente el HttpResponse con el Excel
        return GenerarReporteSemaforizacionDm(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

def generar_reporte_semaforizacion_dm_copy(request, id_inventory):
    try:
        if request.method != 'GET':
            return JsonResponse({'detail': 'Method not allowed'}, status=405)
        # Retornar directamente el HttpResponse con el Excel
        return GenerarReporteSemaforizacionDmCopy(int(id_inventory))
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)