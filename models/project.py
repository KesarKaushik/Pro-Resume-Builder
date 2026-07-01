from dataclasses import dataclass, asdict

@dataclass
class ProjectInfo:
    """Model representing a single entry of a user's project portfolio."""
    title: str = ""
    link: str = ""
    description: str = ""

    def to_dict(self) -> dict:
        """Serializes the model to a dictionary for JSON saving."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        """Deserializes a dictionary into a ProjectInfo model."""
        if not data:
            return cls()
        # Filter out any unexpected keys to prevent initialization errors
        valid_keys = {k for k in data.keys() if k in cls.__dataclass_fields__}
        filtered_data = {k: data[k] for k in valid_keys}
        return cls(**filtered_data)