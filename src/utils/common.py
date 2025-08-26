from datetime import datetime, timedelta
import uuid
import random
import string

def default_expiration(token_default_exp: int):
    return datetime.utcnow() + timedelta(hours=token_default_exp) or datetime.utcnow() + timedelta(hours=2)


def generate_id(length=12, include_special_chars=False, is_uuid=False):
    if is_uuid:
        return str(uuid.uuid4())
    
    chars = string.ascii_letters + string.digits
    
    if include_special_chars:
        special_chars = "!@#$%^&*"
        chars += special_chars
    
    return ''.join(random.choice(chars) for _ in range(length))