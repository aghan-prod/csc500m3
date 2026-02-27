# Take the user's input with validation
while True:
    try:
        curtime = float(input("Time now:\n"))
        if curtime < 0 or curtime >= 24:
            print("Time is out of bounds! Use 24 hour time.")
        else:
            break
    except ValueError:
        print("Invalid input, enter a whole value.")

while True:
    try:
        waittime = float(input("Time to wait:\n"))
        if waittime < 0:
            print("Time cannot be negative.")
        else:
            break
    except ValueError:
        print("Invalid input, enter a numeric value.")

# Calculating the new time to display it as Hour:Minute
newtime = (curtime + waittime) % 24
hour = int(newtime)
minute = int((newtime % 1) * 60)

print("The time will be {}:{:02d} in {} hours.".format(hour, minute, waittime))

input("Enter a key to exit...")
