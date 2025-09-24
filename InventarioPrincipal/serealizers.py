from rest_framework import serializers
from Common.models import Tipoinventario


class TipoinventarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tipoinventario
        fields = '__all__'