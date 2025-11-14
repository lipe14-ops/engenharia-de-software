from flask import request, Response
from src.util import FILE_UPLOAD_ERROR_MESSAGE, FILE_UPLOAD_SUCCESS_MESSAGE, get_filtro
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
        filtro = get_filtro()
        return Response(self.service.show_most_recent_track(filtro), status=200, mimetype='application/xml') 
    
    def get_day_summary(self, day):
        filtro = get_filtro()
        day_target = datetime.strptime(day, "%Y-%m-%d")
        return Response(self.service.get_day_summary(day_target, filtro), status=200, mimetype='application/xml') 
    
    def check_animal_transitions(self):
        filtro = get_filtro()
        return Response(self.service.check_animal_transitions(filtro), status=200, mimetype='application/xml')
    
    def read_all(self):
        filtro = get_filtro()
        return Response(self.service.read_all(filtro), status=200, mimetype='application/xml')