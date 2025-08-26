# src/routes/controller/user.py
from typing import List, Optional
from uuid import UUID
from functools import wraps

from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.security import HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.setup import get_async_session, get_user_db
from src.services.services.user_service import UserService, get_user_service
from src.models import api_schemas
from src.services.services.base_service import (
    ValidationError,
    NotFoundError,
    ConflictError,
    AuthenticationError
)
from src.utils.logging import logger

## test
# from pydantic import BaseModel


# Create router
router = APIRouter(prefix="/users", tags=["users"])
security = HTTPBearer()


# Dependency to get user service
async def get_current_user_service(
    user_db = Depends(get_user_db)
) -> UserService:
    """Get user service instance."""
    logger.info("Creating user service instance")
    return get_user_service(user_db)


# Exception handlers
def handle_service_exceptions(func):
    """Decorator to handle service exceptions and convert to HTTP exceptions."""
    @wraps(func)  # This preserves the original function signature
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except NotFoundError as e:
            logger.warning(f"Resource not found in {func.__name__}: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=str(e)
            )
        except ConflictError as e:
            logger.warning(f"Conflict error in {func.__name__}: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=str(e)
            )
        except ValidationError as e:
            logger.warning(f"Validation error in {func.__name__}: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=str(e)
            )
        except AuthenticationError as e:
            logger.warning(f"Authentication error in {func.__name__}: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=str(e)
            )
        except Exception as e:
            logger.error(f"Unexpected error in {func.__name__}: {str(e)}", exc_info=True)
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Internal server error: {str(e)}"
            )
    return wrapper


@router.post(
    "/register",
    response_model=api_schemas.UserRead,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Create a new user account with username, email, and password."
)
@handle_service_exceptions
async def register_user(
    user_create: api_schemas.UserCreate,
    user_service: UserService = Depends(get_current_user_service)
) -> api_schemas.UserRead:
    """Register a new user."""
    logger.debug(f"Attempting to register new user with username: {user_create.username}")
    
    try:
        user = await user_service.create(user_create)
        logger.debug(f"Successfully registered user: {user.username} (ID: {user.id})")
        return user
    except Exception as e:
        logger.error(f"Failed to register user {user_create.username}: {str(e)}")
        raise


@router.get(
    "/{user_id}",
    response_model=api_schemas.UserRead,
    summary="Get user by ID",
    description="Retrieve user information by user ID."
)
@handle_service_exceptions
async def get_user_by_id(
    user_id: UUID,
    user_service: UserService = Depends(get_current_user_service)
) -> api_schemas.UserRead:
    """Get user by ID."""
    logger.debug(f"Retrieving user by ID: {user_id}")
    
    user = await user_service.get_by_id(user_id)
    if not user:
        logger.warning(f"User not found with ID: {user_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    logger.debug(f"Successfully retrieved user: {user.username} (ID: {user_id})")
    return user


@router.get(
    "/username/{username}",
    response_model=api_schemas.UserRead,
    summary="Get user by username",
    description="Retrieve user information by username."
)
@handle_service_exceptions
async def get_user_by_username(
    username: str,
    user_service: UserService = Depends(get_current_user_service)
) -> api_schemas.UserRead:
    """Get user by username."""
    logger.debug(f"Retrieving user by username: {username}")
    
    user = await user_service.get_by_username(username)
    if not user:
        logger.warning(f"User not found with username: {username}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with username '{username}' not found"
        )
    
    logger.debug(f"Successfully retrieved user by username: {username} (ID: {user.id})")
    return user


@router.get(
    "/email/{email}",
    response_model=api_schemas.UserRead,
    summary="Get user by email",
    description="Retrieve user information by email address."
)
@handle_service_exceptions
async def get_user_by_email(
    email: str,
    user_service: UserService = Depends(get_current_user_service)
) -> api_schemas.UserRead:
    """Get user by email."""
    logger.debug(f"Retrieving user by email: {email}")
    
    user = await user_service.get_by_email(email)
    if not user:
        logger.warning(f"User not found with email: {email}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with email '{email}' not found"
        )
    
    logger.debug(f"Successfully retrieved user by email: {email} (ID: {user.id})")
    return user


@router.patch(
    "/{user_id}",
    response_model=api_schemas.UserRead,
    summary="Update user",
    description="Update user information. Admin users can update additional fields."
)
@handle_service_exceptions
async def update_user(
    user_id: UUID,
    user_update: api_schemas.UserUpdate,
    is_admin: bool = Query(False, description="Whether the requester is an admin"),
    user_service: UserService = Depends(get_current_user_service)
) -> api_schemas.UserRead:
    """Update user information."""
    logger.debug(f"Updating user {user_id}, admin privileges: {is_admin}")
    
    try:
        updated_user = await user_service.update(user_id, user_update, is_admin=is_admin)
        logger.debug(f"Successfully updated user: {updated_user.username} (ID: {user_id})")
        return updated_user
    except Exception as e:
        logger.error(f"Failed to update user {user_id}: {str(e)}")
        raise


@router.patch(
    "/{user_id}/password",
    response_model=api_schemas.UserPasswordUpdate,
    summary="Update user password",
    description="Update user password with current password verification."
)
@handle_service_exceptions
async def update_user_password(
    user_id: UUID,
    current_password: str = Query(..., description="Current password"),
    new_password: str = Query(..., min_length=8, description="New password"),
    user_service: UserService = Depends(get_current_user_service)
) -> api_schemas.UserPasswordUpdate:
    """Update user password."""
    logger.debug(f"Password update attempt for user: {user_id}")
    
    try:
        result = await user_service.update_password(user_id, current_password, new_password)
        logger.debug(f"Successfully updated password for user: {user_id}")
        return result
    except AuthenticationError as e:
        logger.warning(f"Invalid current password provided for user {user_id}")
        raise
    except Exception as e:
        logger.error(f"Failed to update password for user {user_id}: {str(e)}")
        raise


@router.post(
    "/authenticate",
    response_model=api_schemas.UserRead,
    summary="Authenticate user",
    description="Authenticate user with username/email and password."
)
@handle_service_exceptions
async def authenticate_user(
    username: str = Query(..., description="Username or email"),
    password: str = Query(..., description="Password"),
    user_service: UserService = Depends(get_current_user_service)
) -> api_schemas.UserRead:
    """Authenticate user."""
    logger.debug(f"Authentication attempt for user: {username}")
    
    user = await user_service.authenticate_user(username, password)
    if not user:
        logger.warning(f"Failed authentication attempt for: {username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials or inactive account"
        )
    
    logger.debug(f"Successful authentication for user: {username} (ID: {user.id})")
    return user


@router.patch(
    "/{user_id}/verify",
    response_model=api_schemas.UserRead,
    summary="Verify user email",
    description="Mark user's email as verified."
)
@handle_service_exceptions
async def verify_user(
    user_id: UUID,
    user_service: UserService = Depends(get_current_user_service)
) -> api_schemas.UserRead:
    """Verify user email."""
    logger.debug(f"Verifying email for user: {user_id}")
    
    try:
        verified_user = await user_service.verify_user(user_id)
        logger.debug(f"Successfully verified email for user: {verified_user.username} (ID: {user_id})")
        return verified_user
    except Exception as e:
        logger.error(f"Failed to verify user {user_id}: {str(e)}")
        raise


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete user",
    description="Delete a user account."
)
@handle_service_exceptions
async def delete_user(
    user_id: UUID,
    user_service: UserService = Depends(get_current_user_service)
) -> None:
    """Delete user."""
    logger.debug(f"Attempting to delete user: {user_id}")
    
    success = await user_service.delete(user_id)
    if not success:
        logger.warning(f"Attempted to delete non-existent user: {user_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    logger.debug(f"Successfully deleted user: {user_id}")


@router.get(
    "/{user_id}/exists",
    response_model=dict,
    summary="Check if user exists",
    description="Check if a user exists by ID."
)
@handle_service_exceptions
async def check_user_exists(
    user_id: UUID,
    user_service: UserService = Depends(get_current_user_service)
) -> dict:
    """Check if user exists."""
    logger.debug(f"Checking if user exists: {user_id}")
    
    exists = await user_service.user_exists(user_id)
    logger.debug(f"User existence check for {user_id}: {exists}")
    
    return {"exists": exists, "user_id": str(user_id)}


@router.get(
    "/username/{username}/available",
    response_model=dict,
    summary="Check username availability",
    description="Check if a username is available for registration."
)
@handle_service_exceptions
async def check_username_available(
    username: str,
    user_service: UserService = Depends(get_current_user_service)
) -> dict:
    """Check if username is available."""
    logger.debug(f"Checking username availability: {username}")
    
    available = await user_service.is_username_available(username)
    logger.debug(f"Username availability check for '{username}': {available}")
    
    return {"available": available, "username": username}


@router.get(
    "/email/{email}/available",
    response_model=dict,
    summary="Check email availability",
    description="Check if an email is available for registration."
)
@handle_service_exceptions
async def check_email_available(
    email: str,
    user_service: UserService = Depends(get_current_user_service)
) -> dict:
    """Check if email is available."""
    logger.debug(f"Checking email availability: {email}")
    
    available = await user_service.is_email_available(email)
    logger.debug(f"Email availability check for '{email}': {available}")
    
    return {"available": available, "email": email}

