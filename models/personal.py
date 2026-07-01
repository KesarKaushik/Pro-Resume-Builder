from dataclasses import dataclass, asdict

@dataclass
class PersonalInfo:
    """Model representing a user's personal and contact information."""
    first_name: str = ""
    last_name: str = ""
    email: str = ""
    phone: str = ""
    location: str = ""
    linkedin: str = ""
    photo_path: str = ""

    def to_dict(self) -> dict:
        """Serializes the model to a dictionary for JSON saving."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        """Deserializes a dictionary into a PersonalInfo model."""
        if not data:
            return cls()
        # Filter out any unexpected keys to prevent initialization errors
        valid_keys = {k for k in data.keys() if k in cls.__dataclass_fields__}
        filtered_data = {k: data[k] for k in valid_keys}
        return cls(**filtered_data)