
from repository.AgentRepository import AgentRepository
from enums.IssueType import IssueType
from model.Agent import Agent
from typing import Set
import uuid

class AgentService:

    def __init__(self, agent_repository_class_obj: AgentRepository):
        self.agent_repository_class_obj = agent_repository_class_obj
    
    def addAgent(self, name: str, email: str, issue_types: Set[IssueType]):
        agent_id = str(uuid.uuid4())
        agent_class_obj = Agent(agent_id, name, email, issue_types)
        self.agent_repository_class_obj.save(agent_class_obj)
        print(f"AgentID: {agent_id} created")
    
    def viewAgentsWorkHistory(self):
        all_agent_class_obj = self.agent_repository_class_obj.getAll()
        for each_agent_class_obj in all_agent_class_obj:
            print(f"{each_agent_class_obj.getAgentHistoryDetails()}")