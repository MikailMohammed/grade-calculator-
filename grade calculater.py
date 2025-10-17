def grade_calculator(scores):
    # Check if the list is empty
    if not scores:
        return "No scores provided"
    
    # Calculate the average
    average = sum(scores) / len(scores)
    
    # Determine the letter grade
    if 90 <= average <= 100:
        grade = 'A'
    elif 80 <= average < 90:
        grade = 'B'
    elif 70 <= average < 80:
        grade = 'C'
    elif 60 <= average < 70:
        grade = 'D'
    else:
        grade = 'F'
    
    return average, grade

# Example:
scores = [80, 80, 78, 92]
avg, letter = grade_calculator(scores)
print(f"Average Score: {avg:.2f}, Letter Grade: {letter}")
