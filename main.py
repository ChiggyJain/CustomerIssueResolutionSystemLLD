
from repository.AgentRepository import AgentRepository
from repository.IssueRepository import IssueRepository
from service.AgentService import AgentService
from service.IssueService import IssueService
from service.AssignmentService import AssignmentService
from strategy.assignment.DefaultAssignmentStrategy import DefaultAssignmentStrategy
from enums.IssueType import IssueType
from enums.IssueStatus import IssueStatus

def Demo():
    
    agent_repository_class_obj = AgentRepository()
    issue_repository_class_obj = IssueRepository()

    agent_service_class_obj = AgentService(agent_repository_class_obj)
    issue_service_class_obj = IssueService(issue_repository_class_obj, agent_repository_class_obj)

    assignment_strategy_class_obj = DefaultAssignmentStrategy()
    assignment_service_class_obj = AssignmentService(agent_repository_class_obj, issue_repository_class_obj, assignment_strategy_class_obj)

    issue_class_obj1 = issue_service_class_obj.createIssue("TR1", IssueType.PAYMENT_RELATED, "Payment failed", "Payment failed", "User1@gmail.com")
    issue_class_obj2 = issue_service_class_obj.createIssue("TR2", IssueType.MUTUAL_FUND_RELATED, "Payment failed", "Payment failed", "User2@gmail.com")
    issue_class_obj3 = issue_service_class_obj.createIssue("TR3", IssueType.PAYMENT_RELATED, "Payment failed", "Payment failed", "User1@gmail.com")

    agent_service_class_obj.addAgent("Agent1", "agent1@gmail.com", set([IssueType.PAYMENT_RELATED, IssueType.GOLD_RELATED]))
    agent_service_class_obj.addAgent("Agent2", "agent2@gmail.com", set([IssueType.MUTUAL_FUND_RELATED]))

    assignment_service_class_obj.assignIssue(issue_class_obj1.getIssueId())
    assignment_service_class_obj.assignIssue(issue_class_obj2.getIssueId())
    assignment_service_class_obj.assignIssue(issue_class_obj3.getIssueId())

    print(f"\n======= Get all Issues for User1@gmail.com ====")
    issue_class_obj_list = issue_service_class_obj.getIssues({"email":"User1@gmail.com"})
    for each_issue_class_obj in issue_class_obj_list:
        print(each_issue_class_obj.getIssueDetails())

    print(f"\n======= Get all Issues related to Payment ====")
    issue_class_obj_list = issue_service_class_obj.getIssues({"type":IssueType.PAYMENT_RELATED})
    for each_issue_class_obj in issue_class_obj_list:
        print(each_issue_class_obj.getIssueDetails())

    # udpating issue status and resolution    
    issue_service_class_obj.updateIssue(issue_class_obj3.getIssueId(), IssueStatus.IN_PROGRESS, "Waiting for payment confirmation")
    issue_service_class_obj.resolveIssue(issue_class_obj3.getIssueId(), "Payment failed. Amount will be refunded")

    print(f"\n======= Agent Work History ====")    
    agent_service_class_obj.viewAgentsWorkHistory()


Demo()
