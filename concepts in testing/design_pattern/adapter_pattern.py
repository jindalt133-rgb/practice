class AdapterPattern:
    def __init__(self, response, source):
        self.response= response
        self.source= source
    
    def get_status(self):
        if self.source=="api1":
            return self.response["status"]
        elif self.source=="api2":
            return self.response["code"]
    
    def get_response(self):
        if self.source=="api1":
            return self.response["data"]
        elif self.source=="api2":
            return self.response["response"]
        
res= {"code":200, "response": {"name": "Tisha"}}
adapter= AdapterPattern(res,"api2")
assert adapter.get_status()==201
        