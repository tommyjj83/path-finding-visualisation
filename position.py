class Position():
    def __init__(self, row, column):
        self.row = row
        self.column = column

    
    def get_tuple(self) -> tuple:
        return (self.row, self.column)