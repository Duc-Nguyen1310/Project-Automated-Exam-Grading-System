import re

def openFile():

    answer_key = "B,A,D,D,C,B,D,A,C,C,D,B,A,B,A,C,B,D,A,C,A,A,B,D,D"
    answer_key_list = re.split(r',\s*', answer_key)


    while True:
        filename = input("Enter a class file to grade (i.e. class1 for class1.txt): ")

        if not filename.endswith('.txt'):
            filename += '.txt'

        try:
            with open(filename,'r') as d_file:
                print (f"Successfully opened {filename}")

                lines = d_file.readlines()
                total_lines = len(lines)        #Total lines of data stored in data file for 2.1

                error_lines = 0
                correct_answer = []
                valid_data = []
                high_score_count = 0
                avg_score = 0


                #Initialize the list of score
                student_score_list = []

                print("\n**** ANALYZING ****\n")

                # Initialize [0] list for 3.7 anf 3.8 task
                skip_question_count = [0] * 25
                wrong_question_count = [0] * 25


                for line in lines:
                    line = line.strip() #Delete the white space in each line
                    if not line: #Check for blank line in the data file
                        continue

                    parts_of_line = re.split(r',\s*', line)

                    isValidData = True
                    error_mess = ""

                    #Check for legitibility of the data 
                    if len(parts_of_line) != 26:
                        isValidData = False
                        error_mess = (f"Invalid line of data: does not contain exactly 26 values:\n {line}")

                    elif not re.match(r'^N\d{8}', parts_of_line[0]):
                        isValidData = False
                        error_mess = (f"Invalid line of data: N# is invalid:\n{line}")

                    if not isValidData:
                        print(error_mess)
                        print()
                        error_lines += 1
                    else:
                        student_ID = parts_of_line[0]
                        student_answer = parts_of_line[1:]

                        #Initialize the score for each student
                        current_score = 0

                        for i in range(25):  #25 is the number of answer
                            answer = student_answer[i]
                            key = answer_key_list[i]

                            if answer == key:
                                current_score += 4
                            elif answer == "":
                                current_score += 0
                                skip_question_count[i] += 1
                            else:
                                current_score -= 1
                                wrong_question_count[i] += 1
                        valid_data.append(f"{student_ID}, {current_score}")
                        student_score_list.append(current_score)

                        # Task 3.7
                        most_question_skip = max(skip_question_count)
                        results_skip = []

                        if most_question_skip > 0:
                            for i in range(25):
                                if skip_question_count[i] == most_question_skip:
                                    count = skip_question_count[i] 
                                    rate = count / len(student_score_list)

                                    results_skip.append(f"{i+1} - {count} - {rate:.3f}")

                        # Task 3.8
                        most_question_wrong = max(wrong_question_count)
                        results_wrong = []

                        if most_question_wrong:
                            for i in range(25):
                                if wrong_question_count[i] == most_question_wrong:
                                    count_1 = wrong_question_count[i]
                                    rate_1 = count_1 / len(student_score_list)

                                    results_wrong .append(f"{i+1} - {count_1} - {rate_1:.3f}")


                    # print(f"\nFinal Score for this student: {current_score}\n")
                # Printing the none error message
                if error_lines == 0:
                    print("No errors found!")
                        
                print("\n**** REPORT ****\n")
                print(f"Total valid lines of data {total_lines - error_lines}")
                print(f"Total invalid lines of data {error_lines}\n")


                # Calculate and find usinglist
                student_score_list.sort()
                for score in student_score_list:
                    if score > 80:
                        high_score_count += 1
                    avg_score += score
                    max_score = max(student_score_list)
                    min_score = min(student_score_list)
                    range_score = max_score - min_score

                avg_score /= len(student_score_list) 

                # Task 3.1
                print(f"Number of high score student: {high_score_count}")

                # Task 3.2
                print(f"Mean (average) score: {avg_score:.2f}")

                # Task 3.3
                print(f"Highest score: {max_score}")

                # Task 3.4
                print(f"Lowest score: {min_score}")
                

                for i in range(len(student_score_list)):
                    if len(student_answer) % 2 != 0:
                        med_score = student_score_list[len(student_score_list) // 2]
                    else:
                        med_score = (student_score_list[len(student_score_list) / 2 - 1] + student_score_list[len(student_score_list) / 2]) / 2
                
                # Task 3.5
                print(f"Range of scores: {range_score}")

                # Task 3.6
                print(f"Median score: {med_score }" )  
                # print(f"\nList of student's score: {student_score_list}\n")

                # Task 3.7
                print("Question that most people skip: ", ", ".join(results_skip))

                # Task 3.8
                print("Question that most people answer incorrectly: ", ", ".join(results_wrong))
                print()

                    
                # break
                # Create and write to a new output file contains the student ID and student's score
                output_file = filename.replace(".txt", "_grades.txt")
                with open(output_file, 'w') as o_file:
                    for result in valid_data:
                        o_file.write(result + '\n')
                print(f"Successfully make an output file named {output_file}")

        except FileNotFoundError:
            print("File cannot be found")

if __name__ == "__main__":
    openFile()
