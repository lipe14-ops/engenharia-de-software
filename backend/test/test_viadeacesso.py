import pytest
from client import enviar_xml, enviar_xml_com_filtro
from util import comparar_xml


class TestAdd:

    def test_xml_valido(self):
        arquivo = """<?xml version="1.0" encoding="UTF-8"?>
            <viaAcesso>
            <identificador>VA-1001</identificador>
            <estado>aberto</estado>
            <animaisAutorizados>
                <identificadorAnimalAutorizado>A001</identificadorAnimalAutorizado>
                <identificadorAnimalAutorizado>A002</identificadorAnimalAutorizado>
            </animaisAutorizados>
            <ambientes>
                <ambiente>entrada</ambiente>
                <ambiente>saida</ambiente>
            </ambientes>
            </viaAcesso>
        """

        response = enviar_xml('http://localhost:5000/viadeacesso/', arquivo)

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
            <viaAcesso>
            <estado>aberto</estado>
            <animaisAutorizados>
                <identificadorAnimalAutorizado>A001</identificadorAnimalAutorizado>
                <identificadorAnimalAutorizado>A002</identificadorAnimalAutorizado>
            </animaisAutorizados>
            <ambientes>
                <ambiente>entrada</ambiente>
                <ambiente>saida</ambiente>
            </ambientes>
            </viaAcesso>
        """

        response = enviar_xml('http://localhost:5000/viadeacesso/', arquivo)

        saida = """<?xml version="1.0" encoding="UTF-8"?>
            <Error>
            <Code>InvalidXML</Code>
            <Message>O arquivo enviado não é válido</Message>
            <Details>O arquivo pode conter erros de sintaxe ou de validação.</Details>
            </Error>
        """

        assert comparar_xml(saida, response)


    def test_erro_de_faixa(self):
        arquivo = """<?xml version="1.0" encoding="UTF-8"?>
            <viaAcesso>
            <identificador>VA-1001</identificador>
            <estado>open</estado>
            <animaisAutorizados>
                <identificadorAnimalAutorizado>A001</identificadorAnimalAutorizado>
                <identificadorAnimalAutorizado>A002</identificadorAnimalAutorizado>
            </animaisAutorizados>
            <ambientes>
                <ambiente>entrada</ambiente>
                <ambiente>saida</ambiente>
            </ambientes>
            </viaAcesso>
        """

        response = enviar_xml('http://localhost:5000/viadeacesso/', arquivo)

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
            <xpath>//*</xpath>
        </filtro>
        """
        
        response = enviar_xml_com_filtro('http://localhost:5000/viadeacesso/', arquivo, filtro, metodo_http="GET")      

        assert '<viasdeacesso>' in response and '</viasdeacesso>' in response

    def test_consulta_filtragem(self):
        arquivo = """"""

        filtro = """
        <filtro>
            <xpath>aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa</xpath>
        </filtro>
        """
        
        response = enviar_xml_com_filtro('http://localhost:5000/viadeacesso/', arquivo, filtro, metodo_http="GET")      

        assert '<viasdeacesso />' in response
