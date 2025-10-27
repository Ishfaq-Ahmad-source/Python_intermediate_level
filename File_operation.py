"""File Operations: Perform Input/Output operations on files to
Read, Write, or Update the data."""

# Read file
file = open("file.txt", "r")
data = file.readline()
print("Reading first line:", data)
file.close()

# Write (overwrite) file
file = open("file.txt", "w")
file.write("Assalam-u-Alaikum, Hi, Namashkar, Pranam")
file.write("\nHi everyone! This is ISHFAQ AHMAD")
file.close()

# Append new data
file = open("file.txt", "a")
file.write("\nHow are you Developer & Scientists")
file.close()
