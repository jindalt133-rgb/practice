from abc import ABC, abstractmethod
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

class BhimPayment(PaymentStrategy):
    
    def pay(self,amount):
        print(f"the amount paid by bhim upi: {amount}")

class CardPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"the amount paid by card: {amount}")

class PaymentFactory:
    @staticmethod
    def get_payment(method):
        if method=="card":
            return CardPayment()
        elif method=="Bhim":
            return BhimPayment()
        else:
            raise ValueError("Invalid payment method")
        
pay_way= PaymentFactory.get_payment("card")
pay_way.pay(500)



