from django.core.files.storage import FileSystemStorage

from ofogh360 import settings


class ImagePredictStorage(FileSystemStorage):
    def __init__(self):
        super().__init__(location=settings.IMAGE_PREDICT_STORAGE_PATH,
                         base_url=settings.IMAGE_PREDICT_BASE_URL)