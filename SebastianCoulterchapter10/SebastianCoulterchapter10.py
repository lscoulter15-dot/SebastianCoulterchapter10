#Name:Sebastian Coulter
#Assignment:Chapter 10: Design with Classes

""" 
File: student.py 
Resources to manage a student's name and tests scores. 
""" 

import random 

class Student (object): 
    """Represents a student.""" 

    def __init__(self, name, number): 
        self.name = name 
        self.scores = [] 
        for count in range (number): 
            self.scores.append(0) 
 
 
 
    def getName(self): 
        """Returns the student's name.""" 
        return self.name 
 
 
    def setScore(self, i, score): 
        """Resets the ith score, counting from 1.""" 
        self.scores[i - 1] = score 
 
 
    def getScore(self, i): 
        """Resets the ith score, counting from 1.""" 
        return self.scores[i - 1] 
 
 
    def getAverageScore(self): 
        """Returns the average score.""" 
        return sum(self.scores) / len(self.scores) 
 
 
    def getHighScore(self): 
        """Returns the highest score.""" 
        return max(self.scores) 
 
 
    def __str__(self): 
        """Returns the string representation of the student.""" 
        return "Name:" + self.name + "\nScores:" +  " ".join(map(str, self.scores)) 
 
    def __eq__(self, other): 
        return self.name == other.name 
 
    def __lt__(self, other): 
        return self.name < other.name 
 
    def __ge__(self, other): 
        return self.name >= other.name 

   
def main():   
    j= Student ("Jacob", 3)   
    s= Student ("Sam", 5) 

    print (j == s) 
    
    print (j < s) 

    print (j >= s) 

    m= Student ("Michael", 2)   
    g= Student ("Greg", 4) 

    students = [j, s, m, g]   
    random.shuffle(students)   
    students.sort()   
    for student in students:   
        print(student)
        
if __name__ == "__main__": 
    main()