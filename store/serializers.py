from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.HyperlinkedModelSerializer):
    discounted_price = serializers.SerializerMethodField()
    created_at = serializers.ReadOnlyField()
    
    class Meta:
        model = Product
        fields = ['url', 'id', 'name', 'description', 'price', 'discounted_price', 'stock', 'is_active', 'created_at']
        
    def get_discounted_price(self, obj):
        return round(float(obj.price) * 0.9, 2)
        
    def validate(self, data):
        if data.get('price', 0) < 0:
            raise serializers.ValidationError({"price": "El precio no puede ser negativo."})
        if data.get('stock', 0) < 0:
            raise serializers.ValidationError({"stock": "El stock no puede ser negativo."})
        return data
