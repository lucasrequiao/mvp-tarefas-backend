from pydantic import BaseModel

class ErrorSchema(BaseModel):
    """ Define como uma mensagem de erro será representada em caso de erro
    """
    message: str