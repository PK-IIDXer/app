from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Step
from .serializers import StepRootListSerializer


class StepRootListViewSet(viewsets.ReadOnlyModelViewSet):
    """ステップルートの一覧を取得するビューセット"""

    serializer_class = StepRootListSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['is_completed']
    search_fields = ['title']

    def get_queryset(self):
        return Step.objects.filter(user=self.request.user, parent_step=None)


# parent_step=NoneのStepデータに紐づくStepの一覧を取得するビュー
# クエリパラメータ：is_completed
# permission：認証済みユーザーに紐づくデータのみ

# StepのCRUDを行うビュー
# permission：認証済みユーザーに紐づくデータのみ
