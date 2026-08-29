from __future__ import annotations
import re
from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field

SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
ID_RE = re.compile(r"^[a-z][a-z0-9_.:-]{2,127}$")
Sha256 = Annotated[str, Field(pattern=SHA256_RE.pattern)]
EntityId = Annotated[str, Field(pattern=ID_RE.pattern)]
UnitFloat = Annotated[float, Field(ge=0.0, le=1.0)]

class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", validate_assignment=True)

class FrozenStrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
