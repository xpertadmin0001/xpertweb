from flask import Flask, render_template

app=Flask(__name__)

@app.route('/')
def home():
    return 'Hello, test!'

@app.route('/index')
def index():
    return render_template('index.html')

@app.route("/data1")
def data1():
    # Example data to pass
    items = [
        {"id": 1, "name": "Apple", "value": 100},
        {"id": 2, "name": "Banana", "value": 200},
        {"id": 3, "name": "Cherry", "value": 300}
    ]
    return render_template("data.html", items=items)

if __name__=='__main__':
    app.run()