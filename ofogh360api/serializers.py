import os.path
from urllib.parse import urlsplit

from django.contrib.auth import password_validation
from django.contrib.auth.models import User
from django.core.validators import EmailValidator
from rest_framework import serializers
from rest_framework.validators import UniqueValidator

from ofogh360api.models import ImagePredict, Shop, Record, Item, Vendor

class TokenObtainPairResponseSerializer(serializers.Serializer):
    access = serializers.CharField()
    refresh = serializers.CharField()

    def create(self, validated_data):
        raise NotImplementedError()

    def update(self, instance, validated_data):
        raise NotImplementedError()


class TokenRefreshResponseSerializer(serializers.Serializer):
    access = serializers.CharField()

    def create(self, validated_data):
        raise NotImplementedError()

    def update(self, instance, validated_data):
        raise NotImplementedError()

class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ['url', 'username', 'email']


class UserRegisterSerializer(serializers.Serializer):
    username = serializers.CharField(required=True,
                                     validators=[UniqueValidator(queryset=User.objects.all())])
    email = serializers.EmailField(required=True,
                                   validators=[EmailValidator(message="Enter a valid email")])
    password = serializers.CharField(required=True,
                                     validators=[password_validation.validate_password])

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

    def update(self, instance, validated_data):
        instance.username = validated_data.get('username', instance.username)
        instance.email = validated_data.get('email', instance.email)
        instance.set_password(validated_data.get('password', instance.password))

        return instance


class ImagePredictSerializer(serializers.Serializer):
    image = serializers.URLField(required=True)
    data = serializers.JSONField(required=True)

    def validate(self, attrs):
        image_name = os.path.basename(urlsplit(attrs['image']).path)
        if ImagePredict.image.storage.exists(image_name):
            attrs['image'] = image_name
            return attrs
        raise serializers.ValidationError("Image doesn't exist(Possibly not uploaded).")


class ImageUploadSerializer(serializers.Serializer):
    image = serializers.FileField()


class ItemSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Item
        fields = ['name', 'category', 'price']


class VendorSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Vendor
        fields = ['name',]


class ShopSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Shop
        fields = ['name', 'region', 'location', 'vendor']


class RecordSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Record
        fields = ['user', 'item', 'shop',
                  'count', 'images']