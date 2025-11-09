class Vertex:
    def __init__(self, user_id, name, role):
        self.id = user_id
        self.name = name
        self.role = role

    def __str__(self):
        return f"{self.id}: {self.name} ({self.role})"
