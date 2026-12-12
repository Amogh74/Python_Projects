age:int
name:str
height:bool
#TYPE HINT
#def hello(argument:int) can write like this also
def police_check(age) -> bool: #-> means that the function expects a boolean output, if we return anything else it will show error
    if age>18:
        can_drive = True
    else:
        can_drive = False
    return can_drive


if police_check(19):
    print("You May Pass")
else:
    print("Pay a fine")