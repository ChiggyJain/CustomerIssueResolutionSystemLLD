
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
    
    def getIssueStatus(self):
        return self.status
    
    def getIssueDetails(self):
        pass

    