from flask import redirect
from model import Session
from model.tarefa import Tarefa
from schemas.tarefa import TarefaCreateSchema, TarefaResponseSchema, mostra_tarefa, TarefaListaSchema, TarefaBuscaSchema, mostra_tarefas, TarefaUpdateSchema, TarefaDeletadaSchema
from schemas.error import ErrorSchema
from flask_openapi3 import OpenAPI, Info, Tag
from flask_cors import CORS

info = Info(title="Tarefas API", version="1.0.0")
app = OpenAPI(__name__, info=info)
tag = Tag(name="Tarefas", description="API para gerenciamento de tarefas")
CORS(app)

home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc")
tarefa_tag = Tag(name="Tarefa", description="Adicionar, listar, atualizar e deletar tarefas")

@app.get('/', tags=[home_tag])
def home():
    return redirect('/openapi')

@app.post('/add_tarefa', tags=[tarefa_tag], responses={"200": TarefaResponseSchema, "400": ErrorSchema})
def add_tarefa(form: TarefaCreateSchema):
   
    tarefa = Tarefa(
        titulo = form.titulo,
        descricao = form.descricao,
        prazo = form.prazo,
        prioridade = form.prioridade,
    )
    try:
        session = Session()
        session.add(tarefa)
        session.commit()
        return mostra_tarefa(tarefa), 200
    except Exception as e:
        error_message = "Erro ao adicionar tarefa"
        print(str(e))
        return {"message": error_message}, 400

@app.get('/tarefas', tags=[tarefa_tag], responses={"200": TarefaListaSchema, "400": ErrorSchema})
def lista_tarefas():
    session = Session()
    tarefas = session.query(Tarefa).all()
    if not tarefas:
        return {"tarefas": []}, 200
    else:
        return mostra_tarefas(tarefas), 200

@app.get('/tarefa', tags=[tarefa_tag], responses={"200": TarefaListaSchema, "404": ErrorSchema})
def lista_tarefa_id(query: TarefaBuscaSchema):
    session = Session()
    tarefa = session.query(Tarefa).filter(Tarefa.id==query.id).first()
    if not tarefa:
        error_message = "Tarefa não encontrada"
        return {"message": error_message}, 404
    else:
        return mostra_tarefa(tarefa), 200

@app.patch('/tarefa', tags=[tarefa_tag], responses={"200": TarefaResponseSchema, "404": ErrorSchema, "400": ErrorSchema})
def atualizar_tarefa(body: TarefaUpdateSchema, query: TarefaBuscaSchema):
    try:
        session = Session()
        tarefa = session.query(Tarefa).filter(Tarefa.id == query.id).first()
        if not tarefa:
            error_message = "Tarefa não encontrada"
            return {"message": error_message}, 404

        # Atualiza apenas os campos fornecidos
        data = body.model_dump(exclude_unset=True)
        for key, value in data.items():
            setattr(tarefa, key, value)
        
        session.commit()
        session.refresh(tarefa)
        return mostra_tarefa(tarefa), 200
    except Exception as e:
        error_message = "Erro ao atualizar tarefa"
        print(str(e))
        return {"message": error_message}, 400


@app.delete('/del_tarefa', tags=[tarefa_tag], responses={"200": TarefaDeletadaSchema, "404": ErrorSchema})
def deletar_tarefa(query: TarefaBuscaSchema):
    session = Session()
    tarefa = session.query(Tarefa).filter(Tarefa.id==query.id).first()
    if not tarefa:
        error_message = "Tarefa não encontrada"
        return {"message": error_message}, 404
    
    titulo_tarefa = tarefa.titulo
    session.delete(tarefa)
    session.commit()
    return {"message": "Tarefa deletada com sucesso", "id": query.id, "titulo": titulo_tarefa}, 200


