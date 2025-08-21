from rest_framework import serializers
from .models import Category,Tag,Idea
from users.serializers import CustomUserSerializer


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

class IdeaListSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    tags = TagSerializer(many=True)
    author = CustomUserSerializer()

    class Meta:
        model = Idea
        fields = ['id', 'title', 'description', 'category', 'tags', 'author',
                  'created_at', 'updated_at', 'status', 'visibility', 'attachments']

class IdeaCreateSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    tags = serializers.PrimaryKeyRelatedField(many=True, queryset=Tag.objects.all())

    class Meta:
        model = Idea
        fields = ['title', 'description', 'category', 'tags',
                  'status', 'visibility', 'attachments']