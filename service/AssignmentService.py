
from repository.IssueRepository import IssueRepository
from repository.AgentRepository import AgentRepository
from enums.IssueType import IssueType
from model.Issue import Issue
from enums.IssueStatus import IssueStatus
from strategy.assignment.AssignmentStrategy import AssignmentStrategy
import uuid

class AssignmentService:

    def __init__(self, issue_repository_class_obj: IssueRepository, agent_repository_class_obj: AgentRepository, assignment_strategy_class_obj: AssignmentStrategy):
        self.issue_repository_class_obj = issue_repository_class_obj
        self.agent_repository_class_obj = agent_repository_class_obj
        self.assignment_strategy_class_obj = assignment_strategy_class_obj
    

    def assignIssue(self, issue_id: str):
        issue_class_obj = self.issue_repository_class_obj.getById(issue_id)
        if issue_class_obj ==  None:
            print(f"IssueID: {issue_id} details not found")
        else:
            all_agent_class_obj = self.agent_repository_class_obj.getAll()
            assigned = self.assignment_strategy_class_obj.assign(all_agent_class_obj, issue_class_obj)
            if assigned!=None:
                pass
    

    