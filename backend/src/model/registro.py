from pathlib import Path
from src.util import gerar_string_aleatoria
from lxml import etree
import os

class RegistroModel:

    def add(self, file):
        filepath = os.getenv('MODEL_PATH', './data') + '/registro/' + gerar_string_aleatoria(20) + ".xml"
        file.save(filepath)

    def read_all(self, filtro):
        pasta = Path(os.getenv('MODEL_PATH', './data')) / 'registro'
        raiz_unificada = etree.Element("registros")

        for xml_path in pasta.glob("*.xml"):
            tree = etree.parse(str(xml_path))
            
            elementos = tree.xpath(filtro)

            for elem in elementos:
                if elem.tag == 'registro':
                    raiz_unificada.append(elem)

        return etree.ElementTree(raiz_unificada)
