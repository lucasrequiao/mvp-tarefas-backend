from datetime import date, datetime
from model.tarefa import Tarefa 
from pydantic import BaseModel, field_validator
from typing import Optional, Literal, List

class TarefaCreateSchema(BaseModel):
    """ Define como uma tarefa será representada na criação
    """
    titulo: str
    descricao: Optional[str] = None
    prazo: Optional[date] = None
    prioridade: Literal["baixa", "media", "alta"] = "media"

    @field_validator("prazo", mode="before")
    def vazio_ou_null_string_vira_none(cls, v):
        # trata "", "null", None
        if v is None:
            return None
        if isinstance(v, str) and v.strip().lower() in ("", "null"):
            return None
        return v

class TarefaUpdateSchema(BaseModel):
    """ Define como uma tarefa será representada na atualização
    """
    titulo: Optional[str] = None
    descricao: Optional[str] = None
    prazo: Optional[date] = None
    prioridade: Optional[Literal["baixa", "media", "alta"]] = None
    status: Optional[Literal["pendente", "concluida"]] = None

    @field_validator("prazo", mode="before")
    def vazio_ou_null_string_vira_none(cls, v):
        # trata "", "null", None
        if v is None:
            return None
        if isinstance(v, str) and v.strip().lower() in ("", "null"):
            return None
        return v

class TarefaResponseSchema(BaseModel):
    """ Define como uma tarefa será representada na resposta
    """
    id: int
    titulo: str
    descricao: Optional[str]
    prazo: Optional[date]
    prioridade: str
    status: str
    data_criacao: datetime
    data_atualizacao: datetime

class TarefaBuscaSchema(BaseModel):
    """ Define como uma tarefa será representada na busca. Só é necessário o ID
    """
    id: int 

class TarefaListaSchema(BaseModel):
    """ Define como uma lista de tarefas será representada na resposta
    """
    tarefas: List[TarefaResponseSchema]

class TarefaDeletadaSchema(BaseModel):
    """ Define como uma tarefa será representada quando for deletada
    """
    message: str
    id: int
    titulo: str

def mostra_tarefa(tarefa: Tarefa):
    """ Define como uma tarefa será representada na resposta de acordo com TarefaResponseSchema
    """
    return {
        "id": tarefa.id,
        "titulo": tarefa.titulo,
        "descricao": tarefa.descricao,
        "prazo": tarefa.prazo,
        "prioridade": tarefa.prioridade,
        "status": tarefa.status_automatico,
        "data_criacao": tarefa.data_criacao,
        "data_atualizacao": tarefa.data_atualizacao
    }

def mostra_tarefas(tarefas: List[Tarefa]):
    """ Define como uma lista de tarefas será representada na resposta de acordo com TarefaListaSchema
    """
    tarefas_list = []
    for tarefa in tarefas:
        tarefas_list.append({
            "id": tarefa.id,
            "titulo": tarefa.titulo,
            "descricao": tarefa.descricao,
            "prazo": tarefa.prazo,
            "prioridade": tarefa.prioridade,
            "status": tarefa.status_automatico,
            "data_criacao": tarefa.data_criacao,
            "data_atualizacao": tarefa.data_atualizacao
        })
    return {"tarefas": tarefas_list}