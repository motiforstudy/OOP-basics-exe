class Agent:
    def __init__(self, code_name : str, clearance_level : int):
        self.code_name = code_name
        self.__clearance_level = clearance_level

    def get_clearance_level(self):
        return self.__clearance_level

    def set_clearance_level (self, level : int):
        if 6 > level >= 1:
            return self.__clearance_level
        else:
            print("you dont have a good clearance")
    def report(self):
        print(f"Agent {self.code_name} reporting. Clearance Level: {self.__clearance_level}")