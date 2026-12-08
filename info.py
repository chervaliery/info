import base64
import datetime
from flask import Flask, request

HTTP_METHODS = ['GET', 'HEAD', 'POST', 'PUT', 'DELETE', 'CONNECT', 'OPTIONS', 'TRACE', 'PATCH']

app = Flask(__name__)

@app.route('/', defaults={'path': ''}, methods=HTTP_METHODS)
@app.route('/<path:path>', methods=HTTP_METHODS)
def debug(path):
    files = {}
    for fileName in request.files:
        f = request.files[fileName]
        data = base64.b64encode(f.read())
        files[fileName] = {
            "content_type": f.content_type,
            "filename": fileName,
            "data": data
        }
    resp = {
        "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "headers": dict(request.headers),
        "data": request.data,
        "file": files,
        "param": dict(request.args),
        "form": dict(request.form),
        "path": path,
        "methode": request.method,
        "ip": request.remote_addr
    }
    print(resp)
    return "Ok" 

if __name__ == '__main__':
    app.run(host="0.0.0.0", threaded=True)
