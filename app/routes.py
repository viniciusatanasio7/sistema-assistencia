from flask import render_template, request, redirect, url_for, flash
from app import app, db
from app.models import Cliente, Equipamento, OrdemServico
from datetime import datetime

@app.route('/bem-vindo')
def bem_vindo():
    return render_template('bem_vindo.html')

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    total_clientes = Cliente.query.count()
    total_equipamentos = Equipamento.query.count()
    total_ordens = OrdemServico.query.count()
    ordens_abertas = OrdemServico.query.filter_by(status='aberto').count()
    ordens_em_andamento = OrdemServico.query.filter_by(status='em_andamento').count()
    ordens_concluidas = OrdemServico.query.filter(OrdemServico.status.in_(['concluido', 'entregue'])).count()
    
    return render_template('dashboard.html',
                         total_clientes=total_clientes,
                         total_equipamentos=total_equipamentos,
                         total_ordens=total_ordens,
                         ordens_abertas=ordens_abertas,
                         ordens_em_andamento=ordens_em_andamento,
                         ordens_concluidas=ordens_concluidas)

@app.route('/clientes')
def listar_clientes():
    busca = request.args.get('busca', '').strip()
    query = Cliente.query
    if busca:
        query = query.filter(Cliente.nome.ilike(f'%{busca}%'))
    clientes = query.order_by(Cliente.nome).all()
    return render_template('clientes/listar.html', clientes=clientes, busca=busca)

@app.route('/clientes/novo', methods=['GET', 'POST'])
def novo_cliente():
    if request.method == 'POST':
        cliente = Cliente(
            nome=request.form['nome'],
            telefone=request.form.get('telefone'),
            email=request.form.get('email'),
            endereco=request.form.get('endereco')
        )
        db.session.add(cliente)
        db.session.commit()
        flash('Cliente cadastrado com sucesso!', 'sucesso')
        return redirect(url_for('listar_clientes'))
    return render_template('clientes/formulario.html', cliente=None)

@app.route('/clientes/<int:id>')
def detalhe_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    return render_template('clientes/detalhe.html', cliente=cliente)

@app.route('/clientes/<int:id>/editar', methods=['GET', 'POST'])
def editar_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    if request.method == 'POST':
        cliente.nome = request.form['nome']
        cliente.telefone = request.form.get('telefone')
        cliente.email = request.form.get('email')
        cliente.endereco = request.form.get('endereco')
        db.session.commit()
        flash('Cliente atualizado com sucesso!', 'sucesso')
        return redirect(url_for('detalhe_cliente', id=id))
    return render_template('clientes/formulario.html', cliente=cliente)

@app.route('/clientes/<int:id>/excluir', methods=['POST'])
def excluir_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    flash('Cliente excluído com sucesso!', 'sucesso')
    return redirect(url_for('listar_clientes'))

@app.route('/equipamentos')
def listar_equipamentos():
    busca = request.args.get('busca', '').strip()
    tipo_filtro = request.args.get('tipo', '').strip()

    query = Equipamento.query.join(Cliente)
    if busca:
        query = query.filter(Cliente.nome.ilike(f'%{busca}%'))
    if tipo_filtro:
        query = query.filter(Equipamento.tipo.ilike(f'%{tipo_filtro}%'))

    equipamentos = query.order_by(Cliente.nome).all()

    tipos = db.session.query(Equipamento.tipo).distinct().order_by(Equipamento.tipo).all()
    tipos = [t[0] for t in tipos if t[0]]

    return render_template(
        'equipamentos/listar.html',
        equipamentos=equipamentos,
        busca=busca,
        tipo_filtro=tipo_filtro,
        tipos=tipos
    )

@app.route('/equipamentos/novo', methods=['GET', 'POST'])
def novo_equipamento():
    clientes = Cliente.query.order_by(Cliente.nome).all()
    if request.method == 'POST':
        equipamento = Equipamento(
            cliente_id=request.form['cliente_id'],
            tipo=request.form['tipo'],
            marca=request.form.get('marca'),
            modelo=request.form.get('modelo'),
            numero_serie=request.form.get('numero_serie'),
            observacoes=request.form.get('observacoes')
        )
        db.session.add(equipamento)
        db.session.commit()
        flash('Equipamento cadastrado com sucesso!', 'sucesso')
        return redirect(url_for('listar_equipamentos'))
    return render_template('equipamentos/formulario.html', equipamento=None, clientes=clientes)

@app.route('/equipamentos/<int:id>/editar', methods=['GET', 'POST'])
def editar_equipamento(id):
    equipamento = Equipamento.query.get_or_404(id)
    clientes = Cliente.query.order_by(Cliente.nome).all()
    if request.method == 'POST':
        equipamento.cliente_id = request.form['cliente_id']
        equipamento.tipo = request.form['tipo']
        equipamento.marca = request.form.get('marca')
        equipamento.modelo = request.form.get('modelo')
        equipamento.numero_serie = request.form.get('numero_serie')
        equipamento.observacoes = request.form.get('observacoes')
        db.session.commit()
        flash('Equipamento atualizado com sucesso!', 'sucesso')
        return redirect(url_for('listar_equipamentos'))
    return render_template('equipamentos/formulario.html', equipamento=equipamento, clientes=clientes)

@app.route('/equipamentos/<int:id>/excluir', methods=['POST'])
def excluir_equipamento(id):
    equipamento = Equipamento.query.get_or_404(id)
    db.session.delete(equipamento)
    db.session.commit()
    flash('Equipamento excluído com sucesso!', 'sucesso')
    return redirect(url_for('listar_equipamentos'))

@app.route('/ordens')
def listar_ordens():
    status_filtro = request.args.get('status', '')
    busca = request.args.get('busca', '').strip()

    query = OrdemServico.query.join(Cliente)
    if status_filtro:
        query = query.filter(OrdemServico.status == status_filtro)
    if busca:
        query = query.filter(Cliente.nome.ilike(f'%{busca}%'))

    ordens = query.order_by(OrdemServico.data_abertura.desc()).all()
    return render_template(
        'ordens/listar.html',
        ordens=ordens,
        status_filtro=status_filtro,
        busca=busca
    )

@app.route('/ordens/nova', methods=['GET', 'POST'])
def nova_ordem():
    equipamentos = Equipamento.query.join(Cliente).order_by(Cliente.nome).all()
    if request.method == 'POST':
        equipamento = Equipamento.query.get(request.form['equipamento_id'])
        ordem = OrdemServico(
            cliente_id=equipamento.cliente_id,
            equipamento_id=equipamento.id,
            defeito_relatado=request.form['defeito_relatado'],
            status='aberto'
        )
        db.session.add(ordem)
        db.session.commit()
        flash('Ordem de serviço aberta com sucesso!', 'sucesso')
        return redirect(url_for('detalhe_ordem', id=ordem.id))
    return render_template('ordens/formulario.html', ordem=None, equipamentos=equipamentos)

@app.route('/ordens/<int:id>')
def detalhe_ordem(id):
    ordem = OrdemServico.query.get_or_404(id)
    return render_template('ordens/detalhe.html', ordem=ordem)

@app.route('/ordens/<int:id>/atualizar', methods=['POST'])
def atualizar_ordem(id):
    ordem = OrdemServico.query.get_or_404(id)
    ordem.diagnostico = request.form.get('diagnostico')
    ordem.status = request.form.get('status')
    ordem.valor = float(request.form.get('valor') or 0)
    ordem.observacoes = request.form.get('observacoes')
    
    if ordem.status in ['concluido', 'entregue'] and not ordem.data_conclusao:
        ordem.data_conclusao = datetime.now()
    elif ordem.status not in ['concluido', 'entregue']:
        ordem.data_conclusao = None
    
    db.session.commit()
    flash('Ordem de serviço atualizada com sucesso!', 'sucesso')
    return redirect(url_for('detalhe_ordem', id=id))

@app.route('/ordens/<int:id>/excluir', methods=['POST'])
def excluir_ordem(id):
    ordem = OrdemServico.query.get_or_404(id)
    db.session.delete(ordem)
    db.session.commit()
    flash('Ordem de serviço excluída com sucesso!', 'sucesso')
    return redirect(url_for('listar_ordens'))