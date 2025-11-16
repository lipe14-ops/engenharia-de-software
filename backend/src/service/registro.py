from collections import defaultdict
from datetime import datetime
from src.util import valid_schema
import xml.etree.ElementTree as ET
from lxml import etree
import copy
import os

class RegistroService:
    def __init__(self, model) -> None:
        self.model = model

    def add(self, registo):
        self.model.add(registo)

    def show_most_recent_track(self, filtro):
        animais = {}
        
        registros = self.model.read_all(filtro)

        for registro in registros.getroot():
            print(ET.tostring(registro))
            animal = registro.find('identificadorAnimal').text
            date = datetime.fromisoformat(registro.find('dataHora').text)
            
            if not animais.get(animal):
                animais[animal] = registro
                continue

            if date.fromisoformat(animais[animal].find('dataHora').text) < date:
                animais[animal] = registro
        
        raiz = etree.Element('registros') 
        for _, registro in animais.items():
            raiz.append(registro)
        
        return ET.tostring(raiz, encoding='utf-8', method='xml').decode('utf-8')
    
    def get_day_summary(self, target_date, filtro):
        """
        Gera um relatório de fluxo para uma data específica (RF4).
        - Calcula o saldo de animais por local.
        - Lista os animais que passaram por cada via, ordenados pelo mais recente.
        """
        
        registros_tree = self.model.read_all(filtro)
        root = registros_tree.getroot()

        contagem_por_area = defaultdict(int)
        animais_por_via = defaultdict(list)

        for registro in root:
            try:
                data_str = registro.find('dataHora').text
                if not data_str:
                    continue 
                date = datetime.strptime(data_str, "%Y-%m-%dT%H:%M:%S")
            except (ValueError, TypeError, AttributeError):
                continue

            if date.date() != target_date:
                continue

            troca = registro.find('troca')
            via_tag = registro.find('identificadorViaAcesso')

            if troca is None or via_tag is None or via_tag.text is None:
                continue 

            via = via_tag.text
            para_tag = troca.find('para')
            de_tag = troca.find('de')

            if para_tag is None or de_tag is None or para_tag.text is None or de_tag.text is None:
                continue

            contagem_por_area[para_tag.text] += 1
            contagem_por_area[de_tag.text] -= 1

            animais_por_via[via].append((date, registro))

        for via, lista in animais_por_via.items():
            lista.sort(key=lambda x: x[0], reverse=True)
        
        raiz = etree.Element('resumoDia', {'data': target_date.strftime("%Y-%m-%d")})

        contagem_elem = etree.SubElement(raiz, 'quantidadePorVia')
        for area, count in contagem_por_area.items():
            area_elem = etree.SubElement(contagem_elem, 'area', {'nome': area})
            area_elem.text = str(count)

        animais_elem = etree.SubElement(raiz, 'animaisPorVia')
        for via, registros_lista in animais_por_via.items():
            via_elem = etree.SubElement(animais_elem, 'via', {'nome': via})
            for _, registro in registros_lista:
                registro_clone = copy.deepcopy(registro)
                via_elem.append(registro_clone)

        return etree.tostring(raiz, encoding='utf-8', method='xml').decode('utf-8')
    
    def check_animal_transitions(self, filtro):

        registros_tree = self.model.read_all(filtro)
        root = registros_tree.getroot()

        registros_por_animal = defaultdict(list)
        for registro in root:
            animal = registro.find('identificadorAnimal').text
            date = datetime.strptime(registro.find('dataHora').text, "%Y-%m-%dT%H:%M:%S")

            registros_por_animal[animal].append((date, registro))

        for registros_lista in registros_por_animal.values():
            registros_lista.sort(key=lambda x: x[0])

        raiz = ET.Element('verificacaoTransicoes')

        for animal, registros_lista in registros_por_animal.items():
            animal_elem = ET.SubElement(raiz, 'animal', {'id': animal})
            alerta_flag = False
            ultimo_para = None

            for _, registro in registros_lista:
                troca = registro.find('troca')
                de_amb = troca.find('de').text
                para_amb = troca.find('para').text

                if ultimo_para and de_amb != ultimo_para:
                    alerta_elem = ET.SubElement(animal_elem, 'alerta', {'tipo': 'fuga'})
                    alerta_elem.text = f"Transição inválida: de '{de_amb}' para '{para_amb}' em {registro.find('dataHora').text}"
                    alerta_flag = True

                ultimo_para = para_amb

            if not alerta_flag:
                alerta_elem = ET.SubElement(animal_elem, 'alerta', {'tipo': 'ok'})
                alerta_elem.text = "Todas as transições válidas"

        return ET.tostring(raiz, encoding='utf-8', method='xml').decode('utf-8')


    def is_valid(self, file):
        return valid_schema(os.getenv('MODEL_REGISTRO_SCHEMA_PATH', './config/schema/registro.xsd'), file)
    
    def read_all(self, filtro):
        return ET.tostring(self.model.read_all(filtro).getroot(), encoding='utf-8', method='xml').decode('utf-8')