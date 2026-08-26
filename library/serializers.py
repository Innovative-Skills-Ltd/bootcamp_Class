from rest_framework import serializers
from .models import Category, Author, Book

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields='__all__'
        
class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields='__all__'
        


# Book -> ModelSerializer?
class BookSerializer(serializers.ModelSerializer):
    
    author = AuthorSerializer(read_only=True)
    
    author_id= serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(),
        source='author',
        write_only=True
    )
    
    category = CategorySerializer(read_only=True)
    category_id= serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True
    )
    
    def get_book_info(self, obj):
        return f"{obj.title} by {obj.author.name}"
    
    class Meta:
        model = Book
        fields='__all__'
        
        # exclude= ['description']