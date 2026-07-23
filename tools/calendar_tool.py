from tools.base import BaseTool


class CalendarTool(BaseTool):
    name = "calendar"

    def execute(self, action: str, input_text: str):
        if action == "create":
            return self.create_event()
        if action == "update":
            return self.update_event()
        if action == "delete":
            return self.delete_event()
        if action == "list":
            return self.list_events()

    def create_event(self):
        return{
            "title": "AI Meeting",
            "action": "create",
            "time": "14:00",
            "description": "a meeting with a board of company about AI field"
        }

    def update_event(self):
        return{
            "title": "AI Meeting",
            "action": "update",
            "time": "14:00",
            "description": "a meeting with a board of company about AI field"
        }

    def delete_event(self):
        return{
            "title": "AI Meeting",
            "action": "delete",
            "time": "14:00",
            "description": "a meeting with a board of company about AI field"
        }

    def list_events(self):
        return{
            "title": "AI Meeting",
            "action": "search",
            "time": "14:00",
            "description": "a meeting with a board of company about AI field"
        }
