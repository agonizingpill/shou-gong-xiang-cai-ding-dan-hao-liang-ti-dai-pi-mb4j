from typing import Annotated

from pydantic import BaseModel, ConfigDict, FiniteFloat, StringConstraints


class RecordWeighing(BaseModel):
    model_config = ConfigDict(extra="forbid")
    code: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
    order_ref: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
    dry_g: FiniteFloat
