from pydantic import BaseModel
from typing import Any, TypeVar
from pydantic.version import VERSION as PYDANTIC_VERSION

PYDANTIC_V2 = PYDANTIC_VERSION.startswith("2.")
SCHEMA = TypeVar("SCHEMA", bound=BaseModel)

if PYDANTIC_V2:  # pragma: no cover
    def model_dump_v2(model: BaseModel, *args, **kwargs) -> dict[str, Any]:
        return model.model_dump(*args, **kwargs)  # type: ignore

    def model_validate_v2(schema: type[SCHEMA], obj: Any, *args, **kwargs) -> SCHEMA:
        return schema.model_validate(obj, *args, **kwargs)  # type: ignore

    model_dump = model_dump_v2
    model_validate = model_validate_v2

else:  # pragma: no cover  # type: ignore
    def model_dump_v1(model: BaseModel, *args, **kwargs) -> dict[str, Any]:
        return model.dict(*args, **kwargs)  # type: ignore

    def model_validate_v1(schema: type[SCHEMA], obj: Any, *args, **kwargs) -> SCHEMA:
        return schema.from_orm(obj)  # type: ignore

    model_dump = model_dump_v1
    model_validate = model_validate_v1