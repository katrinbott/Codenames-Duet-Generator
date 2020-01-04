import random

class board:
    def __init__(self, board_size):
        self.board_size = board_size
        self.cells = [0 for x in range(board_size * board_size)]
        self.bystanders = [x for x in range(board_size * board_size)]
        self.agents = []
        self.assassins = []


    def two_dimensional(self):
        board_2D = [[0 for x in range(self.board_size)] for y in range(self.board_size)]
        for x in range(self.board_size):
            for y in range(self.board_size):
                board_2D[x][y] = self.cells[y * self.board_size + x]
        return board_2D
        
    def two_dimensional_mirror(self):
        board_2D = [[0 for x in range(self.board_size)] for y in range(self.board_size)]
        for x in range(self.board_size):
            for y in range(self.board_size):
                board_2D[x][y] = self.cells[(self.board_size-1- y) * self.board_size + (self.board_size-1-x)]
        return board_2D

    def __update_type_lists(self):
        self.bystanders = []
        self.agents = []
        self.assassins = []
        for i in range(self.board_size * self.board_size):
            if self.cells[i] == 0:
                self.bystanders.append(i)
            elif self.cells[i] == 1:
                self.agents.append(i)
            else:
                self.assassins.append(i)


    def randomize_duett(self):
        length = self.board_size * self.board_size
        self.cells = [0 for x in range(length)]

        # set 'agent' cells
        counter = 0
        while counter < 9:
            pos = random.randrange(length)
            if self.cells[pos] == 0:
                self.cells[pos] = 1
                counter += 1

        # set 'assassin' cells
        counter = 0
        while counter < 3:
            pos = random.randrange(length)
            if self.cells[pos] == 0:
                self.cells[pos] = 2
                counter += 1

        self.__update_type_lists()


    def generate_pair_duett(self):
        pair = board(self.board_size)

        random.shuffle(self.bystanders)
        random.shuffle(self.agents)
        random.shuffle(self.assassins)

        # set agents
        for i in range(5):
            pair.cells[self.bystanders[i]] = 1
        for i in range(3):
            pair.cells[self.agents[i]] = 1
        pair.cells[self.assassins[0]] = 1

        # set assassins
        pair.cells[self.bystanders[5]] = 2
        pair.cells[self.agents[3]] = 2
        pair.cells[self.assassins[1]] = 2

        pair.__update_type_lists()
        return pair