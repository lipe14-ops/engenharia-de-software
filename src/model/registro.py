from pathlib import Path
from src.util import gerar_string_aleatoria
import xml.etree.ElementTree as ET
import os

class RegistroModel:

    def add(self, file):
        filepath = os.getenv('MODEL_PATH', './data') + '/registro/' + gerar_string_aleatoria(20) + ".xml"
        file.save(filepath)

    def read_all(self):
        pasta = Path(os.getenv('MODEL_PATH', './data')) / 'registro'

        raiz_unificada = ET.Element('registros')  
        for xml_path in pasta.glob('*.xml'):
            tree = ET.parse(xml_path)
            root = tree.getroot()
            raiz_unificada.append(root)

        return ET.ElementTree(raiz_unificada)

