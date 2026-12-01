import sys
name = sys.argv[1]
workingdays = int(sys.argv[2])
attend = int(sys.argv[3])
percentage = (attend / workingdays) * 100
if(percentage >= 75):
    print("Minimum attendance requirement met. ")
else:
    print("Minimum attendance requirement not met. ")

print("Name of Employee: ", name)
print("Working Days: ", workingdays)
print("Days Attended: ", attend)
print("Attendance Percentage: ", percentage)