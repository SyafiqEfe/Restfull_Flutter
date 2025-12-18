from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, Mahasiswa
import os

app = Flask(__name__)
CORS(app)

# Konfigurasi database SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mahasiswa.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Membuat tabel database
with app.app_context():
    db.create_all()

# Routes untuk CRUD Mahasiswa

@app.route('/mahasiswa', methods=['GET'])
def get_mahasiswa():
    mahasiswa = Mahasiswa.query.all()
    return jsonify([m.to_dict() for m in mahasiswa])

@app.route('/mahasiswa/<int:id>', methods=['GET'])
def get_mahasiswa_by_id(id):
    mahasiswa = Mahasiswa.query.get_or_404(id)
    return jsonify(mahasiswa.to_dict())

@app.route('/mahasiswa', methods=['POST'])
def create_mahasiswa():
    data = request.get_json()
    if not data or not all(k in data for k in ('nama', 'nim', 'jurusan', 'email')):
        return jsonify({'error': 'Data tidak lengkap'}), 400
    
    mahasiswa = Mahasiswa(
        nama=data['nama'],
        nim=data['nim'],
        jurusan=data['jurusan'],
        email=data['email']
    )
    db.session.add(mahasiswa)
    db.session.commit()
    return jsonify(mahasiswa.to_dict()), 201

@app.route('/mahasiswa/<int:id>', methods=['PUT'])
def update_mahasiswa(id):
    mahasiswa = Mahasiswa.query.get_or_404(id)
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Data tidak diberikan'}), 400
    
    mahasiswa.nama = data.get('nama', mahasiswa.nama)
    mahasiswa.nim = data.get('nim', mahasiswa.nim)
    mahasiswa.jurusan = data.get('jurusan', mahasiswa.jurusan)
    mahasiswa.email = data.get('email', mahasiswa.email)
    
    db.session.commit()
    return jsonify(mahasiswa.to_dict())

@app.route('/mahasiswa/<int:id>', methods=['DELETE'])
def delete_mahasiswa(id):
    mahasiswa = Mahasiswa.query.get_or_404(id)
    db.session.delete(mahasiswa)
    db.session.commit()
    return jsonify({'message': 'Mahasiswa berhasil dihapus'})

if __name__ == '__main__':
    app.run(debug=True)