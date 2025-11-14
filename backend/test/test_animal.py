import pytest
from client import enviar_xml, enviar_xml_com_filtro
from util import comparar_xml


class TestAdd:

    def test_xml_valido(self):
        arquivo = """<?xml version="1.0" encoding="UTF-8"?>
            <animal>
            <identificador>AN-001</identificador>
            <especie>Canis lupus familiaris</especie>
            <descricao>Cachorro doméstico da raça Labrador, cor amarela.</descricao>
            </animal>
        """

        response = enviar_xml('http://localhost:5000/animal/', arquivo)

        saida = """<?xml version="1.0" encoding="UTF-8"?>
            <Success>
            <Code>SuccessXML</Code>
            <Message>O arquivo enviado</Message>
            <Details>O arquivo adicionado a base de dados</Details>
            </Success>
        """

        assert comparar_xml(saida, response)

    def test_xml_invalido(self):
        arquivo = """<?xml version="1.0" encoding="UTF-8"?>
            <animal>
            <especie>Canis lupus familiaris</especie>
            <descricao>Cachorro doméstico da raça Labrador, cor amarela.</descricao>
            </animal>
        """

        response = enviar_xml('http://localhost:5000/animal/', arquivo)

        saida = """<?xml version="1.0" encoding="UTF-8"?>
            <Error>
            <Code>InvalidXML</Code>
            <Message>O arquivo enviado não é válido</Message>
            <Details>O arquivo pode conter erros de sintaxe ou de validação.</Details>
            </Error>
        """

        assert comparar_xml(saida, response)


class TestReadAll:

    def test_consulta(self):
        arquivo = """"""

        filtro = """
        <filtro>
            <xpath>//animal[identificador='AN-001']</xpath>
        </filtro>
        """
        
        response = enviar_xml_com_filtro('http://localhost:5000/animal/', arquivo, filtro, metodo_http="GET")      

        assert '<animais>' in response and '</animais>' in response

    def test_consulta_filtragem(self):
        arquivo = """"""

        filtro = """
        <filtro>
            <xpath>aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa</xpath>
        </filtro>
        """
        
        response = enviar_xml_com_filtro('http://localhost:5000/animal/', arquivo, filtro, metodo_http="GET")      

        assert '<animais />' in response