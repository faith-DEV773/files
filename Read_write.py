# File Read & Write Challenge

# Read from an existing file
with open("input.txt", "r") as infile:
    content = infile.read()

# Modify the content (example: uppercase)
modified_content = content.upper()

# Write to a new file
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("Modified content written to output.txt ✅")
