#example 1
# def greet(a):
#     print(f"Hello my name is {a}")
#     print("Where am i ")
#     print("Hello World")

# greet("Abraham")


#example 2
# def greet_with(name,location):
#     print(f"Hello {name} how is it in {location}")


# greet_with(location="Spain",name="Daniel")

#example 3

# Caeser Cipher System
alphabet = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n',
    'o', 'p', 'q', 'r', 's', 't', 'u',
    'v', 'w', 'x', 'y', 'z'
]
def encrypt(text,shift):
    for i in text:
        if i in alphabet:
            if alphabet.index(i)+shift>25:
                sub=alphabet.index("z")-alphabet.index(i)
                total=shift-sub
                print(alphabet[alphabet.index("a")+total-1],end="")
            else:
                print(alphabet[alphabet.index(i)+shift],end="")
        else:
            print(i)         

def decrypt(text,shift):
    for i in text:
        x=alphabet.index(i)-shift
        print(alphabet[x],end="")

direction=input("Type encode to encrypt. Type decode to decrypt: ").lower()
text=input("Type your message: ").lower()
shift=int(input("Type the shift: "))

if direction == "encode":
    encrypt(text,shift)
elif direction == "decode":
    decrypt(text,shift)

