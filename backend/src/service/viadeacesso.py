from src.util import valid_schema
import os
import xml.etree.ElementTree as ET

class ViaDeAcessoService:
    def __init__(self, model) -> None:
        self.model = model

    def add(self, via_de_acesso):
        self.model.add(via_de_acesso)

    def is_valid(self, file):
        return valid_schema(os.getenv('MODEL_VIADEACESSO_SCHEMA_PATH', './config/echema/viadecesso.xsd'), file)

    def read_all(self, filtro):
        return ET.tostring(self.model.read_all(filtro).getroot(), encoding='utf-8', method='xml').decode('utf-8')