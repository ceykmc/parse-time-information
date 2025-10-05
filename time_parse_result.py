from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator, model_validator


class TimeParseResult(BaseModel):
    time_expression: Optional[str] = Field(
        default=None, description="用户输入中的原始时间描述"
    )
    time_type: Optional[
        Literal["time_point", "time_span", "time_period", "time_delta"]
    ] = Field(default=None, description="时间类型：时间点、时间段、时间周期、时间增量")
    definition: Optional[Literal["accurate", "blur"]] = Field(
        default=None, description="时间的自然语言定义"
    )
    start_time: Optional[str] = Field(
        default=None,
        description="时间段或时间周期的开始时间，格式为YYYY-MM-DD HH:MM:SS",
    )
    end_time: Optional[str] = Field(
        default=None,
        description="时间段或时间周期的结束时间，格式为YYYY-MM-DD HH:MM:SS",
    )

    @field_validator("start_time", "end_time")
    @classmethod
    def validate_datetime(cls, v):
        if v is not None:
            try:
                datetime.strptime(v, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                raise ValueError(f"Invalid datetime format: {v}")
        return v

    @model_validator(mode="after")
    def check_end_after_start(self):
        if self.start_time and self.end_time:
            start = datetime.strptime(self.start_time, "%Y-%m-%d %H:%M:%S")
            end = datetime.strptime(self.end_time, "%Y-%m-%d %H:%M:%S")
            if end <= start:
                raise ValueError("end_time must be after start_time")
        return self
