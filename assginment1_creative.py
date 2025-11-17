# assignment 1 creative task
# Name:
# Collaborators:


# Make something visual or textual that prints to the terminal:
# a poster, frame, logo, poem mash-up, emoji tiling, mirrored word art, etc.
#
# You may offer an interactive version that asks users for input.
#
# Minimum Requirements (Undergrads)
# Must use print().
# Use at least two of: input, if/elif/else, f-strings, string slicing/len, or string manipulation.
# Produce a clearly intentional layout (multi-line output using "\n" or repeated prints).
# Include a brief header comment with a 1-sentence concept description.
#
# Graduate Extension (Grads must also include)
# Add a parameterized variation: accept at least two inputs (e.g., title and symbol) from users that materially change the output.
# Include at least one decision making process (e.g., if title is long → heavy border; elif medium → dotted border; else → thin line).
# Demonstrate slicing  or string manipulation (e.g., mirror a word, crop filename base/ext with lengths from input).


# Creative Example:

# title = input("Title: ")
# w = len(title) + 2
# top = "╔" + "═" * w + "╗"
# mid = "║ " + title + " ║"
# bot = "╚" + "═" * w + "╝"
# print(top + "\n" + mid + "\n" + bot)


# --- YOUR CODE GOES BELOW ---

'''
poem, input the name/ piick words based on input
'''

Myname = input("Enter your name: ")
Badname = input("Who hurt you: ")
status = input ("Are you still in contact with this person? (yes/no): ")

line_1 = Myname + " lives a somewhat content life" + "\n"
line_2 = "everything is fine" + "\n"
line_3 = "until " + Badname + " came into life " + "\n"
line_4 = "now " + Myname + " dance with chaos" + "\n"
line_5 = "and " +  "still have yet blocked " + Badname + "\n"
line_6 = "and " + Myname + " blcoked " + Badname + "\n"
line_7 = "so fucking goodbye " + Badname + "\n"
line_8 = "maybe " + Myname + " should beat up " + Badname + " and let go?" + "\n"


if status == 'yes':
    print(line_1 + line_2 + line_3 + line_4 + line_5 + line_8)
else:
    print(line_1 + line_2 + line_3 + line_4 + line_6 + line_7)







