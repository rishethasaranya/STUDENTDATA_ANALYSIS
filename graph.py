class StudentGraph:
    def __init__(self):
        self.graph = {}

    def add_friendship(self, s1, s2):
        if s1 not in self.graph:
            self.graph[s1] = []
        if s2 not in self.graph:
            self.graph[s2] = []


        self.graph[s1].append(s2)
        self.graph[s2].append(s1)

    def display(self):
        return self.graph
