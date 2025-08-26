# need to implement AppSettings.token_default_exp
# need to implement AppSettings.token_secret
# AppSettings.token_algorithm
import os
import yaml
from typing import List, Optional, Any, Dict, TYPE_CHECKING
from pathlib import Path
from src.utils import load_yaml

#Only check api_schemas.SettingsRead when needed
if TYPE_CHECKING:
    from src.models import api_schemas


class AppSettings:
    
    REQUIRED_PARAMETERS = [
        'database_url',
        'token_default_exp'
    ]
    
    def __init__(
        self,
        config_file_path: str = "config/setting.yaml",
        required_parameters: Optional[List[str]] = None,
        settings_objects: Optional[List['api_schemas.SettingsRead']] = None
    ):
        self.settings_objects = settings_objects or []
        self.config_file_path = config_file_path
        self.required_parameters = required_parameters or self.REQUIRED_PARAMETERS
        self._config_data = {}
        self._is_setup = False
    
    def setup(self) -> None:
        # 1. Load from YAML file first (lowest priority)
        self._load_yaml_config()
        
        # 2. Load environment variables (medium priority)
        self._config_data["database_url"] = os.environ['DATABASE_URL']
        self._config_data["token_default_exp"] = os.environ['TOKEN_DEFAULT_EXP'] or 2
        
        # 3. Load from Setting objects (highest priority)
        self._load_setting_objects()
        
        # 4. Validate required parameters
        self._validate_required_parameters()
        
        self._is_setup = True
    
    def _load_yaml_config(self) -> None:
        project_root = Path(__file__).parent.parent.parent
        print(project_root)
        config_path = project_root / self.config_file_path

        return load_yaml(config_path)
    
    def _load_setting_objects(self) -> None:
        """Load configuration from Setting objects (highest priority)."""
        for setting_obj in self.settings_objects:
            key = setting_obj.key.lower()
            value = self._convert_setting_value(setting_obj.value, setting_obj.data_type)
            self._config_data[key] = value
    
    
    def _convert_setting_value(self, value: str, data_type) -> Any:
        try:
            if hasattr(data_type, 'value'):
                type_str = data_type.value.lower()
            else:
                type_str = str(data_type).lower()
            
            if type_str in ('bool', 'boolean'):
                return value.lower() in ('true', '1', 'yes', 'on')
            elif type_str in ('int', 'integer'):
                return int(value)
            elif type_str in ('float', 'double'):
                return float(value)
            elif type_str in ('list', 'array'):
                return [item.strip() for item in value.split(',')]
            elif type_str in ('json', 'dict', 'object'):
                return json.loads(value)
            else:
                return value
        except (ValueError, AttributeError):
            return value
    
    def _validate_required_parameters(self) -> None:
        missing_params = []
        for param in self.required_parameters:
            if param.lower() not in self._config_data:
                missing_params.append(param)
        
        if missing_params:
            raise ValueError(f"Missing required configuration parameters: {missing_params}")
    
    def get(self, key: str, default: Any = None) -> Any:
        if not self._is_setup:
            raise RuntimeError("Configuration not loaded. Call setup() first.")
        
        return self._config_data.get(key.lower(), default)
    
    def __getattr__(self, name: str) -> Any:
        if not self._is_setup:
            raise RuntimeError("Configuration not loaded. Call setup() first.")
        
        key = name.lower()
        if key in self._config_data:
            return self._config_data[key]
        
        raise AttributeError(f"Configuration key '{name}' not found")
    
    def get_all(self) -> Dict[str, Any]:
        if not self._is_setup:
            raise RuntimeError("Configuration not loaded. Call setup() first.")
        
        return self._config_data.copy()
    
    def reload(self) -> None:
        self._config_data.clear()
        self.setup()
    
    def add_setting_objects(self, settings_objects: List['api_schemas.SettingsRead']) -> None:
        self.settings_objects.extend(settings_objects)
        if self._is_setup:
            self.reload()

settings = AppSettings()
settings.setup()