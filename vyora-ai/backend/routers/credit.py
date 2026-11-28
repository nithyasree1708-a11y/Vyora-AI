from backend.services.status import create_status_router

router = create_status_router(
    "/api/credit",
    "Credit Score AI",
    2
)