from rest_framework.views import APIView
from django.shortcuts import render
from rest_framework.response import Response
from django.http import JsonResponse
from .services import (
    InventarioPrincipalService,
    exportar_excel,
    exportar_excel_dm,
    get_semaforizacion,
    GenerarReporteSemaforizacion,
    GenerarReporteSemaforizacionDm,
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