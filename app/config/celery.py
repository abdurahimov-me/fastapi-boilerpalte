from os import getenv

from config.settings import APP_SETTINGS

broker_url = getenv("CELERY_BROKER_URL", APP_SETTINGS.REDIS_URL)
result_backend = getenv("CELERY_RESULT_BACKEND", APP_SETTINGS.REDIS_URL)
timezone = APP_SETTINGS.TIME_ZONE
broker_connection_retry_on_startup = True

# Add task modules to imports and periodic jobs to beat_schedule.
imports = ()
beat_schedule = {}
