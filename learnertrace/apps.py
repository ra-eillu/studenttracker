from django.apps import AppConfig


class LearnertraceConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'learnertrace'

    def ready(self):
        from . import signals  # noqa