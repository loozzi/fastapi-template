# src/services/base_service.py

from abc import ABC, abstractmethod
from typing import TypeVar, Generic, Optional, List, Dict, Any
from uuid import UUID

T = TypeVar('T')
CreateT = TypeVar('CreateT')
UpdateT = TypeVar('UpdateT')
IdT = TypeVar('IdT')


class BaseReadOnlyService(Generic[T, CreateT, IdT], ABC):
    """Base service for read-only operations."""
    
    @abstractmethod
    async def get_by_id(self, id: IdT) -> Optional[T]:
        pass
    
    @abstractmethod
    async def create(self, create_data: CreateT) -> T:
        pass
    
    @abstractmethod
    async def delete(self, id: IdT) -> bool:
        pass

class BaseService(BaseReadOnlyService[T, CreateT, IdT], Generic[T, CreateT, UpdateT, IdT]):
    """Full service with update capability."""
    
    @abstractmethod
    async def update(self, id: IdT, update_data: UpdateT) -> T:
        pass

class ServiceException(Exception):
    """Base exception for service layer."""
    pass


class ValidationError(ServiceException):
    """Raised when validation fails."""
    pass


class NotFoundError(ServiceException):
    """Raised when entity is not found."""
    pass


class ConflictError(ServiceException):
    """Raised when there's a conflict (e.g., duplicate email)."""
    pass


class AuthenticationError(ServiceException):
    """Raised when authentication fails."""
    pass


class AuthorizationError(ServiceException):
    """Raised when user doesn't have permission."""
    pass