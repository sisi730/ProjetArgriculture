from django.apps import AppConfig

class MlAgentConfig(AppConfig):
    name = 'ml_agent'

    def ready(self):
        import ml_agent.signals  