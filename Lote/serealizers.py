from rest_framework import serializers
from .models import Lote, Loteinsumo



class LoteSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Lote
        fields = '__all__' 

