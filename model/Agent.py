
from enums.IssueType import IssueType
from model.Issue import Issue
from typing import Set

class Agent:

    def __init__(self, agent_id: str, name: str, email: str, issue_types: Set[IssueType]):
        self.agent_id = agent_id
        self.name = name
        self.email = email
        self.expertise = issue_types
        self.assignedIssueId = None
        self.waitingList = []
        self.history = []

    def getAgentId(self):
        return self.agent_id
    
    def getAgentHistoryDetails(self):
        return f"AgentID: {self.agent_id}, Name: {self.name}, Email: {self.email}, Expertise: {self.expertise}, AssignedIssueId: {self.assignedIssueId}"
    
    def getAgentExpertise(self):
        return self.expertise
        
    def isAvailable(self):
        return self.assignedIssueId == None


    def setAssignedIssueId(self, issue_id: None):
        self.assignedIssueId = issue_id

    def addAgentIssueInWaitingDetails(self, issue_class_obj: Issue):
        self.waitingList.append(issue_class_obj)

    def addAgentHistoryDetails(self, issue_class_obj: Issue):
        self.history.append(issue_class_obj)

    