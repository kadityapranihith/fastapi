from pydantic import BaseModel
class ProductDTO(BaseModel):
    id: int
    title: str
    price: float=0
    count: int=0