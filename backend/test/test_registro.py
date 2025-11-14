import pytest
from client import enviar_xml, enviar_xml_com_filtro
from util import comparar_xml


class TestAdd:

    def test_xml_valido(self):
        arquivo = """<?xml version="1.0" encoding="UTF-8"?>
            <registro>
            <identificadorAnimal>0</identificadorAnimal>
            <identificadorViaAcesso>VA-002</identificadorViaAcesso>
            <dataHora>2025-11-13T00:00:00</dataHora>
            <troca>
                <de>A</de>
                <para>B</para>
            </troca>
            </registro>
        """

        response = enviar_xml('http://localhost:5000/registro/', arquivo)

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
            <registro>
            <identificadorAnimal>0</identificadorAnimal>
            <dataHora>2025-11-13T00:00:00</dataHora>
            <troca>
                <de>A</de>
                <para>B</para>
            </troca>
            </registro>
        """

        response = enviar_xml('http://localhost:5000/registro/', arquivo)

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
            <registro>
            <identificadorViaAcesso>VA-002</identificadorViaAcesso>
            <identificadorAnimal>0</identificadorAnimal>
            <dataHora>2025-11-13</dataHora>
            <troca>
                <de>A</de>
                <para>B</para>
            </troca>
            </registro>
        """

        response = enviar_xml('http://localhost:5000/registro/', arquivo)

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
        
        response = enviar_xml_com_filtro('http://localhost:5000/registro/', arquivo, filtro, metodo_http="GET")      

        assert '<registros>' in response and '</registros>' in response

    def test_consulta_filtragem(self):
        arquivo = """"""

        filtro = """
        <filtro>
            <xpath>aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa</xpath>
        </filtro>
        """
        
        response = enviar_xml_com_filtro('http://localhost:5000/registro/', arquivo, filtro, metodo_http="GET")      

        assert '<registros />' in response


class TestLocalization:

    def test_consulta(self):
        arquivo = """"""

        filtro = """
        <filtro>
            <xpath>//registro</xpath>
        </filtro>
        """

        response = enviar_xml_com_filtro('http://localhost:5000/registro/localization', arquivo, filtro, metodo_http="GET")      

        assert '<registros>' in response

    def test_consulta_filtro(self):
        arquivo = """"""

        filtro = """
        <filtro>
          <xpath>//registro[identificadorAnimal="0"]</xpath>
        </filtro>
        """

        response = enviar_xml_com_filtro('http://localhost:5000/registro/localization', arquivo, filtro, metodo_http="GET")      

        saida = """<registros><registro>
            <identificadorAnimal>0</identificadorAnimal>
            <identificadorViaAcesso>VA-002</identificadorViaAcesso>
            <dataHora>2025-11-13T00:00:00</dataHora>
            <troca>
                <de>A</de>
                <para>B</para>
            </troca>
            </registro></registros>"""

        assert comparar_xml(saida, response)

class TestTransition:

    def test_valid_transitions(self):
        arquivo = """"""

        filtro = """
        <filtro>
          <xpath>//registro[identificadorAnimal="0"]</xpath>
        </filtro>
        """

        response = enviar_xml_com_filtro('http://localhost:5000/registro/check_transition', arquivo, filtro, metodo_http="GET")      

        saida = """<verificacaoTransicoes><animal id="0"><alerta tipo="ok">Todas as transições válidas</alerta></animal></verificacaoTransicoes>"""

        assert comparar_xml(saida, response)

class TestSummary:

    def teste_valid_summarry(self):
        

        arquivo = """"""

        filtro = """
        <filtro>
          <xpath>//registro[identificadorAnimal="0"]</xpath>
        </filtro>
        """

        response = enviar_xml_com_filtro('http://localhost:5000/registro/summary/2025-11-13', arquivo, filtro, metodo_http="GET")      

        saida = """<resumoDia data="2025-11-13"><quantidadePorVia><area nome="B">1</area><area nome="A">-1</area></quantidadePorVia><animaisPorVia><via nome="VA-002"><registro><identificadorAnimal>0</identificadorAnimal>
            <identificadorViaAcesso>VA-002</identificadorViaAcesso>
            <dataHora>2025-11-13T00:00:00</dataHora>
            <troca>
                <de>A</de>
                <para>B</para>
            </troca>
            </registro></via></animaisPorVia></resumoDia>"""

        assert comparar_xml(saida, response)