# Write Content to a File

file = open("sample.txt", "w")

file.write("Hello, this is my first file handling program in Python.\n")
file.write("Python makes file handling easy.")

file.close()

print("Content written successfully.")