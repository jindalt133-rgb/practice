class MonostatePetFactory:
    _shared_state = {}

    def __init__(self):
        self.__dict__ = self._shared_state  # sabka state same

    def set_pet_type(self, pet_type):
        self.pet_type = pet_type

    def set_pet_name(self, name):
        self.name = name

    def create_pet(self):
        if self.pet_type == "dog":
            return Dog(self.name)
        elif self.pet_type == "cat":
            return Cat(self.name)
        else:
            raise ValueError("Unknown pet type")

class Pet:
    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> None:
        raise NotImplementedError

    def __str__(self) -> str:
        raise NotImplementedError

class Dog(Pet):
    def speak(self) -> None:
        print("woof")

    def __str__(self) -> str:
        return f"Dog<{self.name}>"

class Cat(Pet):
    def speak(self) -> None:
        print("meow")

    def __str__(self) -> str:
        return f"Cat<{self.name}>"

if __name__ == "__main__":
    # Do factories bana rahe hain, lekin state shared hai!
    factory1 = MonostatePetFactory()
    factory2 = MonostatePetFactory()

    factory1.set_pet_type("dog")
    factory1.set_pet_name("Buddy")
    pet1 = factory1.create_pet()
    print(pet1)
    pet1.speak()

    # Ab factory2 se state change karte hain
    factory2.set_pet_type("cat")
    factory2.set_pet_name("Lucy")
    pet2 = factory2.create_pet()
    print(pet2)
    pet2.speak()

    # factory1 se fir se pet banate hain, lekin ab state change ho chuki hai
    pet3 = factory1.create_pet()
    print(pet3)
    pet3.speak()




    
# variation of singleton but responsibilty may vary and common data shared

class UserSettingsMonostate:
    _shared_state = {}

    def __init__(self):
        self.__dict__ = self._shared_state

class NotificationSettings(UserSettingsMonostate):
    def enable_notifications(self):
        self.notifications_enabled = True

    def disable_notifications(self):
        self.notifications_enabled = False

class ThemeSettings(UserSettingsMonostate):
    def set_theme(self, theme):
        self.theme = theme

# Usage
notif = NotificationSettings()
theme = ThemeSettings()

notif.enable_notifications()
theme.set_theme("dark")

print(notif.notifications_enabled)  # True
print(theme.theme)                  # dark

# Ab agar dusre object se bhi state access karo toh same milegi
notif2 = NotificationSettings()
print(notif2.theme)                 # dark