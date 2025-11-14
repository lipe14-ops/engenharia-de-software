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
    xml_filtro_bytes = request.files["filtro"].read()

    root_filtro = etree.fromstring(xml_filtro_bytes)

    xpath_expr = root_filtro.xpath("string(//xpath)")

    if not xpath_expr.strip():
        xpath_expr = '//*'

    return xpath_expr


FILE_UPLOAD_SUCCESS_MESSAGE = """
                <?xml version="1.0" encoding="UTF-8"?>
                <Success>
                <Code>SuccessXML</Code>
                <Message>O arquivo enviado</Message>
                <Details>O arquivo adicionado a base de dados</Details>
                </Success>
                """

FILE_UPLOAD_ERROR_MESSAGE = """
            <?xml version="1.0" encoding="UTF-8"?>
            <Error>
            <Code>InvalidXML</Code>
            <Message>O arquivo enviado não é válido</Message>
            <Details>O arquivo pode conter erros de sintaxe ou de validação.</Details>
            </Error>
            """
