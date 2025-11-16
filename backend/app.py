from apiflask import APIFlask
from flask_cors import CORS
from src.routes.animal import animal_blueprint
from src.routes.registro import registro_blueprint
from src.routes.viadeacesso import viadeacesso_blueprint
from dotenv import load_dotenv

load_dotenv(dotenv_path="./config/env/.env")

app = APIFlask(__name__)
CORS(app)

app.config['SPEC_FORMAT'] = 'yaml'
app.config['SYNC_LOCAL_SPEC'] = True
app.config['LOCAL_SPEC_PATH'] = './docs/openapi.yaml'

app.register_blueprint(animal_blueprint, url_prefix="/animal")
app.register_blueprint(registro_blueprint, url_prefix="/registro")
app.register_blueprint(viadeacesso_blueprint, url_prefix="/viadeacesso")

if __name__ == "__main__":
    app.run(debug=True)
