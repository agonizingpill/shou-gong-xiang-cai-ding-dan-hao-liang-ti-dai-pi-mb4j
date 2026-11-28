from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints

class Allocate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    code: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
    sheet: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
    lots: list | dict


class CloseWeighing(BaseModel):
    model_config = ConfigDict(extra="forbid")
    code: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
    issued_g: int | None = None
