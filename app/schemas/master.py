from pydantic import BaseModel, ConfigDict


class MasterCreate(BaseModel):
    """
    Данные, которые мы принимаем при создании мастера.
    """

    name: str
    description: str | None = None


class MasterUpdate(BaseModel):
    """
    Данные для изменения мастера.

    Все поля необязательные, потому что мы можем
    захотеть изменить только имя или только описание.
    """

    name: str | None = None
    description: str | None = None
    is_active: bool | None = None


class MasterResponse(BaseModel):
    """
    Данные, которые API возвращает клиенту.
    """

    id: int
    name: str
    description: str | None
    is_active: bool

    # Позволяет Pydantic создавать эту схему
    # непосредственно из SQLAlchemy-модели.
    model_config = ConfigDict(
        from_attributes=True
    )