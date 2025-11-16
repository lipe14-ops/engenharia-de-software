from lxml import etree
from flask import request
import random
import string

def gerar_string_aleatoria(n: int) -> str:
    caracteres = string.ascii_letters + string.digits
    return ''.join(random.choice(caracteres) for _ in range(n))


def valid_schema(schema, file):
    with open(schema, "rb") as f:
        xmlschema_doc = etree.parse(f)

    schema_loaded = etree.XMLSchema(xmlschema_doc)
    xml_doc = etree.fromstring(file.read())
    file.seek(0)

    try:
        schema_loaded.assertValid(xml_doc)
        return True
    except:
        return False
    
def get_filtro():
    xml_filtro_string = None
    xpath_expr = None

    try:
        if request.method == 'GET':
            if 'filtro' in request.args:
                xml_filtro_string = request.args.get('filtro')

        elif request.method == 'POST':
            if 'filtro' in request.files:
                xml_filtro_bytes = request.files['filtro'].read()
                if xml_filtro_bytes:
                    xml_filtro_string = xml_filtro_bytes.decode('utf-8')
        
        if xml_filtro_string:
            root_filtro = etree.fromstring(xml_filtro_string)
            xpath_expr = root_filtro.xpath("string(//xpath)")

    except Exception as e:
        print(f"Erro ao processar get_filtro: {e}")
        pass 

    if xpath_expr and xpath_expr.strip():
        return xpath_expr
    else:
        return "//* "


FILE_UPLOAD_SUCCESS_MESSAGE = """<?xml version="1.0" encoding="UTF-8"?>
                <Success>
                <Code>SuccessXML</Code>
                <Message>O arquivo enviado</Message>
                <Details>O arquivo adicionado a base de dados</Details>
                </Success>
                """

FILE_UPLOAD_ERROR_MESSAGE = """<?xml version="1.0" encoding="UTF-8"?>
            <Error>
            <Code>InvalidXML</Code>
            <Message>O arquivo enviado não é válido</Message>
            <Details>O arquivo pode conter erros de sintaxe ou de validação.</Details>
            </Error>
            """
