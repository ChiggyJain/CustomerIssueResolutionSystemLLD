
from model.Issue import Issue
from model.Agent import Agent
from strategy.assignment.AssignmentStrategy import AssignmentStrategy
from typing import List

class DefaultAssignmentStrategy():
    
    def __init__(self):
        pass

    def assign(self, agents: List[Agent], issue_class_obj: Issue):
        for each_agent_class_obj in agents:
            if each_agent_class_obj.isAvailable() and issue_class_obj.getIssueType() in each_agent_class_obj.getAgentExpertise():
                return each_agent_class_obj
        return None
