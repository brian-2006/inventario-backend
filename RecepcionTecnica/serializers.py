from rest_framework import serializers
from .models import Recepciontecnica

class RecepcionTecnicaSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Recepciontecnica
        fields = '__all__'