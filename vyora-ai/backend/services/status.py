# VYORA AI - Common Backend Status

from fastapi import APIRouter


def create_status_router(prefix, module_name, experiment_number):

    # Create an API router
    router = APIRouter(
        prefix=prefix,
        tags=[module_name]
    )

    # Check whether the module backend is connected
    @router.get("/status")
    def module_status():

        return {
            "module": module_name,
            "experiment": experiment_number,
            "status": "online",
            "message": f"{module_name} backend is connected."
        }

    return router