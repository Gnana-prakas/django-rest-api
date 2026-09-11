from django.shortcuts import render
from rest_framework import generics,mixins, authentication , permissions
from .models import Product
from .serializers import ProductSerializer
from .permissions import IsStaffEditorPermission

# Create your views here.
class ProductDetailApiView(generics.RetrieveAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer
    permission_classes=[IsStaffEditorPermission]

class ProductMixinView(generics.GenericAPIView, 
                       mixins.ListModelMixin,
                       mixins.CreateModelMixin,
                       mixins.RetrieveModelMixin,
                       mixins.DestroyModelMixin):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer

    def get(self,request,*args,**kwargs):  #http get
        return self.list(request, *args, **kwargs)
product_mixin_view= ProductMixinView.as_view()

class ProductCreateApiView(generics.CreateAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer
    

get_create_view = ProductCreateApiView.as_view()

class ProductListApiView(generics.ListAPIView):
    serializer_class=ProductSerializer
    queryset=Product.objects.all()
    
    authentication_classes=[authentication.SessionAuthentication]
    permission_classes=[permissions.DjangoModelPermissions]

class ProductUpdateApiView(generics.UpdateAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer

class ProductDestroyApiView(generics.DestroyAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer
    