from django.apps import AppConfig


class StepsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "api.steps"
    verbose_name = verbose_name_plural = "ステップ管理"


class StepAdminConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "api.steps"
    verbose_name = verbose_name_plural = "ステップ管理(管理画面用)"
