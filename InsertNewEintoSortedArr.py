
def reverse_array(arr): # this is a function with "arr: as a parameter
    n = len(arr)
    #means find the number of elements in the array arr and store that value in the variable n
    for i in range(n // 2):  # Loop only halfway
        #When reversing an array, we need to swap the first element with the last element, the second element with the second-last element, and so on.

        arr[i], arr[n - 1 - i] = arr[n - 1 - i], arr[i]  # Swap elements # [n-1] because n - 1 is the index of the last element
                                                        #As i increases in the loop, n - 1 - i accesses the next element from the end, moving backward in the array.
    return arr  # Return the reversed array



def merge_arrays(arr1,arr2):
    merge_list = sorted(arr1 + arr2)
    return merge_list


def get_input ():
    while True:

        try:

            uinput = input ("Enter numbers separated by spaces: ")
            arr = list(map(int, uinput.split()))  # Convert input to a list of integers
            print ("You have entered: ", arr)
            return arr  # Return the list

        except ValueError:
            print ("Enter Numbers only separated by spaces.Try again.")


def insert_array (user_input, num):
    
    try:
       
        index = int(input(f"Enter the position (0 to {len(user_input)}): "))

        if 0 <= index <= len (user_input):
            user_input.insert(index, num)
            print (user_input)
        else:
            print("Invalid index. Number not inserted.")

    except ValueError:
        print ("Invalid Input.")


def main():
    my_array = [1, 2, 3, 4, 5]
    my_array2 = [6,7,8,9,10]

    print ("List 1: ", my_array)
    print ("List 2: ", my_array2)

    reversed_array = reverse_array(my_array)
    print("Reversed of List 1: ",reversed_array)  # Output: [5, 4, 3, 2, 1]


    reversed_array2 = reverse_array(my_array2)
    print("Reversed of List 2: ",reversed_array2)  # Output: [5, 4, 3, 2, 1]

    merge_list = merge_arrays( reversed_array, reversed_array2)
    print("Merged List 1 and List 2", merge_list)


    user_input = get_input()
    insert_array (merge_list, user_input)


main()  # Directly calling main()
