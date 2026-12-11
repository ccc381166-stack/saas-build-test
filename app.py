import os
import socket

from flask import Flask, jsonify, request


app = Flask(__name__)
VERSION = os.getenv('APP_VERSION', 'dev')

@app.get('/')
def index():
    return jsonify(message='hello saas', version=VERSION)

@app.get('/healthz')
def healthz():
    return 'okokokok12345678901234567890123'


def pod_identity():
    return {
        'servedBy': 'app.py',
        'version': VERSION,
        'unit': os.getenv('UNIT_ID'),
        'pod': os.getenv('POD_NAME') or socket.gethostname(),
        'requestId': request.headers.get('X-Request-ID', ''),
    }


def release_response(body, status=200):
    response = jsonify(body)
    response.status_code = status
    response.headers['Cache-Control'] = 'no-store'
    return response


@app.get('/whoami')
def whoami():
    identity = pod_identity()
    if not identity['unit']:
        return release_response({'error': 'deployment unit is not configured'}, 503)
    return release_response(identity)
