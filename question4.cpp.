
/*
Question 4 – Grade Calculator

A class has:
Homework worth 80%
Final exam worth 20%

Requirements:
Ask the user for their homework average.
Ask the user for their final exam grade.
Calculate the final course percentage.
Determine the letter grade.
Print the final percentage and letter grade.
Print a custom message based on the letter grade.

AI Disclosure: I used AI assistance to understand C++ concepts and help write this code.
*/

#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    double homework;
    double finalExam;
    double finalPercentage;
    char letterGrade;
    string message;

    cout << "Enter homework average: ";
    cin >> homework;

    cout << "Enter final exam grade: ";
    cin >> finalExam;

    finalPercentage = (homework * 0.80) + (finalExam * 0.20);

    if (finalPercentage >= 90) {
        letterGrade = 'A';
        message = "Excellent work!";
    }
    else if (finalPercentage >= 80) {
        letterGrade = 'B';
        message = "Nice work. You finished strong.";
    }
    else if (finalPercentage >= 70) {
        letterGrade = 'C';
        message = "Good job. Keep improving!";
    }
    else if (finalPercentage >= 60) {
        letterGrade = 'D';
        message = "You passed, but keep working hard.";
    }
    else {
        letterGrade = 'F';
        message = "Keep practicing. You can improve!";
    }

    cout << fixed << setprecision(1);

    cout << "\nFinal percentage: " << finalPercentage << endl;
    cout << "Letter grade: " << letterGrade << endl;
    cout << message << endl;

    return 0;
}
