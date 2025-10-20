from pydantic import BaseModel, EmailStr, Field


class RawTextInput(BaseModel):
    """
    The expected input JSON payload.
    """
    raw_text: str


class SanitizedUser(BaseModel):
    """
    Pydantic model representing a sanitized user data structure.
    
    This model enforces strict validation rules for user data extracted
    from unstructured text sources.
    """
    user_id: str
    user_name: str
    email: EmailStr
    is_active: bool = False
    user_level: int = Field(..., ge=1)
