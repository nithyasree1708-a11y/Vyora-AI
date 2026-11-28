from backend.services.status import create_status_router

router = create_status_router(
    "/api/finance",
    "Finance Analyzer",
    4
)