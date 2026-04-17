
from repository.IssueRepository import IssueRepository
from repository.AgentRepository import AgentRepository
from enums.IssueType import IssueType
from model.Issue import Issue
from typing import Set
import uuid

class IssueService:

    def __init__(self, issue_repository_class_obj: IssueRepository, agent_repository_class_obj: AgentRepository):
        self.issue_repository_class_obj = issue_repository_class_obj
        self.agent_repository_class_obj = agent_repository_class_obj
    

    def createIssue(self, transaction_id: str, issue_type: IssueType, subject: str, description: str, email: str):
        issue_id = str(uuid.uuid4())
        issue_class_obj = Issue(issue_id, transaction_id, issue_type, subject, description, email)
        self.issue_repository_class_obj.save(issue_class_obj)
        print(f"IssueID: {issue_id} created against TransactionID: {transaction_id}")
        return issue_class_obj
    

    def getIssues(self, filter: dict):
        field_map = {
            "email": lambda i: i.getEmail(),
            "status": lambda i: i.getIssueStatus()
        }
        all_issue_class_obj = self.issue_repository_class_obj.getAll()

            
