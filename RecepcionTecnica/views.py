from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

#serealizer
from .serializers import RecepcionTecnicaSerealizer
# Create your views here.

class CrearInsumoView(APIView):
    pass