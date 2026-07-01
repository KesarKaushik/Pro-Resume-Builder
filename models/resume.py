from .personal import PersonalInfo
from .education import EducationInfo
from .experience import ExperienceInfo
from .project import ProjectInfo
from .skill import SkillsInfo
from .cover_letter import CoverLetterInfo

class ResumeModel:
    """Central model holding all resume data components."""
    
    def __init__(self):
        self.personal = PersonalInfo()
        self.education = []  # List of Education items
        self.experience = [] # List of Experience items
        self.projects = []   # List of Project items
        self.skills = SkillsInfo() 
        self.cover_letter = CoverLetterInfo()

    def to_dict(self):
        """Converts the entire model to a dictionary for saving (JSON)."""
        def safe_dict(obj):
            return obj.to_dict() if hasattr(obj, 'to_dict') else obj.__dict__

        return {
            "personal": safe_dict(self.personal),
            "education": [safe_dict(e) for e in self.education],
            "experience": [safe_dict(e) for e in self.experience],
            "projects": [safe_dict(p) for p in self.projects],
            # SkillsInfo is not iterable; it contains a categories dict.
            "skills": safe_dict(self.skills),
            "cover_letter": safe_dict(self.cover_letter)
        }

    @classmethod
    def from_dict(cls, data):
        """Loads data from a dictionary (JSON) into the model."""
        model = cls()
        if not data:
            return model
            
        def safe_load(obj, item_data):
            if hasattr(obj, 'from_dict'):
                obj.from_dict(item_data)
            else:
                obj.__dict__.update(item_data)
            return obj

        if "personal" in data:
            safe_load(model.personal, data["personal"])
            
        if "cover_letter" in data:
            safe_load(model.cover_letter, data["cover_letter"])
            
        if "education" in data:
            for item in data["education"]:
                model.education.append(safe_load(EducationInfo(), item))
                
        if "experience" in data:
            for item in data["experience"]:
                model.experience.append(safe_load(ExperienceInfo(), item))
                
        if "projects" in data:
            for item in data["projects"]:
                model.projects.append(safe_load(ProjectInfo(), item))
                
        if "skills" in data:
            # Skills are stored as SkillsInfo.categories (a dict of {category: [skills...]})
            if isinstance(data["skills"], dict):
                model.skills = safe_load(SkillsInfo(), data["skills"])
            else:
                # Backward compatibility: if old data stored a list, merge it safely
                try:
                    for item in data["skills"]:
                        # If item is dict-like, merge categories
                        if isinstance(item, dict):
                            if not hasattr(model.skills, "categories"):
                                model.skills.categories = {}
                            model.skills.categories.update(item)
                except TypeError:
                    pass

        return model
