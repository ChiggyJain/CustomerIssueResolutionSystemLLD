
from model.Issue import Issue

class IssueRepository:

    def __init__(self):
        self.issues = {}
    

    def getById(self, issue_id: str):
        return self.issues.get(issue_id, None)

    def getAll(self, issue_id: str):
        return self.issues.values()
    

    def save(self, issue_class_obj: Issue):
        self.issues[issue_class_obj.getIssueId()] = issue_class_obj

    