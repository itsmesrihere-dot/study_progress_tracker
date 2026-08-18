print("========================= \n STUDY PROGRESS TRACKER \n ======================== \n")
print(" 1. Add topic \n 2. View topic \n 3. Mark topic as completed \n 4. View progress \n 5. Exit\n")
topics =[]
completed_topics=[]
choice = 0
while choice !=5:
    choice = int(input("enter your choice:"))
    if choice == 1:
        topic = input("enter the topic name:")
        topics.append(topic)
        print("topic added succesfully \n")
    elif choice ==2:
        for i in range(len(topics)):
            print(topics[i])
    elif choice ==3:
       print("Enter the topic to be marked as completed \n ")
       for i in range(len(topics)):
         print(i + 1, topics[i])
       topic_number = int(input("Enter topic number: \n"))
       completed_topics.append(topics[topic_number - 1])
       print("Topic marked as completed! \n ")
    elif choice == 4:
       print("completed topics are : ")
       for i in range (len(completed_topics)):
            print(completed_topics[i])
    else:
        print("DONE")

        


