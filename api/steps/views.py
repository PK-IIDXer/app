from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import get_object_or_404
from .models import Step
from .serializers import StepRootListSerializer, StepDetailListSerializer


class StepRootListViewSet(viewsets.ReadOnlyModelViewSet):
    """ステップルートの一覧を取得するビューセット"""

    serializer_class = StepRootListSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['is_completed']
    search_fields = ['title']
    
    def get_queryset(self):
        return Step.objects.filter(user=self.request.user, parent_step=None)


class StepDetailListViewSet(viewsets.ReadOnlyModelViewSet):
    """親stepのidを受け取り、再帰的に子stepを取得するビューセット"""

    serializer_class = StepDetailListSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """認証済みユーザーの親step（parent_step=None）のみを取得"""
        return Step.objects.filter(user=self.request.user, parent_step=None)

    def get_object(self):
        """親step（parent_step=None）を取得"""
        queryset = self.get_queryset()
        obj = get_object_or_404(queryset, pk=self.kwargs['pk'])
        return obj
