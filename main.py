
from repository.AgentRepository import AgentRepository
from repository.IssueRepository import IssueRepository
from service.AgentService import AgentService
from service.IssueService import IssueService
from service.AssignmentService import AssignmentService
from strategy.assignment.DefaultAssignmentStrategy import DefaultAssignmentStrategy
from enums.IssueType import IssueType

def Demo():
    
    agent_repository_class_obj = AgentRepository()
    issue_repository_class_obj = IssueRepository()

    agent_service_class_obj = AgentService(agent_repository_class_obj)
    issue_service_class_obj = IssueService(issue_repository_class_obj)

    assignment_strategy_class_obj = DefaultAssignmentStrategy()
    assignment_service_class_obj = AssignmentService(agent_repository_class_obj, issue_repository_class_obj, assignment_strategy_class_obj)

    issue_class_obj1 = issue_service_class_obj.createIssue("TR1", IssueType.PAYMENT_RELATED, "Payment failed", "Payment failed", "User1@gmail.com")
    issue_class_obj2 = issue_service_class_obj.createIssue("TR2", IssueType.MUTUAL_FUND_RELATED, "Payment failed", "Payment failed", "User2@gmail.com")
    issue_class_obj3 = issue_service_class_obj.createIssue("TR3", IssueType.PAYMENT_RELATED, "Payment failed", "Payment failed", "User1@gmail.com")

    agent_service_class_obj.addAgent("Agent1", "agent1@gmail.com", set(IssueType.PAYMENT_RELATED))
    agent_service_class_obj.addAgent("Agent2", "agent2@gmail.com", set(IssueType.MUTUAL_FUND_RELATED))

    assignment_service_class_obj.assignIssue(issue_class_obj1.getIssueId())
    assignment_service_class_obj.assignIssue(issue_class_obj2.getIssueId())
    assignment_service_class_obj.assignIssue(issue_class_obj3.getIssueId())

    print(f" ======= Issues for User1@gmail.com ==== ")
    issue_class_obj_list = issue_service_class_obj.getIssues({"email":"User1@gmail.com"})




Demo()
