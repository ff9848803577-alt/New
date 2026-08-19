# A file contains a word Donkey multple times. you need to write a profram which replace this word with **** by updating the same file

word = "Donkey"

with open("donkey.txt", "r") as f:
    content = f.read()

    contentNew = content.replace(word, "****")

    with open("donkey.txt", "w") as f:
        f.write(contentNew)