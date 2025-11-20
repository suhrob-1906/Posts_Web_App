from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Post

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ('id', 'username', 'password', 'email')
        extra_kwargs = {
            'email': {'required': False},
        }

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class PostSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Post
        fields = [
            'id',
            'username',
            'text',
            'image',
            'created_at',
            'author',
        ]
        read_only_fields = [
            'id',
            'username',
            'created_at',
            'author',
        ]

    def validate_image(self, value):
        valid_extensions = ['jpg', 'jpeg', 'png', 'gif', 'webp']
        name = value.name.lower()

        if not any(name.endswith(ext) for ext in valid_extensions):
            raise serializers.ValidationError(
                'Только изображения: jpg, jpeg, png, gif, webp'
            )

        return value
