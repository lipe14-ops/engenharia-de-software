from collections import defaultdict
from datetime import datetime
from src.util import valid_schema
import xml.etree.ElementTree as ET

class RegistroService:
    def __init__(self, model) -> None:
        self.model = model

    def add(self, registo):
        self.model.add(registo)

    def show_most_recent_track(self):
        animais = {}
        
        registros = self.model.read_all()

        for registro in registros.getroot():
            print(registro)
            animal = registro.find('identificadorAnimal').text
            date = datetime.fromisoformat(registro.find('dataHora').text)
            
            if not animais.get(animal):
                animais[animal] = registro
                continue

            if date.fromisoformat(animais[animal].find('dataHora').text) < date:
                animais[animal] = registro
        
        raiz = ET.Element('registros') 
        for _, registro in animais.items():
            raiz.append(registro)
        
        return ET.tostring(raiz, encoding='utf-8', method='xml').decode('utf-8')

    def is_valid(self, file):
        return valid_schema('./config/schema/registro.xsd', file)