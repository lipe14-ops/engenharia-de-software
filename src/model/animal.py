from src.util import gerar_string_aleatoria
import os

class AnimalModel:

    def add(self, file):
        filepath = os.getenv('MODEL_PATH', './data') + '/animal/' + gerar_string_aleatoria(20) + ".xml"
        file.save(filepath)
