class ApiError(Exception):
    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(message)

def api_error_to_text(error: ApiError) -> str:
    return f"Error {error.status_code}: {error.message}"