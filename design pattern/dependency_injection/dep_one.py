class database:
    def connect(self):
        return "connected to db"
    

class Service:
    def __init__(self):
        self.db= database()

    def get_data(self):
        return self.db.connect()
    
#usage
service= Service()
print(service.get_data())
