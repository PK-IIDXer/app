import uuid
from django.db import models
from django.conf import settings
from django_extensions.db.models import TimeStampedModel


class Category(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, verbose_name="カテゴリ名", blank=True, null=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="categories"
    )

    class Meta:
        verbose_name = verbose_name_plural = "カテゴリ"

    def __str__(self):
        return self.name


class Step(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="steps"
    )
    parent_step = models.ForeignKey(
        "self", on_delete=models.CASCADE, blank=True, null=True, related_name='sub_steps'
    )
    title = models.TextField(verbose_name="タイトル")
    memo = models.TextField(verbose_name="メモ", blank=True, null=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="steps"
    )
    is_completed = models.BooleanField(default=False, verbose_name="完了フラグ")

    class Meta:
        verbose_name = verbose_name_plural = "ステップ"

    def __str__(self):
        return self.title
