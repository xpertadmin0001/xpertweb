from flask import Flask, render_template, send_from_directory
import json
import os
# from supabase import create_client, Client # type: ignore
# from dotenv import load_dotenv # type: ignore

# load_dotenv()

app=Flask(__name__)

# supabase: Client = create_client(
#     os.environ.get("SUPABASE_URL"),
#     os.environ.get("SUPABASE_KEY")
# )

@app.route('/')
def index():
    try:
        supabase = '' #not for testing
        response = supabase.table('todos').select("*").execute()
        todos = response.data
        print(todos)

        html = '<h1>Todos</h1><ul>'
        for todo in todos:
            html += f'<li>{todo["name"]}</li>'
        html += '</ul>'
    except:
        html = 'hello, test in index /'

    return html

@app.route('/index')
def index1():
    return render_template('index.html')

@app.route("/data1")
def data1():
    # Load JSON file
    with open(os.path.join(app.static_folder, "data_json/data.json")) as f:
        data = json.load(f)

    # Pass only the "items" list into template
    return render_template("data.html", items=data["items"])

# Route: serve files from public folder
@app.route("/public/<path:folder_name>/<path:filename>")
# example : /public/file_public/test.txt
def public_files(folder_name,filename):
    if folder_name == 'contests':
        return '403 Forbidden'
    return send_from_directory(f"static/{folder_name}", filename)

# @app.route("/api/add/account")
# def add_account():
#     data = {
#         'username':'halo',
#         'password':'1234567890',
#         'email':'hello@gmail.com'
#     }
#     response = (
#         supabase.table("account")
#         .insert(data)
#         .execute()
#     )
#     print(response)

if __name__=='__main__':
    app.run()