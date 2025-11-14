from src.util import gerar_string_aleatoria
from pathlib import Path
import os
import xml.etree.ElementTree as ET

class AnimalModel:

    def add(self, file):
        filepath = os.getenv('MODEL_PATH', './data') + '/animal/' + gerar_string_aleatoria(20) + ".xml"
        file.save(filepath)


    def read_all(self):
        pasta = Path(os.getenv('MODEL_PATH', './data')) / 'animal'
        print(pasta)

        raiz_unificada = ET.Element('animais')  
        for xml_path in pasta.glob('*.xml'):
            tree = ET.parse(xml_path)
            root = tree.getroot()
            raiz_unificada.append(root)

        return ET.ElementTree(raiz_unificada)