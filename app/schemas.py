from datetime import datetime

from pydantic import BaseModel, Field, field_validator

class ChatBase(BaseModel):
    title: str = Field(min_length=1, max_length=200)

    @field_validator("title")
    @classmethod
    def normalize_title(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("title must not be empty")
        if not (1 <= len(value) <= 200):
            raise ValueError("title length must be between 1 and 200 characters")
        return value


class ChatCreate(ChatBase):
    pass


class Chat(ChatBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class MessageBase(BaseModel):
    text: str = Field(min_length=1, max_length=5000)

    @field_validator("text")
    @classmethod
    def normalize_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("text must not be empty")
        if not (1 <= len(value) <= 5000):
            raise ValueError("text length must be between 1 and 5000 characters")
        return value


class MessageCreate(MessageBase):
    pass


class Message(MessageBase):
    id: int
    chat_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class ChatWithMessages(BaseModel):
    chat: Chat
    messages: list[Message]