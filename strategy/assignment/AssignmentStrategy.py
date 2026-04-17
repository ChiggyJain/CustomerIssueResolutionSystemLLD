
from abc import ABC, abstractmethod
from model.Issue import Issue
from model.Agent import Agent
from typing import List

class AssignmentStrategy(ABC):
    @abstractmethod
    def assign(self, agents: List[Agent], issue_class_obj: Issue):
        pass