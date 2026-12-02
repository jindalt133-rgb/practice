# class Blackboard:
#     def __init__(self):
#         self.data = {}

# class KnowledgeSource:
#     def update(self, blackboard):
#         pass

# class SourceA(KnowledgeSource):
#     def update(self, blackboard):
#         blackboard.data['A'] = "Data from A"

# class SourceB(KnowledgeSource):
#     def update(self, blackboard):
#         if 'A' in blackboard.data:
#             blackboard.data['B'] = f"Processed {blackboard.data['A']} in B"

# class Controller:
#     def __init__(self, sources):
#         self.sources = sources

#     def run(self, blackboard):
#         for source in self.sources:
#             source.update(blackboard)

# # Usage
# blackboard = Blackboard()
# sources = [SourceA(), SourceB()]
# controller = Controller(sources)
# controller.run(blackboard)
# print(blackboard.data)


class Blackboard:
    def __init__(self):
        self.data = {
            "symptoms": [],
            "test_results": {},
            "history": [],
            "diagnosis": []
        }

class KnowledgeSource:
    def update(self, blackboard):
        pass

class SymptomExpert(KnowledgeSource):
    def update(self, blackboard):
        if "fever" in blackboard.data["symptoms"]:
            blackboard.data["diagnosis"].append("Possible Infection (SymptomExpert)")

class BloodTestExpert(KnowledgeSource):
    def update(self, blackboard):
        if blackboard.data["test_results"].get("WBC", 0) > 11000:
            blackboard.data["diagnosis"].append("High WBC: Infection or Inflammation (BloodTestExpert)")

class HistoryExpert(KnowledgeSource):
    def update(self, blackboard):
        if "diabetes" in blackboard.data["history"]:
            blackboard.data["diagnosis"].append("Monitor for Diabetes Complications (HistoryExpert)")

class Controller:
    def __init__(self, sources):
        self.sources = sources

    def run(self, blackboard):
        for source in self.sources:
            source.update(blackboard)

# Usage
blackboard = Blackboard()
blackboard.data["symptoms"] = ["fever", "cough"]
blackboard.data["test_results"] = {"WBC": 12000}
blackboard.data["history"] = ["diabetes"]

sources = [SymptomExpert(), BloodTestExpert(), HistoryExpert()]
controller = Controller(sources)
controller.run(blackboard)

print("Diagnosis Suggestions:")
for d in blackboard.data["diagnosis"]:
    print("-", d)