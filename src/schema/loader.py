from pydantic import BaseModel, Field, field_validator

class LoadedDocument(BaseModel):
    text: str
    section_title: str | None = None
    page_number:int | None = Field(default=None, ge=0)
    document_id: str = Field(min_length=1)
    file_name: str = Field(min_length=1)
    file_type: str = Field(min_length=1)

    @field_validator("text")
    @classmethod
    def text_must_not_be_blank(cls, value: str)-> str:
        if not value.strip():
            raise ValueError("Text must not be blank.")
        return value


