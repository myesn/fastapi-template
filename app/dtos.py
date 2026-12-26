import uuid
from datetime import datetime
from typing import TypeVar

from pydantic import BaseModel

from app.models import UserBase

# 弃用，接口需要响应数据时，直接返回数据即可，如无数据则不返回
# # 异常时直接抛出 fastapi.HTTPException，没有异常时返回此类型
# class APIResponse[TData](BaseModel):
#     # success: bool
#     data: TData | None = None
#     # error_message: str | None = None

T = TypeVar("T")


class UserOut(UserBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime | None


class UserCreate(UserBase):
    pass


# PATCH 语义：所有字段均为可选，只更新传入的字段
# 不继承 UserBase 以避免 SQLModel 的 sa_type 配置混入请求体解析
class UserUpdate(BaseModel):
    name: str | None = None
    extra: dict | None = None
