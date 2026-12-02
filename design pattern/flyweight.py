class TreeType:
    def __init__(self, name, texture):
        self.name = name
        self.texture = texture

    def draw(self, x, y):
        print(f"Drawing {self.name} at ({x},{y})")

class TreeFactory:
    _tree_types = {}

    @classmethod
    def get_tree_type(cls, name, texture):
        key = (name, texture)
        if key not in cls._tree_types:
            cls._tree_types[key] = TreeType(name, texture)
        return cls._tree_types[key]
    

class Tree:
    def __init__(self, x, y, tree_type):
        self.x = x
        self.y = y
        self.tree_type = tree_type

    def draw(self):
        self.tree_type.draw(self.x, self.y)


tree_type = TreeFactory.get_tree_type("Oak", "oak_texture")
trees = [Tree(i, i*2, tree_type) for i in range(10000)]
print(trees)
