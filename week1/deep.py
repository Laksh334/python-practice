#answer = input("enter the answer:")
# if answer == "forty two" or answer == "42" or answer == "Forty Two" or answer == "FORTY TWO" or answer == "forty-two" or answer == "Forty-Two" or answer == "FORTY-TWO":
#     print("yes")
# else:
#     print("no")

answer = input("What is the answer to the Great Question of Life, the Universe, and Everything? ")
answer = answer.strip().lower()

if answer == "42" or answer == "forty-two" or answer == "forty two":
    print("Yes")
else:
    print("No")