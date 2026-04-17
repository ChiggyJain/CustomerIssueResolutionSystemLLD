

class Agent:

    def __init__(self, agent_id: str, name: str, email: str):
        self.agent_id = agent_id
        self.name = name
        self.email = email
        self.expertise = set()
        self.assignedIssueId = None
        self.waitingList = []
        self.history = []

    def getAgentId(self):
        return self.agent_id
    
    def isAvailable(self):
        return self.assignedIssueId == None

    