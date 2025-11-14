from apiflask import APIBlueprint

from src.controller.viadeacesso import ViaDeAcessoController
from src.service.viadeacesso import ViaDeAcessoService
from src.model.viadeacesso import ViaDeAcessoModel

viadeacesso_blueprint = APIBlueprint('via de acesso', __name__)

model = ViaDeAcessoModel()
service = ViaDeAcessoService(model)
controller = ViaDeAcessoController(service)

@viadeacesso_blueprint.post('/')
@viadeacesso_blueprint.doc(summary='adicionar via de acesso', description='adiciona uma nova via de acesso a base de arquivos.')
def add():
    return controller.add()

@viadeacesso_blueprint.get('/')
@viadeacesso_blueprint.doc(summary='listar vias de acesso', description='lista todos as vias de acesso cadastradas.')
def read_all():
    return controller.read_all()