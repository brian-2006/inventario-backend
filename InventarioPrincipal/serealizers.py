from rest_framework import serializers
from .models import Tipoinventario, Inventarioprincipal



class InventarioprincipalSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Inventarioprincipal
        fields = '__all__' 


class TipoinventarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tipoinventario
        fields = '__all__'