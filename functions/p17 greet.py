#1.create a greeter function greet(name,language)

def greet(name,language):
    if language=="English":
        print(f"Hello {name}!")
    elif language=="Malayalam":
        print(f"Namaskaram {name}!")
    elif language=="Arabic":
        print(f"Marhaba {name}!")
    elif language=="tamil":
        print(f"vanakkam {name}!")
    else:
        print("language not supported")

greet("Nafih","English")
greet("Nafih","Malayalam")
greet("Nafih","arabic")
greet("Nafih","tamil")
