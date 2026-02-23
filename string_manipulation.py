#sentence from user
sentence = input("Enter a sentence: ")

#original sentence
print("Original:", sentence)

# count of character with spaces
print("Characters (with spaces):", len(sentence))

# count of character without spaces
no_space = sentence.replace(" ", "")
print("Characters (without spaces):", len(no_space))

# split sentence into words
words = sentence.split()

# count total words
print("Words:", len(words))

#uppercase
print("UPPERCASE:", sentence.upper())

#lowercase
print("lowercase:", sentence.lower())

#title case
print("Title Case:", sentence.title())

# printing first word
if len(words) > 0:
    print("First word:", words[0])
else:
    print("First word: None")

# printing last word
if len(words) > 0:
    print("Last word:", words[-1])
else:
    print("Last word: None")

# reversed sentence
print("Reversed:", sentence[::-1])