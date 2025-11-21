from django.shortcuts import render
from Lote.serealizers import LoteSerealizer
from Lote.models import Lote
from rest_framework import viewsets

# Create your views here.


class LoteViewSet(viewsets.ModelViewSet):
    queryset = Lote.objects.all()
    serializer_class = LoteSerealizer