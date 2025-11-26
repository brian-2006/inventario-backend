from django.shortcuts import render
import json
from rest_framework.views import APIView
from .serializer import RequestSerializer
from rest_framework.response import Response
from rest_framework import status
# se importan el dominio, el repositorio y el servicio
from .domain import RequestDomain
from .services import RequestService
from .selectors import RequestRepository

class CreateRequestView(APIView):
    def post(self, request):
        serializer = RequestSerializer(data=request.data)
        if serializer.is_valid():

            data = serializer.validated_data
            domain_data =RequestDomain(**data)

            repository = RequestRepository()
            servicio_reponse = RequestService(repository)

            respuesta = servicio_reponse.create_new_request(domain_data)
            
            return Response(respuesta, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ListRequestView(APIView):
    def get(self, request, status):
        try:
            print("entrando")
            repository = RequestRepository()
            print(f"se guarda el repositorio: {type(repository)}")
            servicio = RequestService(repository)
            print(f"se guarda el servicio: {type(servicio)}")

            request_list = servicio.request_by_status_list(status)
            print(f"se guarda el request_list: {type(request_list)}")
            print(request_list)
            serealizer = RequestSerializer(request_list, many = True)
            print(f"se guarda el serealizer: {type(serealizer)}")
            print(f'\n informacion serializada: {serealizer.data}')

            return Response(serealizer.data, status = 200)
        except Exception as e:
            return Response({"error": str(e)}, status = 400)