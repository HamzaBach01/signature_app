from flask import Flask, render_template, request, send_file
import os
from crypto_utils import sign_file, verify_file

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
SIGNATURE_FOLDER = 'signatures'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sign', methods=['POST'])
def sign():
    file = request.files['document']
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    signature = sign_file(file_path)

    sig_path = os.path.join(SIGNATURE_FOLDER, file.filename + '.sig')
    with open(sig_path, 'w') as f:
        f.write(signature)

    return send_file(sig_path, as_attachment=True)

@app.route('/verify', methods=['GET', 'POST'])
def verify():
    if request.method == 'POST':
        file = request.files['document']
        sig_file = request.files['signature']

        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        file.save(file_path)

        # Lire directement la signature comme texte
        signature = sig_file.read().decode('utf-8')

        result = verify_file(file_path, signature)
        return f"Résultat : {'✅ Document valide' if result else '❌ Document modifié'}"

    return render_template('verify.html')

if __name__ == '__main__':
    app.run()
