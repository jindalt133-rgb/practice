class State:
    def on_event(self,event):
        raise NotImplementedError
class Inservice(State):
        def __init__(self):
            self.state= Standby()

        def on_event(self,event):
            next_state= self.state.on_event(event)
            if isinstance(next_state, OutOfService):
                return next_state
            else:
                self.state= next_state
                return self
            
        def __str__(self):
            return f"Inservice.{self.state}"
class Active:
    def on_event(self,event):
        if event == "Switchover":
            return Standby()
        elif event == "Fault Trigger":
            return OutOfService(Suspect())
        return self
    def __str__(self):
        return "Active"
class Standby(State):
    def on_event(self,event):
        if event=="Switchover":
            return Active()
        elif event == "Fault Trigger":
            return OutOfService(Suspect())
        elif event == "Diagnostics Passed":
            return Standby()
        return self
    
    def __str__(self):
        return "Standby"

class OutOfService():
    def __init__(self, substate= None):
        self.state= substate if substate else Suspect()
    
    def on_event(self, event):
        next_state= self.state.on_event(event)
        if isinstance(next_state, Inservice):
            return next_state
        else:
            self.state= next_state
            return self
    
    def __str__(self):
        return f"OutOfService.{self.state}"
    
class Suspect(State):
    def on_event(self, event):
        if event == "Diagonstics Failed":
            return Failed()
        elif event=="Operator Inservice":
            return Inservice()
        return self
    
    def __str__(self):
        return "Suspect"

class Failed(State):
    def on_event(self, event):
        if event =="Operator Inservice":
            return Inservice()
        elif event =="OutOfService":
            return Failed()
        return self
    def __str__(self):
        return "Failed"
    
    if __name__=="__main__":
        state= Inservice()
        print(state)

        state= state.on_event("Switchover")
        print(state)
        state = state.on_event("Fault Trigger")
        print(state)
        state = state.on_event("Diagonstic Failed")
        print(state)
        state = state.on_event("Operator Inservice")
        print(state)
        state = state.on_event("Switchover")
        print(state)
        state = state.on_event("Fault Trigger")
        print(state)
        state = state.on_event("Operator Inservice")
        print(state)








        


