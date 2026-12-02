class Handler:
    def __init__(self, next_handler=None):
        self.next_handler= next_handler
    def handle(self, request):
        if self.next_handler:
            return self.next_handler.handle(request)
        else:
            print("No handler")
class LowLevelHandler(Handler):
    def handle(self, request):
        if 0<request<10:
            print(f"LowLevelHandler handle request: {request}")
        else:
            super().handle(request)
class MidLevelHandler(Handler):
    def handle(self, request):
        if 10<=request<100:
            print(f"MidLevelHandler handle request: {request}")
        else:
            super().handle(request)

class HighLevelHandler(Handler):
    def handle(self, request):
        if request>=100:
            print(f"HighLevelHandler handle request: {request}")
        else:
            super().handle(request)

chain= LowLevelHandler(MidLevelHandler(HighLevelHandler()))
chain.handle(5)
chain.handle(50)
chain.handle(500)
chain.handle(-1)
