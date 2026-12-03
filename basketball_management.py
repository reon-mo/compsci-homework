class Player:
    totalPlayers = 0  

    def __init__(self, name, jersey_number):
        self.__name = name  
        self.__jersey_number = jersey_number 
        self.__points = 0
        self.__rebounds = 0 
        self.__assists = 0  
        Player.totalPlayers += 1 

    def get_name(self):
        return self.__name

    def get_jersey_number(self):
        return self.__jersey_number

    def add_stats(self, points, rebounds, assists):
        self.__points += points
        self.__rebounds += rebounds
        self.__assists += assists

    def display_stats(self):
        print(f"Name: {self.__name}, Jersey Number: {self.__jersey_number}, Points: {self.__points}, Rebounds: {self.__rebounds}, Assists: {self.__assists}")

    def calculate_performance(self):
        return (self.__points * 1) + (self.__rebounds * 1.2) + (self.__assists * 1.5)

class Guard(Player):
    def __init__(self, name, jersey_number):
        super().__init__(name, jersey_number)
        self.__steals = 0  

    def update_steals(self, steals):
        self.__steals += steals

    def calculate_performance(self):
        base_performance = super().calculate_performance()
        return base_performance + (self.__steals * 2)

class Center(Player):
    def __init__(self, name, jersey_number):
        super().__init__(name, jersey_number)
        self.__blocks = 0

    def update_blocks(self, blocks):
        self.__blocks += blocks

    def calculate_performance(self):
        base_performance = super().calculate_performance()
        return base_performance + (self.__blocks * 2)   

class Team:
    @staticmethod
    def display_team_info():
        print("Welcome to the Basketball Team Management System!")
        print(f"Total Players Registered: {Player.totalPlayers}")
