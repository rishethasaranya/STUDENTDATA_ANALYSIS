class AttendanceStack:
    def __init__(self):
        self.stack = []

    def push(self, status):
        self.stack.append(status)

    def pop(self):
        if self.stack:
            return self.stack.pop()
        return None
