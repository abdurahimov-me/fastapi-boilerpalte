from celery import Celery

celery_app = Celery("census_analysis")
celery_app.config_from_object("config.celery")
