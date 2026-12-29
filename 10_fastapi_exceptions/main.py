try:
    from fastapi import FastAPI, HTTPException, Request, status
    from fastapi.exceptions import RequestValidationError
    from fastapi.responses import JSONResponse
except ModuleNotFoundError:
    FastAPI = None


class ItemNotFoundError(Exception):
    def __init__(self, item_id: int):
        self.item_id = item_id
        super().__init__(f"Item {item_id} not found")


ITEMS_DB = {
    1: {"id": 1, "name": "Laptop", "price": 999.0},
    2: {"id": 2, "name": "Keyboard", "price": 75.0},
}


def create_app():
    if FastAPI is None:
        raise RuntimeError(
            "FastAPI is not installed in this environment. "
            "Install it with: pip install fastapi uvicorn"
        )

    app = FastAPI(title="Exception Handling Demo API")

    @app.exception_handler(ItemNotFoundError)
    async def item_not_found_handler(request: Request, exc: ItemNotFoundError):
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={
                "error": "ITEM_NOT_FOUND",
                "message": f"Item with id {exc.item_id} does not exist.",
                "path": str(request.url.path),
            },
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={
                "error": "VALIDATION_ERROR",
                "message": "Request validation failed.",
                "details": exc.errors(),
            },
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "error": "INTERNAL_SERVER_ERROR",
                "message": "An unexpected error occurred. Please try again later.",
            },
        )

    @app.get("/items/{item_id}")
    async def get_item(item_id: int):
        if item_id <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="item_id must be a positive integer.",
                headers={"X-Error": "InvalidItemID"},
            )
        item = ITEMS_DB.get(item_id)
        if item is None:
            raise ItemNotFoundError(item_id)
        return item

    @app.get("/crash-test")
    async def crash_test():
        _ = 1 / 0
        return {"ok": True}

    return app


app = create_app() if FastAPI is not None else None


if __name__ == "__main__":
    print("=== FastAPI Exception Handling Module ===")
    if FastAPI is None:
        print("FastAPI is not currently installed in this virtual environment.")
        print("To run the API server:")
        print("  pip install fastapi uvicorn")
        print("  uvicorn 10_fastapi_exceptions.main:app --reload")
        print("\nEndpoints implemented in this file:")
        print("  GET /items/{item_id} -> HTTPException (400), ItemNotFoundError (404), ValidationError (422)")
        print("  GET /crash-test      -> Global fallback handler (500)")
    else:
        print("FastAPI is installed! Start the server with:")
        print("  uvicorn 10_fastapi_exceptions.main:app --reload")

# Output:
# === FastAPI Exception Handling Module ===
# FastAPI is not currently installed in this virtual environment.
# To run the API server:
#   pip install fastapi uvicorn
#   uvicorn 10_fastapi_exceptions.main:app --reload
#
# Endpoints implemented in this file:
#   GET /items/{item_id} -> HTTPException (400), ItemNotFoundError (404), ValidationError (422)
#   GET /crash-test      -> Global fallback handler (500)
