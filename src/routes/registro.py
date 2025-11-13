from apiflask import APIBlueprint
from src.controller.registro import RegistroController
from src.service.registro import RegistroService
from src.model.registro import RegistroModel

registro_blueprint = APIBlueprint('registro', __name__)

model = RegistroModel()
service = RegistroService(model)
controller = RegistroController(service)

@registro_blueprint.post('/')
def add():
    return controller.add()

@registro_blueprint.get('/')
def show_most_recent_track():
    return controller.show_most_recent_track()

@registro_blueprint.get('/summary/<string:day>')
def get_day_summary(day):
    return controller.get_day_summary(day)

@registro_blueprint.get('/check_transition')
def check_animal_transitions():
    return controller.check_animal_transitions()