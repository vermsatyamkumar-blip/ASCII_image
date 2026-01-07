for i in range(4):                  # row loop
    for j in range(70):             # column loop

        # Row 1
        if i == 0:
            print(".", end="")

        # Row 2
        elif i == 1:
            if 35 <= j <= 42:
                if j == 35:
                    print("=", end="")
                elif j == 36 or j == 37:
                    print("*", end="")
                elif j == 38:
                    print("#", end="")
                elif j == 39 or j == 40:
                    print("*", end="")
                elif j == 41:
                    print("+", end="")
                elif j == 42:
                    print("=", end="")
            elif j == 43:
                print("-", end="")
            elif j == 44:
                print(":", end="")
            else:
                print(".", end="")

        # Row 3
        elif i == 2:
            if 29 <= j <= 47:
                if j == 29 or j == 30:
                    print(":", end="")
                elif 31 <= j <= 33:
                    print("+", end="")
                elif j == 34:
                    print("*", end="")
                elif 35 <= j <= 44:
                    print("#", end="")
                elif j == 45:
                    print("*", end="")
            else:
                print(".", end="")

        # Row 4
        elif i == 3:
            if 26 <= j <= 48:
                if j == 26 or j == 27:
                    print(":", end="")
                elif j == 28:
                    print("=", end="")
                elif j == 29:
                    print("*", end="")
                elif j == 30 or j == 31:
                    print("#", end="")
                elif j == 32 or j == 33:
                    print("%", end="")
                elif 34 <= j <= 42:
                    print("#", end="")
                elif 43 <= j <= 46:
                    print("%", end="")
                elif j == 47:
                    print("*", end="")
            else:
                print(".", end="")

    print()   # new line after each row
for i in range(3):                 # row loop
    for j in range(70):            # column loop

        # Row 1
        if i == 0:
            if 24 <= j <= 51:
                if j == 24:
                    print("-", end="")
                elif j == 25:
                    print("+", end="")
                elif j == 26 or j == 27:
                    print("*", end="")
                elif 28 <= j <= 31:
                    print("#", end="")
                elif 32 <= j <= 36:
                    print("%", end="")
                elif 37 <= j <= 44:
                    print("#", end="")
                elif j == 45 or j == 46:
                    print("%", end="")
                elif j == 47 or j == 48:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 2
        elif i == 1:
            if 22 <= j <= 51:
                if j == 22:
                    print("-", end="")
                elif j == 23:
                    print("*", end="")
                elif j == 24 or j == 25:
                    print("#", end="")
                elif 26 <= j <= 30:
                    print("*", end="")
                elif j == 31 or j == 32:
                    print("#", end="")
                elif 33 <= j <= 38:
                    print("%", end="")
                elif 39 <= j <= 45:
                    print("#", end="")
                elif j == 46:
                    print("%", end="")
                elif j == 47:
                    print("-", end="")
            else:
                print(".", end="")

        # Row 3
        elif i == 2:
            if 21 <= j <= 51:
                if j == 21:
                    print("=", end="")
                elif 22 <= j <= 25:
                    print("*", end="")
                elif 26 <= j <= 28:
                    print("#", end="")
                elif 29 <= j <= 31:
                    print("*", end="")
                elif j == 32 or j == 33:
                    print("#", end="")
                elif 34 <= j <= 41:
                    print("%", end="")
                elif j == 42:
                    print("#", end="")
                elif j == 43:
                    print("%", end="")
                elif j == 44:
                    print("#", end="")
                elif j == 45 or j == 46:
                    print("%", end="")
                elif j == 47:
                    print("#", end="")
                elif j == 48:
                    print(":", end="")
            else:
                print(".", end="")

    print()
for i in range(4):                 # row loop
    for j in range(70):            # column loop

        # Row 1
        if i == 0:
            if 20 <= j <= 46:
                if j == 20:
                    print("=", end="")
                elif j == 21:
                    print("*", end="")
                elif 22 <= j <= 28:
                    print("+", end="")
                elif 29 <= j <= 34:
                    print("*", end="")
                elif 35 <= j <= 40:
                    print("#", end="")
                elif j == 41:
                    print("*", end="")
                elif 42 <= j <= 45:
                    print("#", end="")
                elif 46 <= j <= 47:
                    print("%", end="")
                elif j == 48:
                    print("*", end="")
            else:
                print(".", end="")

        # Row 2
        elif i == 1:
            if 19 <= j <= 46:
                if j == 19:
                    print("-", end="")
                elif j == 20:
                    print("*", end="")
                elif j == 21:
                    print("=", end="")
                elif 22 <= j <= 23:
                    print("-", end="")
                elif j == 24:
                    print(":", end="")
                elif 25 <= j <= 28:
                    print("-", end="")
                elif 29 <= j <= 34:
                    print("-", end="")
                elif 35 <= j <= 38:
                    print("=", end="")
                elif j == 39:
                    print("+", end="")
                elif 40 <= j <= 42:
                    print("*", end="")
                elif 43 <= j <= 47:
                    print("#", end="")
                elif j == 48:
                    print("-", end="")
            else:
                print(".", end="")

        # Row 3
        elif i == 2:
            if 19 <= j <= 46:
                if j == 19:
                    print("+", end="")
                elif j == 20:
                    print("=", end="")
                elif j == 21:
                    print("-", end="")
                elif 22 <= j <= 24:
                    print(":", end="")
                elif 25 <= j <= 33:
                    print(".", end="")
                elif 34 <= j <= 36:
                    print(":", end="")
                elif 37 <= j <= 39:
                    print("-", end="")
                elif 40 <= j <= 41:
                    print("=", end="")
                elif j == 42:
                    print("+", end="")
                elif 43 <= j <= 44:
                    print("*", end="")
                elif 45 <= j <= 48:
                    print("#", end="")
                elif j == 49:
                    print("+", end="")
            else:
                print(".", end="")

        # Row 4
        elif i == 3:
            if 18 <= j <= 46:
                if j == 18:
                    print("-", end="")
                elif j == 19:
                    print("+", end="")
                elif j == 20:
                    print("-", end="")
                elif 21 <= j <= 23:
                    print(":", end="")
                elif 24 <= j <= 34:
                    print(".", end="")
                elif 35 <= j <= 40:
                    print(":", end="")
                elif j == 41:
                    print("-", end="")
                elif j == 42:
                    print("=", end="")
                elif j == 43:
                    print("+", end="")
                elif 44 <= j <= 45:
                    print("*", end="")
                elif 46 <= j <= 49:
                    print("#", end="")
                elif j == 50:
                    print(":", end="")
            else:
                print(".", end="")

    print()   # next line
for i in range(5):                  # row loop
    for j in range(70):             # column loop

        # Row 1
        if i == 0:
            if 18 <= j <= 46:
                if j == 18:
                    print("-", end="")
                elif j == 19:
                    print("=", end="")
                elif 20 <= j <= 22:
                    print(":", end="")
                elif 23 <= j <= 35:
                    print(".", end="")
                elif 36 <= j <= 39:
                    print(":", end="")
                elif 40 <= j <= 42:
                    print("-", end="")
                elif j == 43:
                    print("=", end="")
                elif j == 44:
                    print("+", end="")
                elif 45 <= j <= 46:
                    print("*", end="")
                elif 47 <= j <= 49:
                    print("#", end="")
                elif j == 50:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 2
        elif i == 1:
            if 18 <= j <= 46:
                if j == 18:
                    print("-", end="")
                elif j == 19:
                    print("=", end="")
                elif 20 <= j <= 23:
                    print(":", end="")
                elif 24 <= j <= 35:
                    print(".", end="")
                elif 36 <= j <= 39:
                    print(":", end="")
                elif 40 <= j <= 42:
                    print("-", end="")
                elif 43 <= j <= 45:
                    print("=", end="")
                elif j == 46:
                    print("+", end="")
                elif j == 47:
                    print("*", end="")
                elif 48 <= j <= 49:
                    print("#", end="")
                elif j == 50:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 3
        elif i == 2:
            if 18 <= j <= 45:
                if j == 18:
                    print(":", end="")
                elif j == 19:
                    print("-", end="")
                elif 20 <= j <= 22:
                    print(":", end="")
                elif 23 <= j <= 36:
                    print(".", end="")
                elif 37 <= j <= 38:
                    print(":", end="")
                elif 39 <= j <= 43:
                    print("-", end="")
                elif 44 <= j <= 46:
                    print("=", end="")
                elif j == 47:
                    print("*", end="")
                elif 48 <= j <= 49:
                    print("#", end="")
            else:
                print(".", end="")

        # Row 4
        elif i == 3:
            if 19 <= j <= 56:
                if 19 <= j <= 23:
                    print("-", end="")
                elif j == 24:
                    print(":", end="")
                elif 25 <= j <= 31:
                    print(".", end="")
                elif j == 32:
                    print(":", end="")
                elif 33 <= j <= 34:
                    print("-", end="")
                elif 35 <= j <= 42:
                    print("=", end="")
                elif 43 <= j <= 44:
                    print("-", end="")
                elif j == 45:
                    print("=", end="")
                elif j == 46:
                    print("*", end="")
                elif j == 47:
                    print("#", end="")
                elif j == 48:
                    print("+", end="")
                elif j == 49:
                    print("-", end="")
                elif j == 50:
                    print("=", end="")
                elif j == 51:
                    print("-", end="")
            else:
                print(".", end="")

        # Row 5
        elif i == 4:
            if 19 <= j <= 56:
                if 19 <= j <= 22:
                    print("-", end="")
                elif 23 <= j <= 26:
                    print("=", end="")
                elif j == 27:
                    print("-", end="")
                elif j == 28:
                    print(":", end="")
                elif 29 <= j <= 31:
                    print(".", end="")
                elif j == 32:
                    print(":", end="")
                elif j == 33:
                    print("-", end="")
                elif j == 34:
                    print("=", end="")
                elif j == 35:
                    print("+", end="")
                elif j == 36:
                    print("+", end="")
                elif j == 37:
                    print("=", end="")
                elif 38 <= j <= 40:
                    print("-", end="")
                elif 41 <= j <= 43:
                    print("=", end="")
                elif 44 <= j <= 46:
                    print("-", end="")
                elif j == 47:
                    print("=", end="")
                elif j == 48:
                    print("+", end="")
                elif j == 49:
                    print("*", end="")
                elif j == 50:
                    print("=", end="")
                elif 51 <= j <= 53:
                    print("-", end="")
            else:
                print(".", end="")

    print()   # next line
for i in range(6):                     # row loop
    for j in range(70):                # column loop

        # Row 1
        if i == 0:
            if 19 <= j <= 50:
                if j == 19:
                    print(":", end="")
                elif j == 20:
                    print("-", end="")
                elif j == 21:
                    print("=", end="")
                elif 22 <= j <= 24:
                    print("+", end="")
                elif 25 <= j <= 26:
                    print("*", end="")
                elif j == 27:
                    print("+", end="")
                elif j == 28:
                    print("-", end="")
                elif 29 <= j <= 30:
                    print(".", end="")
                elif j == 31:
                    print(":", end="")
                elif j == 32:
                    print("-", end="")
                elif j == 33:
                    print("=", end="")
                elif 34 <= j <= 35:
                    print("+", end="")
                elif 36 <= j <= 39:
                    print("*", end="")
                elif j == 40:
                    print("+", end="")
                elif j == 41:
                    print("=", end="")
                elif j == 42:
                    print("-", end="")
                elif j == 43:
                    print(":", end="")
                elif 44 <= j <= 45:
                    print("-", end="")
                elif j == 46:
                    print("=", end="")
                elif j == 47:
                    print("+", end="")
                elif j == 48:
                    print("=", end="")
                elif j == 49:
                    print("-", end="")
                elif j == 50:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 2
        elif i == 1:
            if 20 <= j <= 48:
                if 20 <= j <= 21:
                    print(":", end="")
                elif j == 22:
                    print("=", end="")
                elif 23 <= j <= 24:
                    print("+", end="")
                elif j == 25:
                    print("*", end="")
                elif j == 26:
                    print("+", end="")
                elif j == 27:
                    print("-", end="")
                elif j == 28:
                    print(":", end="")
                elif 29 <= j <= 30:
                    print(".", end="")
                elif j == 31:
                    print(":", end="")
                elif j == 32:
                    print("-", end="")
                elif j == 33:
                    print(":", end="")
                elif j == 34:
                    print("-", end="")
                elif j == 35:
                    print(":", end="")
                elif 36 <= j <= 38:
                    print("=", end="")
                elif j == 39:
                    print("-", end="")
                elif j == 40:
                    print(":", end="")
                elif 41 <= j <= 42:
                    print(".", end="")
                elif j == 43:
                    print(":", end="")
                elif 44 <= j <= 45:
                    print("-", end="")
                elif j == 46:
                    print("=", end="")
                elif j == 47:
                    print("-", end="")
                elif 48 <= j <= 50:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 3
        elif i == 2:
            if 20 <= j <= 49:
                if j == 20:
                    print(":", end="")
                elif 21 <= j <= 23:
                    print(".", end="")
                elif 24 <= j <= 25:
                    print(":", end="")
                elif 26 <= j <= 28:
                    print(".", end="")
                elif j == 29:
                    print(":", end="")
                elif 30 <= j <= 32:
                    print(":", end="")
                elif 33 <= j <= 40:
                    print(".", end="")
                elif 41 <= j <= 42:
                    print(":", end="")
                elif j == 43:
                    print("-", end="")
                elif 44 <= j <= 46:
                    print("=", end="")
                elif 47 <= j <= 49:
                    print("-", end="")
            else:
                print(".", end="")

        # Row 4
        elif i == 3:
            if 20 <= j <= 52:
                if 20 <= j <= 21:
                    print(":", end="")
                elif 22 <= j <= 27:
                    print(".", end="")
                elif j == 28:
                    print(":", end="")
                elif 29 <= j <= 30:
                    print(".", end="")
                elif j == 31:
                    print("-", end="")
                elif j == 32:
                    print(":", end="")
                elif 33 <= j <= 38:
                    print(".", end="")
                elif 39 <= j <= 40:
                    print(":", end="")
                elif j == 41:
                    print("-", end="")
                elif 42 <= j <= 45:
                    print("=", end="")
                elif 46 <= j <= 47:
                    print("-", end="")
                elif j == 48:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 5
        elif i == 4:
            if 20 <= j <= 50:
                if 20 <= j <= 22:
                    print(":", end="")
                elif 23 <= j <= 26:
                    print(".", end="")
                elif 27 <= j <= 30:
                    print(":", end="")
                elif 31 <= j <= 33:
                    print("-", end="")
                elif 34 <= j <= 35:
                    print(":", end="")
                elif 36 <= j <= 38:
                    print(".", end="")
                elif 39 <= j <= 41:
                    print(":", end="")
                elif 42 <= j <= 43:
                    print("-", end="")
                elif 44 <= j <= 47:
                    print("=", end="")
                elif 48 <= j <= 49:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 6
        elif i == 5:
            if 21 <= j <= 49:
                if 21 <= j <= 25:
                    print(":", end="")
                elif 26 <= j <= 27:
                    print(".", end="")
                elif 28 <= j <= 30:
                    print(":", end="")
                elif 31 <= j <= 33:
                    print("-", end="")
                elif 34 <= j <= 41:
                    print(":", end="")
                elif 42 <= j <= 43:
                    print("-", end="")
                elif 44 <= j <= 46:
                    print("=", end="")
                elif 47 <= j <= 48:
                    print("-", end="")
                elif j == 49:
                    print(":", end="")
            else:
                print(".", end="")

    print()   # move to next line
for i in range(5):                  # row loop
    for j in range(70):             # column loop

        # Row 1
        if i == 0:
            if 22 <= j <= 49:
                if j == 22:
                    print("-", end="")
                elif 23 <= j <= 35:
                    print(":", end="")
                elif j == 36:
                    print("-", end="")
                elif 37 <= j <= 39:
                    print(":", end="")
                elif 40 <= j <= 42:
                    print("-", end="")
                elif 43 <= j <= 45:
                    print("=", end="")
                elif j == 46:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 2
        elif i == 1:
            if 22 <= j <= 49:
                if j == 22:
                    print(":", end="")
                elif j == 23:
                    print("-", end="")
                elif 24 <= j <= 25:
                    print(":", end="")
                elif j == 26:
                    print("-", end="")
                elif 27 <= j <= 28:
                    print("=", end="")
                elif 29 <= j <= 30:
                    print("-", end="")
                elif 31 <= j <= 32:
                    print("=", end="")
                elif j == 33:
                    print("+", end="")
                elif j == 34:
                    print("=", end="")
                elif j == 35:
                    print("-", end="")
                elif 36 <= j <= 38:
                    print(":", end="")
                elif 39 <= j <= 41:
                    print("-", end="")
                elif j == 42:
                    print("=", end="")
                elif j == 43:
                    print("+", end="")
                elif j == 44:
                    print("=", end="")
                elif j == 45:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 3
        elif i == 2:
            if 23 <= j <= 48:
                if j == 23:
                    print(":", end="")
                elif j == 24:
                    print("-", end="")
                elif j == 25:
                    print(":", end="")
                elif 26 <= j <= 27:
                    print(".", end="")
                elif j == 28:
                    print(":", end="")
                elif 29 <= j <= 32:
                    print("-", end="")
                elif j == 33:
                    print("=", end="")
                elif j == 34:
                    print("-", end="")
                elif 35 <= j <= 38:
                    print(":", end="")
                elif 39 <= j <= 40:
                    print("-", end="")
                elif 41 <= j <= 42:
                    print("=", end="")
                elif j == 43:
                    print("+", end="")
                elif 44 <= j <= 45:
                    print("=", end="")
                elif j == 46:
                    print("-", end="")
            else:
                print(".", end="")

        # Row 4
        elif i == 3:
            if 24 <= j <= 47:
                if j == 24:
                    print(":", end="")
                elif j == 25:
                    print("-", end="")
                elif 26 <= j <= 27:
                    print(":", end="")
                elif 28 <= j <= 32:
                    print(".", end="")
                elif 33 <= j <= 37:
                    print(":", end="")
                elif 38 <= j <= 39:
                    print("-", end="")
                elif j == 40:
                    print("=", end="")
                elif 41 <= j <= 42:
                    print("+", end="")
                elif j == 43:
                    print("=", end="")
                elif j == 44:
                    print("-", end="")
                elif j == 45:
                    print("=", end="")
                elif j == 46:
                    print("-", end="")
            else:
                print(".", end="")

        # Row 5
        elif i == 4:
            if 26 <= j <= 48:
                if j == 26:
                    print(":", end="")
                elif j == 27:
                    print("-", end="")
                elif 28 <= j <= 29:
                    print(":", end="")
                elif 30 <= j <= 32:
                    print(".", end="")
                elif 33 <= j <= 34:
                    print(":", end="")
                elif 35 <= j <= 36:
                    print("-", end="")
                elif 37 <= j <= 38:
                    print("=", end="")
                elif 39 <= j <= 40:
                    print("+", end="")
                elif j == 41:
                    print("=", end="")
                elif 42 <= j <= 46:
                    print("-", end="")
            else:
                print(".", end="")

    print()   # move to next line
for i in range(4):                  # row loop
    for j in range(70):             # column loop

        # Row 1
        if i == 0:
            if 28 <= j <= 52:
                if j == 28:
                    print(":", end="")
                elif 29 <= j <= 32:
                    print("-", end="")
                elif 33 <= j <= 34:
                    print("=", end="")
                elif 35 <= j <= 38:
                    print("+", end="")
                elif j == 39:
                    print("=", end="")
                elif 40 <= j <= 46:
                    print("-", end="")
                elif j == 47:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 2
        elif i == 1:
            if 29 <= j <= 53:
                if j == 29:
                    print(":", end="")
                elif 30 <= j <= 31:
                    print("-", end="")
                elif 32 <= j <= 36:
                    print("=", end="")
                elif 37 <= j <= 39:
                    print("-", end="")
                elif 40 <= j <= 42:
                    print(":", end="")
                elif 43 <= j <= 47:
                    print("-", end="")
                elif j == 48:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 3
        elif i == 2:
            if 28 <= j <= 52:
                if 28 <= j <= 35:
                    print(":", end="")
                elif j == 36:
                    print("-", end="")
                elif 37 <= j <= 42:
                    print(":", end="")
                elif 43 <= j <= 44:
                    print("-", end="")
                elif j == 45:
                    print(":", end="")
                elif 46 <= j <= 48:
                    print("-", end="")
                elif j == 49:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 4
        elif i == 3:
            if 9 <= j <= 56:
                if j == 9:
                    print("=", end="")
                elif j == 10:
                    print("+", end="")
                elif 11 <= j <= 13:
                    print("=", end="")
                elif 14 <= j <= 25:
                    print("-", end="")
                elif 26 <= j <= 29:
                    print(":", end="")
                elif 30 <= j <= 39:
                    print(".", end="")
                elif 40 <= j <= 47:
                    print(":", end="")
                elif 48 <= j <= 49:
                    print("-", end="")
                elif 50 <= j <= 52:
                    print(":", end="")
            else:
                print(".", end="")

    print()   # next line
for i in range(7):                      # row loop
    for j in range(70):                 # column loop

        # Row 1
        if i == 0:
            if 8 <= j <= 55:
                if j == 8:
                    print("+", end="")
                elif 9 <= j <= 23:
                    print("%", end="")
                elif j == 24:
                    print("#", end="")
                elif j == 25:
                    print("=", end="")
                elif 26 <= j <= 28:
                    print(":", end="")
                elif j == 29:
                    print("-", end="")
                elif 30 <= j <= 31:
                    print(":", end="")
                elif 32 <= j <= 39:
                    print(".", end="")
                elif 40 <= j <= 51:
                    print(":", end="")
                elif j == 52:
                    print("-", end="")
                elif j == 53:
                    print("+", end="")
                elif j == 54:
                    print("#", end="")
                elif j == 55:
                    print("*", end="")
                elif j == 56:
                    print("+", end="")
                elif j == 57:
                    print("=", end="")
                elif j == 58:
                    print("-", end="")
                elif 59 <= j <= 60:
                    print(":", end="")
            else:
                print(".", end="")

        # Row 2
        elif i == 1:
            if 7 <= j <= 69:
                if j == 7:
                    print("-", end="")
                elif 8 <= j <= 24:
                    print("%", end="")
                elif 25 <= j <= 30:
                    print("#", end="")
                elif 31 <= j <= 41:
                    print("*", end="")
                elif 42 <= j <= 49:
                    print("+", end="")
                elif 50 <= j <= 52:
                    print("*", end="")
                elif 53 <= j <= 58:
                    print("%", end="")
                elif 59 <= j <= 60:
                    print("#", end="")
                elif 61 <= j <= 62:
                    print("*", end="")
                elif 63 <= j <= 65:
                    print("+", end="")
                elif 66 <= j <= 68:
                    print("=", end="")
                elif j == 69:
                    print("-", end="")
            else:
                print(".", end="")

        # Row 3
        elif i == 2:
            if 6 <= j <= 69:
                if j == 6:
                    print(":", end="")
                elif j == 7:
                    print("#", end="")
                elif 8 <= j <= 69:
                    print("%", end="")
            else:
                print(".", end="")

        # Row 4
        elif i == 3:
            if 6 <= j <= 69:
                if j == 6:
                    print("+", end="")
                elif 7 <= j <= 69:
                    print("%", end="")
            else:
                print(".", end="")

        # Row 5
        elif i == 4:
            if 5 <= j <= 69:
                if j == 5:
                    print(":", end="")
                elif j == 6:
                    print("*", end="")
                elif 7 <= j <= 65:
                    print("%", end="")
                elif j == 66:
                    print("#", end="")
                elif j == 67:
                    print("*", end="")
                elif j == 68:
                    print("#", end="")
                elif j == 69:
                    print("%", end="")
            else:
                print(".", end="")

        # Row 6
        elif i == 5:
            if 4 <= j <= 69:
                if 4 <= j <= 5:
                    print(":", end="")
                elif j == 6:
                    print("#", end="")
                elif 7 <= j <= 64:
                    print("%", end="")
                elif j == 65:
                    print("*", end="")
                elif j == 66:
                    print("-", end="")
                elif j == 67:
                    print(":", end="")
                elif j == 68:
                    print("-", end="")
                elif j == 69:
                    print("=", end="")
            else:
                print(".", end="")

        # Row 7
        elif i == 6:
            if 3 <= j <= 69:
                if j == 3:
                    print(":", end="")
                elif j == 4:
                    print(".", end="")
                elif j == 5:
                    print(":", end="")
                elif j == 6:
                    print("#", end="")
                elif 7 <= j <= 63:
                    print("%", end="")
                elif j == 64:
                    print("#", end="")
                elif j == 65:
                    print("-", end="")
                elif 66 <= j <= 69:
                    print(":", end="")
            else:
                print(".", end="")

    print()   # next line
