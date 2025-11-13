from apiflask import APIBlueprint
from src.controller.animal import AnimalController
from src.service.animal import AnimalService
from src.model.animal import AnimalModel

animal_blueprint = APIBlueprint('animal', __name__)

model = AnimalModel()
service = AnimalService(model)
controller = AnimalController(service)

@animal_blueprint.post('/')
def add():
    return controller.add()
