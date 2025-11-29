from fastapi.responses import JSONResponse
from fastapi import status

def response_success(data=None, message="ok"):
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            "success": True,
            "message": message,
            "data": data,
        }
    )

def response_error(message="error", code=400):
    return JSONResponse(
        status_code=code,
        content={
            "success": False,
            "message": message,
            "data": None
        }
    )
