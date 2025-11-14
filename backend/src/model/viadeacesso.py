from src.util import gerar_string_aleatoria
import os
from lxml import etree
from pathlib import Path

class ViaDeAcessoModel:

    def add(self, file):
        filepath = os.getenv('MODEL_PATH', './data') + '/viadeacesso/' + gerar_string_aleatoria(20) + ".xml"
        file.save(filepath)

    def read_all(self, filtro):
        pasta = Path(os.getenv('MODEL_PATH', './data')) / 'viadeacesso'

        raiz_unificada = etree.Element("viasdeacesso")

        for xml_path in pasta.glob("*.xml"):
            tree = etree.parse(str(xml_path))
            root = tree.getroot()

            elementos = root.xpath(filtro)

            for elem in elementos:
                raiz_unificada.append(elem)

        return etree.ElementTree(raiz_unificada)
