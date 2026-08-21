from fastapi import FastAPI

from app.routers.master import router as master_router
from app.routers.service import router as service_router


app = FastAPI(
    title="Barbershop CRM API",
)


# Подключаем маршруты мастеров.
#
# Теперь FastAPI знает:
#
# POST   /masters/
# GET    /masters/
# GET    /masters/{master_id}
# PATCH  /masters/{master_id}
# DELETE /masters/{master_id}
app.include_router(master_router)
app.include_router(service_router)