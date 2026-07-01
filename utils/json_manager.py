import json
import os
from models.resume import ResumeModel

class JSONManager:
    """Handles saving, loading, and auto-saving of the Resume application state."""
    
    def __init__(self, filepath="exports/resume_data.json"):
        self.filepath = filepath
        self._ensure_directory_exists()

    def _ensure_directory_exists(self):
        """Creates the export directory if it does not exist."""
        directory = os.path.dirname(self.filepath)
        if directory:
            os.makedirs(directory, exist_ok=True)

    def save(self, resume_model: ResumeModel, config: dict) -> bool:
        """
        Saves the complete resume model and UI configuration to a JSON file.
        Returns True if successful, False otherwise.
        """
        data = {
            "resume": resume_model.to_dict(),
            "config": config
        }
        try:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Failed to save JSON data: {e}")
            return False

    def load(self) -> tuple:
        """
        Loads the resume model and UI configuration from the JSON file.
        Returns a tuple containing the (ResumeModel, config_dict).
        """
        if not os.path.exists(self.filepath):
            return ResumeModel(), {}

        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            resume_data = data.get("resume", {})
            config_data = data.get("config", {})
            
            resume_model = ResumeModel.from_dict(resume_data)
            return resume_model, config_data
            
        except json.JSONDecodeError:
            print("Error: Corrupted JSON file. Starting with empty data.")
            return ResumeModel(), {}
        except Exception as e:
            print(f"Failed to load JSON data: {e}")
            return ResumeModel(), {}

    def auto_save(self, resume_model: ResumeModel, config: dict):
        """
        Executes an auto-save of the current state.
        In the UI layer, this should be tied to Tkinter's .after() method 
        or triggered by specific data-change events.
        """
        self.save(resume_model, config)