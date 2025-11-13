from flask import request
from src.util import FILE_UPLOAD_ERROR_MESSAGE, FILE_UPLOAD_SUCCESS_MESSAGE

class RegistroController:
    def __init__(self, service):
        self.service = service

    def add(self):
        file = request.files['file']

        if self.service.is_valid(file):
            self.service.add(file)
            return FILE_UPLOAD_SUCCESS_MESSAGE
        
        return FILE_UPLOAD_ERROR_MESSAGE
    
    def show_most_recent_track(self):
        return self.service.show_most_recent_track()