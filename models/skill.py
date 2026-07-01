from typing import Dict, List

class SkillsInfo:
    """Model representing a user's skills, organized by categories."""
    
    def __init__(self, categories: Dict[str, List[str]] = None):
        # Dictionary mapping category name (e.g., "Languages") to a list of skills.
        self.categories = categories if categories is not None else {}

    def add_skill(self, category: str, skill: str):
        """Adds a skill to a specific category."""
        if category not in self.categories:
            self.categories[category] = []
        if skill not in self.categories[category]:
            self.categories[category].append(skill)

    def remove_skill(self, category: str, skill: str):
        """Removes a skill from a specific category."""
        if category in self.categories and skill in self.categories[category]:
            self.categories[category].remove(skill)
            # Clean up empty categories to keep the export tidy
            if not self.categories[category]:
                del self.categories[category]

    def update_skill(self, category: str, old_skill: str, new_skill: str):
        """Updates an existing skill string within a category."""
        if not category or category not in self.categories:
            return
        if old_skill not in self.categories[category]:
            return

        new_skill = str(new_skill).strip()
        if not new_skill:
            return

        # If replacing with an existing identical skill, avoid duplicates.
        if new_skill == old_skill:
            return
        if new_skill in self.categories[category]:
            # If user is renaming to an existing entry, just remove old to keep unique list.
            self.remove_skill(category, old_skill)
            return

        idx = self.categories[category].index(old_skill)
        self.categories[category][idx] = new_skill


    def move_skill_up(self, category: str, index: int):
        """Moves a skill up in the list (for UI sorting)."""
        if category in self.categories and index > 0 and index < len(self.categories[category]):
            skills = self.categories[category]
            skills[index], skills[index - 1] = skills[index - 1], skills[index]

    def move_skill_down(self, category: str, index: int):
        """Moves a skill down in the list (for UI sorting)."""
        if category in self.categories and index >= 0 and index < len(self.categories[category]) - 1:
            skills = self.categories[category]
            skills[index], skills[index + 1] = skills[index + 1], skills[index]

    def items(self):
        """Exposes the categories dictionary items for easy iteration in generators."""
        return self.categories.items()

    def to_dict(self) -> dict:
        """Serializes the model to a dictionary for JSON saving."""
        return self.categories

    @classmethod
    def from_dict(cls, data: dict):
        """Deserializes a dictionary into a SkillsInfo model."""
        if not data:
            return cls()
        
        # Ensure data is appropriately structured (keys as strings, values as lists of strings)
        valid_data = {}
        for category, skills in data.items():
            if isinstance(skills, list):
                valid_data[str(category)] = [str(s) for s in skills]
                
        return cls(categories=valid_data)