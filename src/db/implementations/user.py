from typing import Any, Optional, Dict
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from sqlalchemy.exc import SQLAlchemyError
from src.db.adapters.user import UserDatabaseDependency, BaseUserDatabase
from src.db.protocols.common import ID
from src.models import User
from src.utils import logger

class SQLAlchemyUserDatabase(BaseUserDatabase[User, ID]):
    """SQLAlchemy implementation of user database operations."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
        logger.info("SQLAlchemyUserDatabase initialized")
    
    async def get(self, id: ID) -> Optional[User]:
        """Get a single user by id."""
        logger.info(f"Attempting to get user with id: {id}")
        try:
            stmt = select(User).where(User.id == id)
            result = await self.session.execute(stmt)
            user = result.scalar_one_or_none()
            
            if user:
                logger.info(f"User found with id: {id}")
            else:
                logger.info(f"No user found with id: {id}")
            
            return user
        except SQLAlchemyError as e:
            logger.error(f"Database error while getting user with id {id}: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error while getting user with id {id}: {str(e)}")
            raise

    async def get_password(self, id: ID) -> Optional[Dict[str, str]]:
        """Get password hash and salt for a user by id."""
        logger.info(f"Attempting to get password data for user id: {id}")
        try:
            stmt = select(User.password_hash, User.password_salt).where(User.id == id)
            result = await self.session.execute(stmt)
            row = result.first()
            
            if row is None:
                logger.info(f"No password data found for user id: {id}")
                return None
            
            logger.info(f"Password data retrieved for user id: {id}")
            return {
                "password_hash": row.password_hash,
                "password_salt": row.password_salt
            }
        except SQLAlchemyError as e:
            logger.error(f"Database error while getting password for user id {id}: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error while getting password for user id {id}: {str(e)}")
            raise
    
    async def get_by_username(self, username: str) -> Optional[User]:
        """Get a user by username."""
        logger.info(f"Attempting to get user by username: {username}")
        try:
            stmt = select(User).where(User.username == username)
            result = await self.session.execute(stmt)
            user = result.scalar_one_or_none()
            
            if user:
                logger.info(f"User found with username: {username}")
            else:
                logger.info(f"No user found with username: {username}")
            
            return user
        except SQLAlchemyError as e:
            logger.error(f"Database error while getting user by username {username}: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error while getting user by username {username}: {str(e)}")
            raise
    
    async def get_by_email(self, email: str) -> Optional[User]:
        """Get a user by email."""
        logger.info(f"Attempting to get user by email: {email}")
        try:
            stmt = select(User).where(User.email == email)
            result = await self.session.execute(stmt)
            user = result.scalar_one_or_none()
            
            if user:
                logger.info(f"User found with email: {email}")
            else:
                logger.info(f"No user found with email: {email}")
            
            return user
        except SQLAlchemyError as e:
            logger.error(f"Database error while getting user by email {email}: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error while getting user by email {email}: {str(e)}")
            raise
    
    async def create(self, create_dict: dict[str, Any]) -> User:
        """Create a user."""
        username = create_dict.get('username', 'unknown')
        email = create_dict.get('email', 'unknown')
        logger.info(f"Attempting to create user with username: {username}, email: {email}")
        
        try:
            user = User(**create_dict)
            self.session.add(user)
            await self.session.commit()
            await self.session.refresh(user)
            
            logger.info(f"User successfully created with id: {user.id}, username: {user.username}")
            return user
        except SQLAlchemyError as e:
            logger.error(f"Database error while creating user with username {username}: {str(e)}")
            await self.session.rollback()
            raise
        except Exception as e:
            logger.error(f"Unexpected error while creating user with username {username}: {str(e)}")
            await self.session.rollback()
            raise
    
    async def update(self, id: ID, update_dict: dict[str, Any]) -> User:
        """Update a user."""
        logger.info(f"Attempting to update user with id: {id}")
        
        try:
            user = await self.get(id)
            if not user:
                logger.warning(f"Attempted to update non-existent user with id: {id}")
                raise ValueError(f"User with id {id} not found")
            
            # Log what fields are being updated (excluding sensitive data)
            update_fields = [key for key in update_dict.keys() if key not in ['password_hash', 'password_salt']]
            if update_fields:
                logger.info(f"Updating user {id} fields: {', '.join(update_fields)}")
            
            for key, value in update_dict.items():
                setattr(user, key, value)
            
            await self.session.commit()
            await self.session.refresh(user)
            
            logger.info(f"User successfully updated with id: {id}")
            return user
        except ValueError:
            # Re-raise ValueError as is (user not found)
            raise
        except SQLAlchemyError as e:
            logger.error(f"Database error while updating user with id {id}: {str(e)}")
            await self.session.rollback()
            raise
        except Exception as e:
            logger.error(f"Unexpected error while updating user with id {id}: {str(e)}")
            await self.session.rollback()
            raise
    
    async def delete(self, id: ID) -> None:
        """Delete a user."""
        logger.info(f"Attempting to delete user with id: {id}")
        
        try:
            # Check if user exists before deleting
            user = await self.get(id)
            if not user:
                logger.warning(f"Attempted to delete non-existent user with id: {id}")
                return
            
            stmt = delete(User).where(User.id == id)
            result = await self.session.execute(stmt)
            await self.session.commit()
            
            if result.rowcount > 0:
                logger.info(f"User successfully deleted with id: {id}")
            else:
                logger.warning(f"Delete operation completed but no rows affected for user id: {id}")
                
        except SQLAlchemyError as e:
            logger.error(f"Database error while deleting user with id {id}: {str(e)}")
            await self.session.rollback()
            raise
        except Exception as e:
            logger.error(f"Unexpected error while deleting user with id {id}: {str(e)}")
            await self.session.rollback()
            raise