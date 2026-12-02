from app import db
from datetime import datetime

class Cliente(db.Model):
    __tablename__ = 'clientes'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    telefone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    endereco = db.Column(db.String(200))
    data_cadastro = db.Column(db.DateTime, default=datetime.now)
    
    equipamentos = db.relationship('Equipamento', backref='cliente', lazy=True, cascade='all, delete-orphan')
    ordens = db.relationship('OrdemServico', backref='cliente', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Cliente {self.nome}>'

class Equipamento(db.Model):
    __tablename__ = 'equipamentos'
    
    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)  # Ex: Notebook, Celular, TV
    marca = db.Column(db.String(50))
    modelo = db.Column(db.String(50))
    numero_serie = db.Column(db.String(50))
    observacoes = db.Column(db.Text)
    
    ordens = db.relationship('OrdemServico', backref='equipamento', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Equipamento {self.tipo} - {self.marca}>'

class OrdemServico(db.Model):
    __tablename__ = 'ordens_servico'
    
    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    equipamento_id = db.Column(db.Integer, db.ForeignKey('equipamentos.id'), nullable=False)
    data_abertura = db.Column(db.DateTime, default=datetime.now)
    defeito_relatado = db.Column(db.Text, nullable=False)
    diagnostico = db.Column(db.Text)
    status = db.Column(db.String(30), default='aberto')
    data_conclusao = db.Column(db.DateTime)
    valor = db.Column(db.Float, default=0.0)
    observacoes = db.Column(db.Text)
    
    def __repr__(self):
        return f'<OrdemServico {self.id} - {self.status}>'