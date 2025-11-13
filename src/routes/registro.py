from apiflask import APIBlueprint
from src.controller.registro import RegistroController
from src.service.registro import RegistroService
from src.model.registro import RegistroModel

registro_blueprint = APIBlueprint('registro', __name__)

model = RegistroModel()
service = RegistroService(model)
controller = RegistroController(service)

registro_blueprint.post('/')
def add():
    return controller.add()
