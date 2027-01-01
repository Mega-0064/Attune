from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from .models import Task, Subtask

# Create your serializer model(s) here.

class SubtaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subtask
        fields = [
            "id",
            "title",
            "is_completed",
            "order",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

class TaskSerializer(serializers.ModelSerializer):
    subtasks = SubtaskSerializer(many=True, read_only=True)

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "priority",
            "status",
            "due_date",

            "estimated_duration_minutes",
            "created_at",
            "updated_at",
            "completed_at",
            "subtasks",
        ]
        read_only_fields = [
            "id", 
            "created_at",
            "updated_at",
            "completed_at",
        ]

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,

        validators=[validate_password]
    )

    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email", ""),
            password=validated_data["password"],
        )

        return user
    
class SubtaskWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subtask
        fields = [
            "id",
            "task",
            "title",
            "is_completed",
            "order",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]