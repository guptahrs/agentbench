from pydantic import BaseModel

class BaseModel(BaseModel):
    """."""
    __immutable_fields__ = set()
    
    def __setattr__(self, name, value):
        if name in self.__immutable_fields__ and name in self.__dict__:
            raise AttributeError(f"Cannot modify immutable field '{name}'")