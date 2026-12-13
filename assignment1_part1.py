
class ListDivideException(Exception):
    def __init__(self, message, warning_text=None):
        super().__init__(message)
        self.warning_text = warning_text
        
    def __str__(self):
        if self.warning_text is not None:
            return f'{self.args[0]} (Warning Text: {self.warning_text})'


def list_divide(numbers, divide=2):
    """
    The function returns the number of elements in the numbers list that are divisible by divide
    """
    if not isinstance(numbers, list):
        raise ListDivideException('Only lists allowed.')
    
    if not isinstance(divide, (int)):
        raise ListDivideException('Divider must be an integer.')
    
    count = 0
    for num in numbers:
        if num % divide == 0:
            count += 1
    return count


def test_list_divide():
    """
    Test listDivide
    """
    assert list_divide([1,2,3,4,5]) == 2
    assert list_divide([2,4,6,8,10]) == 5
    assert list_divide([30,54,63,98,100], divide=10) == 2
    assert list_divide([]) == 0
    assert list_divide([1,2,3,4,5], 1) == 5
    
if __name__ == "__main__":
    test_list_divide()
    print(list_divide([1,2,3,4,5]))
    print(list_divide([2,4,6,8,10]))
    print(list_divide([30,54,63,98,100], divide=10)) 
    print(list_divide([]))
    print(list_divide([1,2,3,4,5], 1))