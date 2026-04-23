
from repository.IssueRepository import IssueRepository
from repository.AgentRepository import AgentRepository
from enums.IssueType import IssueType
from model.Issue import Issue
from enums.IssueStatus import IssueStatus
from strategy.assignment.AssignmentStrategy import AssignmentStrategy
import uuid

class AssignmentService:

    def __init__(self, agent_repository_class_obj: AgentRepository, issue_repository_class_obj: IssueRepository, assignment_strategy_class_obj: AssignmentStrategy):
        self.agent_repository_class_obj = agent_repository_class_obj
        self.issue_repository_class_obj = issue_repository_class_obj
        self.assignment_strategy_class_obj = assignment_strategy_class_obj
    

    def assignIssue(self, issue_id: str):
        issue_class_obj = self.issue_repository_class_obj.getById(issue_id)
        if issue_class_obj ==  None:
            print(f"IssueID: {issue_id} details not found to assign any respective agent")
        else:
            all_agent_class_obj = self.agent_repository_class_obj.getAll()
            available_agent_class_obj = self.assignment_strategy_class_obj.assign(all_agent_class_obj, issue_class_obj)
            if available_agent_class_obj!=None:
                available_agent_class_obj.setAssignedIssueId(issue_class_obj.getIssueId())
                issue_class_obj.setAssignedAgentId(available_agent_class_obj.getAgentId())
                print(f"IssueID: {issue_id}, assigned to AgentID: {available_agent_class_obj.getAgentId()}")
            else:
                for each_agent_class_obj in all_agent_class_obj:
                    if issue_class_obj.getIssueType() in each_agent_class_obj.getAgentExpertise():
                        each_agent_class_obj.addAgentIssueInWaitingDetails(issue_class_obj)
                        issue_class_obj.setIssueStatus(IssueStatus.WAITING)
                        print(f"IssueID: {issue_id}, added to waitlist of AgentID: {each_agent_class_obj.getAgentId()}")
                        return
                print(f"Issue not assigned to any agent for given issue-type {issue_class_obj.getIssueType()}")                

    

    