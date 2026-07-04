from flask import Flask, render_template, send_from_directory
import json
import os

app=Flask(__name__)

@app.route('/')
def home():
    return 'Hello, test!'

@app.route('/index')
def index():
    return render_template('index.html')

@app.route("/data1")
def data1():
    # Load JSON file
    with open(os.path.join(app.static_folder, "data.json")) as f:
        data = json.load(f)

    # Pass only the "items" list into template
    return render_template("data.html", items=data["items"])

# Route: serve files from public folder
@app.route("/public/<path:folder_name>/<path:filename>")
def public_files(folder_name,filename):
    return send_from_directory(f"public/{folder_name}", filename)

if __name__=='__main__':
    app.run()