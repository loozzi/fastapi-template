import enum

class MessageType(enum.Enum):
    user = "user"
    ai = "ai"

class RatingType(enum.IntEnum):
    ONE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5

class SettingDataType(enum.Enum):
    string = "string"
    int = "int"
    boolean = "boolean"
    json = "json"