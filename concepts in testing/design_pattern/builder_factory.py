import pytest
class UserBuilder:
    def __init__(self):
        self.user={}
    def set_name(self, name):
        self.user["name"]= name
        return self
    def set_role(self, role):
        self.user["role"]= role
        return self
    def set_active(self, active=True):
        self.user["active"]= active
        return self
    def build(self):
        return self.user
    
class UserFactory:
    @staticmethod
    def create_user(user_type):
        builder= UserBuilder()
        if user_type=="admin":
            return (builder
                    .set_role("admin")
                    .set_active(True))
        elif user_type== "user":
            return (builder
                    .set_role("user")
                    .set_active(True))
        elif user_type== "regular":
            return (builder.set_role("user").set_active(True))
        else:
            raise ValueError("unknown")
        

def test_create_admin_user():
    user = (UserFactory.create_user("admin")
            .set_name("Tisha")
            .build())

    assert user["role"] == "admin"
    assert user["active"] is True
