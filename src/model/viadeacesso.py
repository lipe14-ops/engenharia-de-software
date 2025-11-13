from src.util import gerar_string_aleatoria

class ViaDeAcessoModel:

    def add(self, file):
        filepath = './data' + '/viadeacesso/' + gerar_string_aleatoria(20) + ".xml"
        file.save(filepath)

