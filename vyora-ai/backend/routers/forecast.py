from backend.services.status import create_status_router

router = create_status_router(
    "/api/forecast",
    "FutureCast AI",
    5
)