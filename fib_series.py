def fib_series(nterms):
    # first two terms
    n1, n2 = 0, 1
    count = 0
    while count < nterms:
        print(n1)
        nth = n1 + n2
        # update values
        n1 = n2
        n2 = nth
        count += 1

        nterms = int(input("how many terms? "))

        # check if the number of terms is valid
        if nterms <= 0:
            print("please enter a positive integer")
        elif nterms == 1:
            print("fibonacci sequence upto",nterms,":")
            fib_series(nterms)
        else:
            print("fibonacci sequence:")
            fib_series(nterms)
            