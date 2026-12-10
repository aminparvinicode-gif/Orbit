from rest_framework import serializers


class UserSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    age = serializers.IntegerField()

class NoteSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=200)
    content = serializers.CharField(max_length=20000)

    def validate_title(self , value):

        if not value.strip():
            raise serializers.ValidationError(
                "title cannot be empty. "
            )

        return value