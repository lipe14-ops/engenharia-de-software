from apiflask import APIBlueprint

from src.controller.viadeacesso import ViaDeAcessoController
from src.service.viadeacesso import ViaDeAcessoService
from src.model.viadeacesso import ViaDeAcessoModel

viadeacesso_blueprint = APIBlueprint('viadeacesso', __name__)

model = ViaDeAcessoModel()
service = ViaDeAcessoService(model)
controller = ViaDeAcessoController(service)

@viadeacesso_blueprint.post('/')
def add():
    return controller.add()
