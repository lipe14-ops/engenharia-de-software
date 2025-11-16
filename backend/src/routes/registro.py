from apiflask import APIBlueprint
from src.controller.registro import RegistroController
from src.service.registro import RegistroService
from src.model.registro import RegistroModel

registro_blueprint = APIBlueprint('registro', __name__)

model = RegistroModel()
service = RegistroService(model)
controller = RegistroController(service)

@registro_blueprint.post('/')
@registro_blueprint.doc(summary='adicionar registro', description='adiciona um novo registro a base de arquivos.')
def add():
    return controller.add()

@registro_blueprint.get('/localization')
@registro_blueprint.doc(summary='mostrar localização', description='mostra a localização mais recente do animal.')
def show_most_recent_track():
    return controller.show_most_recent_track()

@registro_blueprint.get('/summary/<string:day>')
@registro_blueprint.doc(summary='mostrar resumo', description='mostra o resumo da movimentação que ocorreu na fazenda em determinado dia.')
def get_day_summary(day):
    print(day)
    return controller.get_day_summary(day)

@registro_blueprint.get('/check_transition')
@registro_blueprint.doc(summary='mostrar a validade das transições', description='verifica se nenhum animal fugiu de seu sítio.')
def check_animal_transitions():
    return controller.check_animal_transitions()

@registro_blueprint.get('/')
@registro_blueprint.doc(summary='listar registros', description='lista todos os registros cadastrados.')
def read_all():
    return controller.read_all()