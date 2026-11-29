# Session 8: Strings

# Practical 1: Full Name
name = input("Enter your full name: ")

print("Length:", len(name))
print("Uppercase:", name.upper())
print("First three letters:", name[:3])


# Practical 2: Print Name Backwards
print("Name backwards:", name[::-1])


# Practical 3: Sentence in Small Letters
sentence = input("Enter a sentence: ")

print("Lowercase:", sentence.strip().lower())


# Practical 4: Replace Spaces with Dashes
sentence = input("Enter a sentence: ")

print("Updated sentence:", sentence.replace(" ", "-"))


# Practical 5: Count Letter A
word = input("Enter a word: ")
count = 0

for letter in word:
    if letter.lower() == "a":
        count += 1

print("Letter A appears:", count, "times")


# Practice at Home: Sentence Details
sentence = input("Enter a sentence: ")

print("Length:", len(sentence))
print("Uppercase:", sentence.upper())

if len(sentence) > 0:
    print("First character:", sentence[0])
    print("Last character:", sentence[-1])
else:
    print("No characters entered")
