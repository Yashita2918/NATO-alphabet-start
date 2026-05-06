import pandas

data = pandas.read_csv("nato_phonetic_alphabet.csv")

# {new_key:new_value for (index, row) in df.iterrows()}
nato_dict = {row.letter: row.code for (index, row) in data.iterrows()}

words = input("Enter your word: ").upper()

def generate_word():
    words = input("Enter your word: ").upper()
    try:
        nato_code = [nato_dict[letter] for letter in words]
    except KeyError:
        print("Sorry, only letters in the alphabet please!")
        generate_word()
    else:
        print(nato_code)


generate_word()


