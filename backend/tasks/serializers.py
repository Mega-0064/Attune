from rest_framework import serializers
from .models import Task, Subtask

# Create your serializer model(s) here.

class SubtaskSerializer(serializers.ModelSerializer):
    class Meta:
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