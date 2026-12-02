class Pycharm:
    def execute(self):
        print("running")
        print("compiling")

class myeditor:
    def execute(self):
        print("running")
        print("compiling")
class laptop:
    def code(self,ide):
        ide.execute()


ide=Pycharm()
lap1= laptop()
lap1.code(ide)
