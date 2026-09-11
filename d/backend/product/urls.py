from django.urls import path,include
from .views import  get_create_view ,ProductUpdateApiView, ProductDestroyApiView, product_mixin_view,ProductDetailApiView,ProductListApiView

urlpatterns = [
    path("create/",get_create_view),
    path("<int:pk>/",ProductDetailApiView.as_view()),
    path("<int:pk>/update/",ProductUpdateApiView.as_view()),
    path("<int:pk>/destroy/",ProductDestroyApiView.as_view()),
    path("list/",ProductListApiView.as_view()),
    
]
