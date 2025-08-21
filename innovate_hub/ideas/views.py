from django.shortcuts import render
from .models import Idea,Category,Tag
from .serializers import IdeaCreateSerializer,CategorySerializer,IdeaListSerializer,TagSerializer
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_list_or_404
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
# Create your views here.

#---------------------------------------------------------------------------------------------------------------------------

class CategoryListCreateView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#---------------------------------------------------------------------------------------------------------------------------

class CategoryDetailView(APIView):
    permission_classes =[IsAuthenticatedOrReadOnly]
    
    def get_object(self, pk):
        try:
            return Category.objects.get(pk=pk)
        except Category.DoesNotExist:
            return None
    
    def get(self, request, pk):
        category = self.get_object(pk)
        if not category:
            return Response({"error": "Category not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(category)
        return Response(serializer.data)
    
    def put(self, request, pk):
        category = self.get_object(pk)
        if not category:
            return Response({"error": "Category not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


#---------------------------------------------------------------------------------------------------------------------------

class TagListCreateView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get(self, request):
        tags = Tag.objects.all()
        serializer = TagSerializer(tags, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = TagSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#---------------------------------------------------------------------------------------------------------------------------
    
class TagDetailView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_object(self, pk):
        try:
            return Tag.objects.get(pk=pk)
        except Tag.DoesNotExist:
            return None
    
    def get(self, request, pk):
        tag = self.get_object(pk)
        if not tag:
            return Response({"error": "Tag not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = TagSerializer(tag)
        return Response(serializer.data)
    
    def put(self, request, pk):
        tag = self.get_object(pk)
        if not tag:
            return Response({"error": "Tag not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = TagSerializer(tag, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        tag = self.get_object(pk)
        if not tag:
            return Response({"error": "Tag not found"}, status=status.HTTP_404_NOT_FOUND)
        tag.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

#---------------------------------------------------------------------------------------------------------------------------

class IdeaListCreateView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    # parser_classes = [MultiPartParser, FormParser, JSONParser]
    
    def get(self, request):
        if request.user.is_authenticated:
            ideas = Idea.objects.all()
        else:
            ideas = Idea.objects.filter(visibility='public')
        serializer = IdeaListSerializer(ideas, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = IdeaCreateSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save(author=request.user.userprofile)
            return Response(IdeaListSerializer(serializer.instance).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class IdeaDetailView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    # parser_classes = [MultiPartParser, FormParser, JSONParser]
    
    def get_object(self, pk):
        try:
            return Idea.objects.get(pk=pk)
        except Idea.DoesNotExist:
            return None
    
    def get(self, request, pk):
        idea = self.get_object(pk)
        if not idea:
            return Response({"error": "Idea not found"}, status=status.HTTP_404_NOT_FOUND)
        if idea.visibility != 'public' and not request.user.is_authenticated:
            return Response({"error": "Unauthorized to view this idea"}, status=status.HTTP_403_FORBIDDEN)
        serializer = IdeaListSerializer(idea)
        return Response(serializer.data)
    
    def put(self, request, pk):
        idea = self.get_object(pk)
        if not idea:
            return Response({"error": "Idea not found"}, status=status.HTTP_404_NOT_FOUND)
        if idea.author != request.user.userprofile:
            return Response({"error": "Only the author can update this idea"}, status=status.HTTP_403_FORBIDDEN)
        serializer = IdeaCreateSerializer(idea, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(IdeaListSerializer(idea).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        idea = self.get_object(pk)
        if not idea:
            return Response({"error": "Idea not found"}, status=status.HTTP_404_NOT_FOUND)
        if idea.author != request.user.userprofile:
            return Response({"error": "Only the author can delete this idea"}, status=status.HTTP_403_FORBIDDEN)
        idea.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)