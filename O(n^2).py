def number_square(num):
    iteration=0
    for i in range(1,num+1):

        for j in range(1,num+1):

            print("*", end=" ")

            iteration = iteration +1

        print("")

    print("the number of iteration are", iteration)

number_square(5)

number_square(4)

number_square(3)