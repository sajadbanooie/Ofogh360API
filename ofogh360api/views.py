from django.contrib.auth.models import User
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework import viewsets, status
from rest_framework.decorators import action, renderer_classes
from rest_framework.parsers import MultiPartParser, FileUploadParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.renderers import JSONRenderer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_api_key.permissions import HasAPIKey
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from ofogh360api.models import (
    ImagePredict,
    Item,
    Vendor,
    Shop,
    Record)
from ofogh360api.serializers import (
    UserSerializer,
    UserRegisterSerializer,
    ImagePredictSerializer,
    ShopSerializer,
    RecordSerializer,
    ItemSerializer, VendorSerializer, ImageUploadSerializer, TokenObtainPairResponseSerializer,
    TokenRefreshResponseSerializer)


class CustomTokenObtainPairView(TokenObtainPairView):
    permission_classes = (HasAPIKey,)

    @swagger_auto_schema(
        responses={
            status.HTTP_200_OK: TokenObtainPairResponseSerializer,
        }
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class CustomTokenRefreshView(TokenRefreshView):
    permission_classes = (HasAPIKey,)

    @swagger_auto_schema(
        responses={
            status.HTTP_200_OK: TokenRefreshResponseSerializer,
        }
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = (IsAuthenticated,)


class UserRegisterView(APIView):
    @swagger_auto_schema(request_body=UserRegisterSerializer,
                         responses={
                             201: 'user created',
                             400: 'invalid form data',
                         },
                         operation_description='registers new users.',
                         operation_summary='register new user')
    def post(self, request, *args, **kwargs):
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ImagePredictViewSet(viewsets.ModelViewSet):
    queryset = ImagePredict.objects.all()
    serializer_class = ImagePredictSerializer
    permission_classes = (IsAuthenticated,)

    @swagger_auto_schema(operation_summary='upload images.',
                         operation_description='upload images for ImagePredict models.',
                         responses={
                             201:
                                 openapi.Response(
                                     description='details of uploaded image',
                                     schema=openapi.Schema(
                                         title='image',
                                         description='uploaded image',
                                         type=openapi.TYPE_OBJECT,
                                         properties={
                                             'name': openapi.Schema(
                                                 title='name',
                                                 description='name of uploaded image',
                                                 type=openapi.TYPE_STRING,
                                             ),
                                             'url': openapi.Schema(
                                                 title='url',
                                                 description='url of uploaded image',
                                                 type=openapi.TYPE_STRING,
                                                 format=openapi.FORMAT_URI
                                             )
                                         }
                                     )
                                 ),
                             400: 'invalid upload data',
                         }, )
    @action(detail=False, methods=['post'],
            serializer_class=ImageUploadSerializer,
            parser_classes=(MultiPartParser, FileUploadParser),
            renderer_classes=(JSONRenderer,))
    def upload_image(self, request):
        up_file = request.FILES['image']
        name = ImagePredict.image.storage.save(up_file.name, up_file)
        return Response({
            'name': name,
            'url': ImagePredict.image.storage.url(name)},
            status.HTTP_201_CREATED)


class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = (IsAuthenticated,)


class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer
    permission_classes = (IsAuthenticated,)


class ShopViewSet(viewsets.ModelViewSet):
    queryset = Shop.objects.all()
    serializer_class = ShopSerializer
    permission_classes = (IsAuthenticated,)


class RecordViewSet(viewsets.ModelViewSet):
    queryset = Record.objects.all()
    serializer_class = RecordSerializer
    permission_classes = (IsAuthenticated,)


