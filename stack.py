class Stack:
    def __init__(self):
        self.items = []

    def push(self, action):
        """Action ekak history එකට add කිරීම"""
        self.items.append(action)

    def pop(self):
        """Awasaana action eka history එකෙන් remove කිරීම"""
        if not self.is_empty():
            return self.items.pop()
        return None

    def is_empty(self):
        """Stack eka empty da kiyala check කිරීම"""
        return len(self.items) == 0

    def get_history(self):
        """Action history eka pilivelata retrieve කිරීම"""
        return list(reversed(self.items))