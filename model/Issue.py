
from enums.IssueType import IssueType
from enums.IssueStatus import IssueStatus

class Issue:

    def __init__(self, issue_id: str, transaction_id: str, issue_type: IssueType, subject: str, description: str, email: str):
        self.issue_id = issue_id
        self.transaction_id = transaction_id
        self.issue_type = issue_type
        self.subject = subject
        self.description = description
        self.email = email
        self.status = IssueStatus.OPEN
        self.resolution = None
        self.assignedAgentId = None

    def getIssueId(self):
        return self.issue_id
    
    def getIssueEmail(self):
        return self.email
    
    def getIssueType(self):
        return self.issue_type
    
    def getIssueStatus(self):
        return self.status
    
    def getAssignedAgentId(self):
        return self.assignedAgentId
    
    def getIssueDetails(self):
        return f"IssueId: {self.issue_id}, TransactionID: {self.transaction_id}, IssueType: {self.issue_type}, IssueStatus: {self.status}, AgentId: {self.assignedAgentId}"

    
    def setAssignedAgentId(self, agent_id: str):
        self.assignedAgentId = agent_id

    def setIssueStatus(self, issue_status: IssueStatus):
        self.status = issue_status
    
    def setIssueResolution(self, resolution):
        self.resolution = resolution
