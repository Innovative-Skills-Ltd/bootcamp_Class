from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.generics import RetrieveAPIView, ListCreateAPIView
from rest_framework.response import Response
from rest_framework import status
from .models import Category, Author, Book
from .serializers import CategorySerializer, AuthorSerializer, BookSerializer
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

# Create your views here.

# apiview -> 

# def get(self, reguest)
# generic views -> 
# modelviewset -> 

# class BookListView(APIView):
#     def get(self, request):
#         books = Book.objects.all()
#         serializer = BookSerializer(books, many=True)
#         return Response(serializer.data)
    
#     def post(self, request):
#         serializer = BookSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(
#                 serializer.data,
#                 status=status.HTTP_201_CREATED
#             )
#         return Response(
#             serializer.errors,
#             status=status.HTTP_400_BAD_REQUEST
#         )
        
# Generic Views
# get + post -> ListCreateAPIView
# get one + put + delete  -> RetrieveAPIView

# class BookListCreateView(ListCreateAPIView):
#     queryset = Book.objects.all()
#     serializer_class= BookSerializer
    
    
#ModelViewSet
# get, post, put, delete, 

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [AllowAny]


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [AllowAny]
    
    filter_backends= [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    filterset_fields = ['category','category__name', 'language']
    
    
    search_fields = ['title','@title','^title','=title','category__name', 'language', 'author__name']
    
    ordering= ['-id']



