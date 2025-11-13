from src.util import gerar_string_aleatoria

class AnimalModel:

    def add(self, file):
        filepath = './data' + '/animal/' + gerar_string_aleatoria(20) + ".xml"
        file.save(filepath)
