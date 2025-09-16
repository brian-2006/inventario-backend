from rest_framework import serializers
from .models import Lote, Loteinsumo, Inventarioprincipal


class LoteSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Lote
        fields = '__all__' 

class InventarioprincipalSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Inventarioprincipal
        fields = '__all__' 
