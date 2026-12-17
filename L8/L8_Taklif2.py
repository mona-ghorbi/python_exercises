# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 13:12:54 2026

@author: Mona Ghorbi
"""
 #-----Session 8----Taklif 2------سیستم تحلیل نمرات دانشجویان----------------

def main():
    students_scores = [
     [18, 15, 20, 12, 15],
     [19, 20, 20, 19.5, 21],
     [11.5, 8.5, 9, 7, 10],
     ['a', 12, 9, 11, 10],
     [-12, 12, 9, 11, 10],
     []
    ]
    
    for scores in students_scores:
        try:
            print(f"scores= {scores}")
            print("\n")
            highest_score, lowest_score, average = get_statistics(scores)
            if check_status(average):
                status = 'Passed'
            else:
                status = 'Failed'
        except (TypeError, ValueError) as error:
            print(f"Error: {error}")
        else:
            print(f"Highest score: {highest_score}")
            print(f"lowest score: {lowest_score}")
            print(f"Average: {average}")
            print(f"Status: {status}")
            
        finally:
            print("Analysis finished.")
            print("\n")
#-----------------------------------------
def calculate_average(scores:list):
    '''
    Returns the average score of the input list items 
    
    '''
    if len(scores)==0:
        raise ValueError ("No scores available!")
    for score in scores:
        if not isinstance(score, (int,float)):
            raise TypeError ("All scores must be number")
    for score in scores:
        if score>20 or score<0:
            raise ValueError ("All scores must be between 0 and 20")
    total = 0
    for score in scores:
        total += score
    average = total/len(scores)
    return average    

def get_statistics(scores:list):
    '''
    Returns the maximum, minimum and the average score of the input list items 
    
    '''
    if len(scores)==0:
        raise ValueError ("No scores available!")
    for score in scores:
        if not isinstance(score, (int,float)):
            raise TypeError ("Scores must be number")
    for score in scores:
        if score>20 or score<0:
            raise ValueError ("Scores must be between 0 and 20")
    max_score = max(scores)
    min_score = min(scores)
    average = calculate_average(scores)
    return max_score,min_score,average

def check_status(average:float, passing_score=10):
    '''
    Returns the status of pass/fail of student by true/false 
    
    '''
    if average<passing_score:
        return False
    else:
        return True




main()