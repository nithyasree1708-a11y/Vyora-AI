from backend.services.status import create_status_router

router = create_status_router(
    "/api/fraud",
    "Fraud Shield",
    3
)