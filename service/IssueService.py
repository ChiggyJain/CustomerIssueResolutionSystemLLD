
from repository.IssueRepository import IssueRepository
from repository.AgentRepository import AgentRepository
from enums.IssueType import IssueType
from model.Issue import Issue
from enums.IssueStatus import IssueStatus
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
    

    def getIssues(self, filters: dict):
        field_map = {
            "email": lambda i: i.getIssueEmail(),
            "type": lambda i: i.getIssueType(),
            "status": lambda i: i.getIssueStatus()
        }
        filter_issue_class_obj_list = []
        all_issue_class_obj = self.issue_repository_class_obj.getAll()
        for each_issue_class_obj in all_issue_class_obj:
            if all(field_map[key](each_issue_class_obj) == value for key, value in filters.items()):
                filter_issue_class_obj_list.append(each_issue_class_obj)
        return filter_issue_class_obj_list
    
    def updateIssue(self, issue_id: str, issue_status: IssueStatus, resolution: str):
        issue_class_obj = self.issue_repository_class_obj.getById(issue_id)
        if issue_class_obj!=None:
            issue_class_obj.setIssueStatus(issue_status)
            issue_class_obj.setIssueResolution(resolution)
            print(f"Issue updated. IssueID: {issue_id}")
        else:
            print(f"IssueID: {issue_id} details not found for updation")

    def resolveIssue(self, issue_id: str, resolution: str):
        issue_class_obj = self.issue_repository_class_obj.getById(issue_id)
        if issue_class_obj!=None:
            issue_class_obj.setIssueStatus(IssueStatus.RESOLVED)
            issue_class_obj.setIssueResolution(resolution)
            print(f"Issue Resolved. IssueID: {issue_id}")
            if issue_class_obj.getAssignedAgentId()!=None:
                agent_class_obj = self.agent_repository_class_obj.getById(issue_class_obj.getAssignedAgentId())
                agent_class_obj.addAgentHistoryDetails(issue_class_obj)
                agent_class_obj.setAssignedIssueId(None)
        else:
            print(f"IssueID: {issue_id} details not found for resolving")







