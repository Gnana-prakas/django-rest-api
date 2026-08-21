from django.urls import path,include
from .views import ProductDetailApiView, get_create_view

urlpatterns = [
    path("create/",get_create_view),
    path("<int:pk>/",ProductDetailApiView.as_view()),
    
]
