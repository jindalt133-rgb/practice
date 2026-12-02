class PizzaBuilder:
    def __init__(self):
        self.ingredients = []

    def add_base(self, base):
        self.ingredients.append(f"Base: {base}")
        return self  # Return self for chaining

    def add_cheese(self, cheese):
        self.ingredients.append(f"Cheese: {cheese}")
        return self

    def add_topping(self, topping):
        self.ingredients.append(f"Topping: {topping}")
        return self

    def bake(self):
        print("Pizza ready with:", ", ".join(self.ingredients))
        return self

# Usage
pizza = (
    PizzaBuilder()
    .add_base("Thin Crust")
    .add_cheese("Mozzarella")
    .add_topping("Olives")
    .add_topping("Capsicum")
    .bake()
)