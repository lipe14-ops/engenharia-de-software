from apiflask import APIBlueprint
from src.controller.animal import AnimalController
from src.service.animal import AnimalService
from src.model.animal import AnimalModel

animal_blueprint = APIBlueprint('animal', __name__)

model = AnimalModel()
service = AnimalService(model)
controller = AnimalController(service)

@animal_blueprint.post('/')
@animal_blueprint.doc(summary='adicionar animal', description='adiciona um novo animal base de arquivos.')
def add():
    return controller.add()

@animal_blueprint.get('/')
@animal_blueprint.doc(summary='listar animais', description='lista todos os animais cadastrados.')
def read_all():
    return controller.read_all()
