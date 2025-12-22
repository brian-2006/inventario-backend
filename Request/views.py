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
            print(f"entrando con estado {status}")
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

class DeleteRequestView(APIView):
    def delete(self, request):
        """
        Elimina lógicamente una request, datos en el body JSON:
        {
            "id_request": 5,
            "reviewed_by": "admin123",
            "admin_response": "Mensaje opcional"
        }
        """
        try:
            data = request.data
            id_request = int(data.get("id_request"))
            reviewed_by = data.get("reviewed_by")
            admin_response = data.get("admin_response", "")

            service = RequestService(RequestRepository())
            peticion_actualizada = service.logical_delete(
                id_request=id_request,
                reviewed_by=reviewed_by,
                admin_response=admin_response,
            )
            return Response(peticion_actualizada, status=status.HTTP_200_OK)

        except (TypeError, ValueError) as e:
            return Response({"error": "Datos inválidos: " + str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": "Error al eliminar: " + str(e)}, status=status.HTTP_404_NOT_FOUND)
    
class DiscountRequestView(APIView):
    def post(self, request):
        try:
            data = request.data
            id_request = int(data.get("id_request"))
            reviewed_by = data.get("reviewed_by")
            admin_response = data.get("admin_response", "")
            cantidad = int(data.get("cantidad"))
            service = RequestService(RequestRepository())
            result = service.discount_request(
                id_request=id_request,
                reviewed_by=reviewed_by,
                admin_response=admin_response,
                cantidad=cantidad,
            )
            return Response(
                {
                    "success": True,
                    "message": "Descuento aplicado correctamente",
                    "data": {
                        "id_request": id_request,
                        "reviewed_by": reviewed_by,
                        "admin_response": admin_response,
                        "cantidad": cantidad,
                        "result": result,
                    },
                },
                status=status.HTTP_200_OK,
            )
        except ValueError as e:
            # Por ejemplo, error al convertir a int
            return Response(
                {
                    "success": False,
                    "error": f"Datos inválidos: {str(e)}",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        except Exception as e:
            # Cualquier otro error inesperado
            return Response(
                {
                    "success": False,
                    "error": f"Error al procesar la solicitud de descuento: {str(e)}",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class DenyRequestView(APIView):
    def post(self, request):
        try:
            id_request = request.data['data']['id_request'] 
            admin_user = request.data['data']['admin_user'] 
            note = request.data['data']['note'] 

            service = RequestService(RequestRepository())
            peticion_actualizada = service.deny_request(
                id_request=id_request,
                admin_user=admin_user,
                note=note,
            )
            return Response(peticion_actualizada, status=status.HTTP_200_OK)

        except (TypeError, ValueError) as e:
            return Response({"error": "Datos inválidos: " + str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": "Error al denegar: " + str(e)}, status=status.HTTP_404_NOT_FOUND)


class GetRequestListByUserAndStatusView(APIView):
    def get(self, request, status_param, id_user):
        try:
            # print('entrando')
            # print(f'los metodos para la entrada del servidor es: {dir(request.data.get)}')
            # user_id = request.GET.get("id_user")
            # status_param = request.GET.get("status")
            # print(f'el id del usuario es {user_id}')
            # print(f'\nel status es {status_param}')
            print(f'estado: {status_param}, usuario:{id_user}')


            repository = RequestRepository()
            service = RequestService(repository)

            request_list = service.requests_by_user_and_status(id_user, status_param)

            serializer = RequestSerializer(request_list, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
