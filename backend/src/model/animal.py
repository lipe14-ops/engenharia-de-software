from src.util import gerar_string_aleatoria
from pathlib import Path
import os
from lxml import etree

class AnimalModel:

    def add(self, file):
        filepath = os.getenv('MODEL_PATH', './data') + '/animal/' + gerar_string_aleatoria(20) + ".xml"
        file.save(filepath)
    
    def read_all(self, filtro):
        pasta = Path(os.getenv('MODEL_PATH', './data')) / 'animal'
        raiz_unificada = etree.Element("animais")

        for xml_path in pasta.glob("*.xml"):
            tree = etree.parse(str(xml_path))
            
            elementos = tree.xpath(filtro)

            for elem in elementos:
                if elem.tag == 'animal':
                    raiz_unificada.append(elem)

        return etree.ElementTree(raiz_unificada)
