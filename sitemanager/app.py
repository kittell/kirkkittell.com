from .story import StoryManager
from .ui import UI

class Application:
    _name = 'Site Manager'

    def __init__(self):
        self.story_manager = StoryManager()

        self.ui = UI()
        return