score = [ 80 , 90 , 85 ]
total = 0 
averge = 0


def compare(score , total):

    highest = score[0]
    lowest = score[0]

    for i in score:

        if i > highest:

             highest =  i
             
        if i < lowest:

            lowest = i

        total += i

    averge = total / len(score)

    print(f"Total:{total}")
    print(f"Averge:{averge}")
    print(f"Total sum:{sum(score)}")
    print(f"highest score:{highest}")
    print(f"lowest score::{lowest}")

compare(score , total)
