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
    
    def get_day_summary(self, target_date):
        registros_tree = self.model.read_all()
        root = registros_tree.getroot()

        contagem_por_area = defaultdict(int)
        animais_por_via = defaultdict(list)

        for registro in root:
            date = datetime.strptime(registro.find('dataHora').text, "%Y-%m-%dT%H:%M:%S")
            if date.date() != target_date.date():
                continue

            troca = registro.find('troca')
            via = registro.find('identificadorViaAcesso').text
            contagem_por_area[troca.find('para')] += 1
            contagem_por_area[troca.find('de')] -= 1
            animais_por_via[via].append((date, registro))

        for via, lista in animais_por_via.items():
            lista.sort(key=lambda x: x[0], reverse=True)

        raiz = ET.Element('resumoDia', {'data': target_date.strftime("%Y-%m-%d")})

        contagem_elem = ET.SubElement(raiz, 'quantidadePorVia')
        for area, count in contagem_por_area.items():
            area_elem = ET.SubElement(contagem_elem, 'area', {'nome': area.text})
            area_elem.text = str(count)

        animais_elem = ET.SubElement(raiz, 'animaisPorVia')
        for via, registros_lista in animais_por_via.items():
            via_elem = ET.SubElement(animais_elem, 'via', {'nome': via})
            for _, registro in registros_lista:

                registro_clone = ET.Element('registro')
                for child in registro:
                    registro_clone.append(child)
                via_elem.append(registro_clone)

        return ET.tostring(raiz, encoding='utf-8', method='xml').decode('utf-8')

    def is_valid(self, file):
        return valid_schema('./config/schema/registro.xsd', file)