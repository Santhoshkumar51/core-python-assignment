def calc_positivefeedback(ratings):
    if(len(ratings)==0):
        print("There are no feedbacks from users")
    else:
        cnt=0
        for i in ratings:
            if(i>=4):
                cnt+=1
        feedback_percentage=(cnt/len(ratings))*100
        print(f"Positive Feedback: {round(feedback_percentage,1)}%")
number_of_ratings = int(input("Enter the number of ratings: "))
ratings=[]
for i in range(number_of_ratings):
    rating=int(input(f"Enter rating {i+1} in (1-5): "))
    ratings.append(rating)
calc_positivefeedback(ratings)