from rest_framework import serializers
from .models import Step

class StepRootListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Step
        fields = '__all__'


class StepDetailListSerializer(serializers.ModelSerializer):
    sub_steps = serializers.SerializerMethodField()

    class Meta:
        model = Step
        fields = '__all__'

    def get_sub_steps(self, obj):
        """再帰的に子stepを取得してシリアライズ"""
        sub_steps = obj.sub_steps.all()
        if sub_steps.exists():
            return StepDetailListSerializer(sub_steps, many=True).data
        return []
