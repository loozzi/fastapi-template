from pydantic import BaseModel
from typing import Any
from src.models.api_schemas.pydantic_compat import model_dump, model_validate

class CreateUpdateDictModel(BaseModel):
    """Base model that provides safe dictionary conversion for database operations."""
    
    def create_update_dict(self):
        """Create dict for regular user operations, excluding protected fields."""
        return model_dump(
            self,
            exclude_unset=True,
            exclude={
                "id",
                "is_admin", 
                "is_active",
                "is_verified", 
                "created_at",
                "timestamp",
            },
        )

    def create_update_dict_superuser(self):
        """Create dict for admin operations, allowing modification of protected fields."""
        return model_dump(
            self, 
            exclude_unset=True, 
            exclude={
                "id",
                "created_at", 
                "timestamp",
            }
        )
