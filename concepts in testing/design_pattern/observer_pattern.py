class TestEventManager:
    def __init__(self):
        self.observers=[]
    def subscribe(self, observer):
        self.observers.append(observer)
    
    def notify(self, event, data):
        for observer in self.observers:
            observer.update(event,data)


class ScreenshotObbserver:
    def update(self, event, data):
        if event =="FAIL":
            driver= data.get("driver")
            driver.save_screenshot("fail.png")
class LogObserver:
    def update(self, event, data):
        print(f"[LOG] Event:{event}, Data:{data}")

class ReportObserver:
    def update(self, event, data):
        print(f"[REPORT] Updating report for event:{event} and data:{data}")



event_manager= TestEventManager()
event_manager.subscribe(ScreenshotObbserver())
event_manager.subscribe(LogObserver())
event_manager.subscribe(ReportObserver())


def test_logib(driver):
    try:
        assert False
    except:
        event_manager.notify("FAIL", {"driver": driver})
        raise