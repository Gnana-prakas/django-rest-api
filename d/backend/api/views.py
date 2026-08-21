from django.shortcuts import render
from django.http import JsonResponse,HttpResponse
from product.models import Product
from django.forms.models import model_to_dict
import json
from rest_framework.response import Response
from rest_framework.decorators import api_view
from product.serializers import ProductSerializer
# Create your views here.

@api_view(["POST"])
def api_view(request, *args, **kwargs):
    instance=ProductSerializer(data=request.data)
    if instance.is_valid():
        instance.save()
        data=instance.data
        return Response(data)

    