from flask import request, Response
from src.util import FILE_UPLOAD_ERROR_MESSAGE, FILE_UPLOAD_SUCCESS_MESSAGE, get_filtro
from lxml import etree

class ViaDeAcessoController:
    def __init__(self, service):
        self.service = service

    def add(self):
        file = request.files['file']

        if self.service.is_valid(file):
            self.service.add(file)
            return Response(FILE_UPLOAD_SUCCESS_MESSAGE, status=200, mimetype='application/xml')
        
        return Response(FILE_UPLOAD_ERROR_MESSAGE, status=400, mimetype='application/xml') 

    def read_all(self):
        filtro = get_filtro()
        return Response(self.service.read_all(filtro), status=200, mimetype='application/xml')