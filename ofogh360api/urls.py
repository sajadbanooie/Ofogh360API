from django.urls import path, include

from rest_framework import routers

from ofogh360api import views

router = routers.SimpleRouter()
router.register(r'user', views.UserViewSet)
router.register(r'image_predict', views.ImagePredictViewSet)
router.register(r'item', views.ItemViewSet)
router.register(r'vendor', views.VendorViewSet)
router.register(r'shop', views.ShopViewSet)
router.register(r'record', views.RecordViewSet)

urlpatterns = router.urls

urlpatterns += [
    path('register/', views.UserRegisterView.as_view()),
]
