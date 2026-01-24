import json

class ListEntry:
    def __init__(
        self,
        name=None,
        url=None
    ):
        self.name = name
        self.url = url
    
    def __str__(self):
        return f'Name: {self.name}, URL: {self.url}'
    
    def toJSON(self):
        return json.dumps(
            self,
            default=lambda o: o.__dict__, 
            sort_keys=True,
            indent=4
        )