from src.util import gerar_string_aleatoria

class RegistroModel:

    def add(self, file):
        filepath = './data' + '/registro/' + gerar_string_aleatoria(20) + ".xml"
        file.save(filepath)

