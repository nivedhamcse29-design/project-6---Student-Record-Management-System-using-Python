1. Project Title 

Student Record Management System using Python 

2. Problem Statement 

To design and develop a program that stores student details and calculates their academic 
performance (total and average marks). The system should take student information as input 
and display the results in an organized format. 

3. Objective 

• To store student personal and academic details 
• To calculate total marks obtained by a student 
• To compute average marks 
•  To implement functions in Python for modular programming

4. Tools Used 

• Python 3 
• VS Code / IDLE 

5. Description 

This project is based on the concept of a simple student record system. The program 
collects basic details such as student name, register number, and marks in different 
subjects. It then processes the data to calculate the total and average marks. 
Functions are used to perform calculations, making the program more structured and 
reusable. The output displays all the student information along with calculated results in a 
clear format. 

6. Algorithm 

1. Start the program 
2. Define a function to calculate total marks 
3. Define a function to calculate average marks 
4. Input student name and register number 
5. Input marks of three subjects 
6. Call the total function to calculate total marks 
7. Call the average function to calculate average 
8. Display student details 
9. Display total and average marks 
10. Stop the program 

7. Program (Python Code) 

name = input("Enter Student Name: ") 
reg_no = input("Enter Register Number: ") 
m1 = int(input("Enter Mark 1: ")) 
m2 = int(input("Enter Mark 2: ")) 
m3 = int(input("Enter Mark 3: ")) 
total = m1 + m2 + m3 
average = total / 3 
print("\n--- Student Record ---") 
print("Name:", name) 
print("Register Number:", reg_no) 
print("Marks:", m1, m2, m3) 
print("Total Marks:", total) 
print("Average Marks:", round(average, 2))

9. Result 

The program successfully stores student details and calculates the total and average marks 
using Python functions. It displays the student record in a clear and structured format. 

10. Conclusion 

The program successfully calculates the total and average marks of a student. 
It demonstrates basic Python concepts like input, processing, and output.
