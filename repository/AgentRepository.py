
from model.Agent import Agent

class AgentRepository:

    def __init__(self):
        self.agents = {}
    

    def getById(self, agent_id: str):
        return self.agents.get(agent_id, None)

    def getAll(self, agent_id: str):
        return self.agents.values()
    

    def save(self, agent_class_obj: Agent):
        self.agents[agent_class_obj.getAgentId()] = agent_class_obj

    