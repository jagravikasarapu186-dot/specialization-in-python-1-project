# --- PART 1: Initialize the file with the Sample Content ---
sample_content = """Coding is basically the computer language used to develop apps, websites, and software. [cite: 1]
Without it, we’d have none of the technology we rely on such as smartphones. [cite: 2]
It all runs on code. [cite: 3]
To put it simply, the code is what tells your computer what to do. [cite: 3]
Computers only understand the concepts of on and off. [cite: 4]
Binary code represents these signals as the digits 1 and 0. [cite: 5]"""

with open('Codingal.txt', 'w') as file:
    file.write(sample_content)

# --- PART 2: Demonstrate Access Modes ---

# 1. READ MODE ('r')
file_read = open('Codingal.txt', 'r')
print("--- Initial Content (Read Mode) ---")
print(file_read.read())
file_read.close()

# 2. WRITE MODE ('w') - This overwrites the existing content
file_write = open('Codingal.txt', 'w')
file_write.write("File in write mode ....\n")
file_write.write("Hi! I am Penguin. I am 1 yr. old.\n")
file_write.close()

# 3. APPEND MODE ('a') - This adds to the existing content
file_append = open('Codingal.txt', 'a')
file_append.write("File in append mode .....\n")
file_append.write("Computer programming languages make binary code manageable. [cite: 5]")
file_append.close()


# --- PART 3: Count the number of lines ---
file = open("Codingal.txt", "r")
counter = 0

# Reading the final version of the file
content = file.read()

# Splitting content into lines and storing them in a list
co_list = content.split("\n")

for i in co_list:
    if i.strip(): # Ensures we only count lines that aren't empty
        counter += 1

print("\n--- Final Project Results ---")
print(f"Total number of lines in the final file: {counter}")

file.close()