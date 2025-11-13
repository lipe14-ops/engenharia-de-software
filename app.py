from apiflask import APIFlask

app = APIFlask(__name__)

@app.get("/")
def main_page():
    return ""

if __name__ == "__main__":
    app.run(debug=True)
