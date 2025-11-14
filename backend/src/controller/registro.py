from flask import request, Response
from src.util import FILE_UPLOAD_ERROR_MESSAGE, FILE_UPLOAD_SUCCESS_MESSAGE
from datetime import datetime

class RegistroController:
    def __init__(self, service):
        self.service = service

    def add(self):
        file = request.files['file']

        if self.service.is_valid(file):
            self.service.add(file)
            return Response(FILE_UPLOAD_SUCCESS_MESSAGE, status=200, mimetype='application/xml')
        
        return Response(FILE_UPLOAD_ERROR_MESSAGE, status=400, mimetype='application/xml') 
    
    def show_most_recent_track(self):
        return Response(self.service.show_most_recent_track(), status=200, mimetype='application/xml') 
    
    def get_day_summary(self, day):
        day_target = datetime.strptime(day, "%Y-%m-%d")
        return Response(self.service.get_day_summary(day_target), status=200, mimetype='application/xml') 
    
    def check_animal_transitions(self):
        return Response(self.service.check_animal_transitions(), status=200, mimetype='application/xml')
    
    def read_all(self):
        return Response(self.service.read_all(), status=200, mimetype='application/xml')