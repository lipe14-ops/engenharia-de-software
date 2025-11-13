from apiflask import APIFlask
from src.routes.animal import animal_blueprint
from src.routes.registro import registro_blueprint
from src.routes.viadeacesso import viadeacesso_blueprint

app = APIFlask(__name__)

app.register_blueprint(animal_blueprint, url_prefix="/animal")
app.register_blueprint(registro_blueprint, url_prefix="/registro")
app.register_blueprint(viadeacesso_blueprint, url_prefix="/viadeacesso")

if __name__ == "__main__":
    app.run(debug=True)
