import requests
from io import BytesIO

def enviar_xml_com_filtro(url: str, xml_conteudo: str, filtro: str, metodo_http: str = "POST") -> str:

    metodo_http = metodo_http.upper()
    if metodo_http not in ["GET", "POST", "PUT", "PATCH", "DELETE"]:
        raise ValueError("Método HTTP inválido. Use GET, POST, PUT, PATCH ou DELETE.")

    files = { 
        "filtro": ("filtro.xml", BytesIO(filtro.encode("utf-8")), "application/xml"),
        "file": ("upload.xml", BytesIO(xml_conteudo.encode("utf-8")), "application/xml")
        }

    if metodo_http == "POST":
        response = requests.post(url, files=files)
    elif metodo_http == "PUT":
        response = requests.put(url, files=files)
    elif metodo_http == "PATCH":
        response = requests.patch(url, files=files)
    elif metodo_http == "DELETE":
        response = requests.delete(url, files=files)
    elif metodo_http == "GET":
        response = requests.get(url, params={"filtro": filtro}, files=files)

    return response.text


def enviar_xml(url: str, xml_conteudo: str, metodo_http: str = "POST") -> str:

    metodo_http = metodo_http.upper()
    if metodo_http not in ["GET", "POST", "PUT", "PATCH", "DELETE"]:
        raise ValueError("Método HTTP inválido. Use GET, POST, PUT, PATCH ou DELETE.")

    files = {"file": ("upload.xml", BytesIO(xml_conteudo.encode("utf-8")), "application/xml")}

    if metodo_http == "POST":
        response = requests.post(url, files=files)
    elif metodo_http == "PUT":
        response = requests.put(url, files=files)
    elif metodo_http == "PATCH":
        response = requests.patch(url, files=files)
    elif metodo_http == "DELETE":
        response = requests.delete(url, files=files)
    elif metodo_http == "GET":
        response = requests.get(url, files=files)

    return response.text



arquivo = """"""

filtro = """
<filtro>
    <xpath>//registro[identificadorAnimal="0"]</xpath>
</filtro>
"""

response = enviar_xml_com_filtro('http://localhost:5000/registro/summary/2025-11-13', arquivo, filtro, metodo_http="GET")      

print(response)