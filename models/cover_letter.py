from dataclasses import dataclass, asdict

@dataclass
class CoverLetterInfo:
    """Model representing the details and content of a cover letter."""
    date: str = ""
    hiring_manager: str = ""
    company_name: str = ""
    company_address: str = ""
    body: str = ""

    def to_dict(self) -> dict:
        """Serializes the model to a dictionary for JSON saving."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        """Deserializes a dictionary into a CoverLetterInfo model."""
        if not data:
            return cls()
        # Filter out any unexpected keys to prevent initialization errors during updates
        valid_keys = {k for k in data.keys() if k in cls.__dataclass_fields__}
        filtered_data = {k: data[k] for k in valid_keys}
        return cls(**filtered_data)