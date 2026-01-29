# if-elif-else statement
from pyscript import display, document # pyright: ignore[reportMissingImports]

def students_classification(e):
    document.getElementById('result').innerHTML = ''

    classification = float(document.getElementById('number1').value)

    if classification == 7:
        display('Blue Bears', target='result')
    
    elif classification == 8:
        display('Green Hornets', target='result')

    elif classification == 9:
        display('Yellow Tigers', target='result')
    
    elif classification == 10:
        display('Red Bulldogs', target='result')

    elif classification == 11:
        display('Blue Bears', target='result')
    
    elif classification == 12:
        display('Yellow Tigers', target='result')

    else:
        display('error', target='result')

    section = {
        'Hidalgo': 'Blue Bears', 'Luna': 'Yellow Tigers', 'Emerald': 'Blue Bears', 'Sapphire': 'Red Bulldogs', 'Ruby':'Yellow Tigers', 'Topaz': 'Green Hornets'    }
    
    display([section], target='result')