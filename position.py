class Position():
    def __init__(self, row, column):
        self.row = row
        self.column = column
    

    def __eq__(self, other):
        return (self.row, self.column) == (other.row, other.column)
    

    def __add__(self, other):
        return Position(self.row + other.row, self.column + other.column)
    

    def __radd__(self, other):
        return Position(self.row + other.row, self.column + other.column)

    
    def __hash__(self):
        return hash((self.row, self.column))