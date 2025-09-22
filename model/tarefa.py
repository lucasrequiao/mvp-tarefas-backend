from sqlalchemy import Column, Integer, String, Date, DateTime
from datetime import datetime
from model.base import Base

class Tarefa(Base):
    __tablename__ = "tarefas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(100), nullable=False)
    descricao = Column(String(200), nullable=True)
    prazo = Column(Date, nullable=True)
    prioridade = Column(String(5), nullable=False, default='media', check_constraint='prioridade in ("baixa", "media", "alta")')  # valores permitidos: 'baixa', 'media', 'alta'
    status = Column(String(9), nullable=False, default='pendente', check_constraint='status in ("pendente", "atrasada", "concluida")')  # valores permitidos: 'pendente', 'atrasada', 'concluida'
    data_criacao = Column(DateTime, nullable=False, default=datetime.now)
    data_atualizacao = Column(DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    def __init__(self, titulo: str, descricao: str, prazo: Date, prioridade: str):
        self.titulo = titulo
        self.descricao = descricao
        self.prazo = prazo
        self.prioridade = prioridade 

    @property
    #Retorna o status 'atrasada' se status='pendente', data de prazo for menor que a data atual e prazo não for None, caso contrário permanece o status do banco de dados
    def status_automatico(self) -> str:
        if self.prazo is None:
            return self.status
        if self.prazo < datetime.now().date() and self.status == "pendente":
            return "atrasada"
        
        return self.status