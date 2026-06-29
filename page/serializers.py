from rest_framework import serializers
from .models import Blog, Car


class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = [
            'title',
            'content'
        ]

    def validate_title(self,attr):
        if attr == 'bugun':
            raise serializers.ValidationError("Bugun so'zodan foydalanish mumkin emas")
        return attr

class BlogListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields=[
            'id',
            'title',
            'content',
            'created_at'
        ]


class CarListSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField(max_length=200)
    price = serializers.IntegerField()

class CarCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=200)
    price = serializers.IntegerField()

    def create(self, validated_data):
        title = self.validated_data.get('title')
        price = self.validated_data.get('price')
        return Car.objects.create(
            title = title,
            price = price+(price*15)/100
        )

    def update(self, instance, validated_data):
        instance.title = self.validated_data.get('title',instance.title)
        instance.price = self.validated_data.get('price',instance.price)
        instance.save()
        return instance


class CarRetrieveDestroySerializer(serializers.Serializer):
    id = serializers.IntegerField()
