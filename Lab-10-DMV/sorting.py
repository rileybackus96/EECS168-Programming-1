#sorting.py
class DriverLisence:
    
    def __init__(self):
        self.last_name = ''
        self.first_name = ''
        self.age = 0
        self.vote = ''
        self.zip = 0

    def full_info(self):
        info = (f'{self.last_name},{self.first_name},{self.age},{self.vote},{self.zip}')
        return info

    def __eq__(self, other):
        if self == other:
            return True
        else:
            return False
        
    def __lt__(self, other):
        if self.age >= other and self.age <= other:
            return True
        else:
            return False
