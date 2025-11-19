# Write your code here.
#_______________Task 1_______________________________
def greet():
    print("What's up?")
    
greet()


#_______________Task 2_______________________________
def greetName(name):
    print("Hello, " + name + "!")

greetName("Yen")

#________________Task 3________________________________

def calculator(num1, operator, num2):
    
    match operator:
        case '+':
            result = num1 + num2
        case '-':
            result = num1 - num2    
        case '*':
            result = num1 * num2
        case '/':
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
                return
            result = num1/num2

        case _:
            print("Invalid operator. Please +, -, *, or /.")
            return
        
    print(f"{num1} {operator} {num2} = {result}")

calculator(1,'+',4)

#_______________________Task 4_______________________

def data_type_conversion(value, data):
    try:
        match data:
            case "int":
                return int(value)
            case "float":
                return float(value)
            case "str":
                return str(value)
            case _:
                return f"You can't convert {value} into a {data_1}."
    except(ValueError, TypeError):
        return f"You can't convert {value} into a {data_1}."
    
print(data_type_conversion("2193","int"))

#______________________Task 5_____________________________

def grade(*args):
    try:
        get_average= sum(args) / len(args)
        
        if get_average >= 90:
            return "A"
        elif get_average >= 80:
            return "B"
        elif get_average >= 70:
            return "C"
        elif get_average >= 60:
            return "D"
        else:
            return "F"
    except Exception:
        return "Invalid data was provided"

print(grade(55, 90, 85))


#____________________Task 6____________________


def repeat(string, count):
    try:
        word = ""
        for i in range(count):
            word += string
        return word
    except Exception:
        return "Invalid data entered"

print(repeat("banana", 7))


#____________________Task 7__________________________


def student_scores(parameter,**kwargs):
#    try:
       if not kwargs:
           return "Not enough info."
       
       if parameter == "best":
           best_student = max(kwargs,key=kwargs.get)
           return best_student
       
       elif parameter == "mean":
           avg = sum(kwargs.values()) / len(kwargs)
           return avg
       else:
           return "Invalid parameter."
       
    # except Exception:
    #    return "Invalid data provided."
   
print(student_scores("best", John=98, Sarah=82, Mike=92))

#____________________Task 8__________________________

def titleize(string):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]

    words = string.split()
    new_words = []
    
    for index, word in enumerate(words):
        if index == 0 or index == len(words)-1:
            new_words.append(word.capitalize())
        elif word.lower() in little_words:
            new_words.append(word.lower())
        else:
            new_words.append(word.capitalize())
    return " ".join(new_words)

print(titleize("beauty and the beast"))


#_____________________Task 9_________________________

def hangman(secret, guess):
    result = ""
    for char in guess:
        result += char
    else:
        result += "_"
    
    return result 

secret = "alphabet"
guess = "ab"

print(hangman(secret, guess))



#_____________________Task 10_______________________

def pig_latin(sentence):
    vowels = "aeiou"
    words = sentence.split()
    pig_words = []

    for word in words:
        if word[0] in vowels:
            pig_word = word + "ay"
        else:
            i = 0
            while i < len(word) and word[i] not in vowels:
                if word[i] == 'q' and i+1 < len(word) and word[i+1] == 'u':
                    i += 2
                    break
                i += 1
            pig_word = word[i:] + word [:i] + "ay"

        pig_words.append(pig_word)

    return " ".join(pig_words)

print(pig_latin("karaoke rounder mounder"))
