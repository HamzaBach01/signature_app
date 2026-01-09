import hashlib

def sign_file(file_path):
    with open(file_path, 'rb') as f:
        data = f.read()
    signature = hashlib.sha256(data).hexdigest()
    return signature

def verify_file(file_path, signature):
    with open(file_path, 'rb') as f:
        data = f.read()
    new_signature = hashlib.sha256(data).hexdigest()
    return new_signature == signature
