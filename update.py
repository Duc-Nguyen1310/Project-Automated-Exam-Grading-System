import re
import pandas as pd
import numpy as np

def openFile():
    answer_key = "B,A,D,D,C,B,D,A,C,C,D,B,A,B,A,C,B,D,A,C,A,A,B,D,D"
    answer_key_list = re.split(r',\s*', answer_key)

    while True:
        filename = input("Enter a class file to grade (i.e. class1 for class1.txt): ")
        if not filename.endswith('.txt'):
            filename += '.txt'
        
        try:
            with open(filename, 'r') as d_file:
                print(f"Successfully opened {filename}")
                lines = d_file.readlines()

                valid_data_row = []
                error_lines = 0

                print("\n**** ANALYZING ****\n")

                for line in lines:
                    line = line.strip()
                    if not line:
                        continue
                    
                    parts_of_line = re.split(r',\s*', line)

                    if len(parts_of_line) != 26:
                        print(f"Invalid line of data: does not contain exactly 26 values:\n {line}")
                        error_lines += 1
                    elif not re.match(r'^N\d{8}', parts_of_line[0]):
                        isValidData = False
                        print(f"Invalid line of data: N# is invalid:\n{line}")
                        error_lines += 1
                    else:
                        valid_data_row.append(parts_of_line)

                # Using pd library to manipulate .txt file
                df = pd.DataFrame(valid_data_row)
                total_lines = len(df)
                IDs = df.iloc[:, 0]         # The IDs are in the first column of the .txt file
                answers_df= df.iloc[:, 1:]  #the scores of students starting from the second index and every rows


                # if (answers_df == answer_key_list): 
                #     correct_answer = True
                # if (answers_df == ""): 
                #     blank_answer = True
                # if not correct_answer and blank_answer:
                #     wrong_answer = True

                # Using vectorization to take every rows of the answers_df to compare with the answer_key_list
                #Return the True or False for each correct, blank, wrong answer
                correct_answer = (answers_df == answer_key_list)
                blank_answer = (answers_df == "")
                wrong_answer = (~correct_answer) & (~blank_answer)

                # Calculate the number of correct answer and wrong answer ( axis = 1 as for rows of correct, wrong answer to count )
                correct_counts = correct_answer.sum(axis = 1)
                wrong_counts = wrong_answer.sum(axis = 1)

                # Calculatte the score from the above number of answers
                student_scores = (correct_counts * 4) + (wrong_counts * -1)

                # Printing the report
                print("\n**** REPORT ****\n")
                print(f"Total valid lines of data: {total_lines}")
                print(f"Total invalid lines of data: {error_lines}\n")

                high_score = (student_scores > 80).sum()
                avg_score = (f"{student_scores.mean():.3f}")
                max_score = (student_scores.max())
                min_score = (student_scores.min())
                range_score = max_score - min_score
                median_score = (f"{student_scores.median():.3f}")

                # Displaying the task
                print(f"Total student with high scores: {high_score}")
                print(f"Mean (average) score: {avg_score}")
                print(f"Highest score: {max_score}")
                print(f"Lowest score: {min_score}")
                print(f"Range of scores: {range_score}")
                print(f"Median score: {median_score}")

                # Initialize the skip's value and the wrong's value in pd file
                skip_value = blank_answer.sum(axis = 0)    # Getting the value for the column
                wrong_value = wrong_answer.sum(axis = 0) 

                # Because the displaying of most question skipped and wrong are acting the same
                def get_most(student_data, total_students):
                    max_val = student_data.max()
                    
                    output_list = []

                    # index  return the column 1, 2, 3,... in the pd file
                    for index, count in student_data.items():
                        if count == max_val:
                            rate = count / total_students
                            output_list.append(f"{index} - {count} - {rate:.3f}")
                    
                    return ", ".join(output_list)
                print(f"Question that most people skip: {get_most(skip_value, total_lines)}")
                print(f"Question that most people answer incorrectly: {get_most(wrong_value, total_lines)}")

                # Concatation new dataframe that include student's ID and student's score
                results_df = pd.concat([IDs, student_scores], axis = 1)
                output_file = filename.replace(".txt", "_grades.txt")

                # Save the data as a .csv file
                results_df.to_csv(output_file, header = False, index = False)
                print(f"Successfully wrote results to {output_file}\n")

                # break


        except FileNotFoundError:
            print("File cannot be found")

if __name__ == "__main__":
    openFile()   