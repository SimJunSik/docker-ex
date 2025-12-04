from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy',
        'message': 'Backend 서비스가 정상적으로 실행 중입니다!',
        'db_host': os.getenv('DB_HOST', 'not set'),
        'db_name': os.getenv('DB_NAME', 'not set')
    })

@app.route('/api/info', methods=['GET'])
def info():
    return jsonify({
        'service': 'backend',
        'version': '1.0.0',
        'network': 'backend-network'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

