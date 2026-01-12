from rest_framework import serializers
from .models import Product
from rest_framework import serializers
from .models import Category  # убедись, что модель Category есть

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']  # укажи свои поля


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'  # все поля
