with open("input.txt", "r") as infile:
    content = infile.read()

# Modify content (convert to uppercase)
modified_content = content.upper()

# Write modified content to output.txt
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File modified successfully. Check output.txt")