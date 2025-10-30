def bubble_sort(arr):
    """
    Bubble sort implementation for a list of integers.
    Sorts the list in ascending order.
    """
    n = len(arr)
    
    # Traverse through all array elements
    for i in range(n):
        # Flag to optimize by checking if any swap occurred
        swapped = False
        
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Swap if the element found is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # If no swapping occurred, array is already sorted
        if not swapped:
            break
    
    return arr


# Example usage
if __name__ == "__main__":
    # Test with a sample list
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print("Original list:", numbers)
    
    sorted_numbers = bubble_sort(numbers.copy())
    print("Sorted list:", sorted_numbers)
    
    # Test with already sorted list
    sorted_list = [1, 2, 3, 4, 5]
    print("\nAlready sorted list:", sorted_list)
    result = bubble_sort(sorted_list.copy())
    print("Result:", result)
    
    # Test with reverse sorted list
    reverse_list = [5, 4, 3, 2, 1]
    print("\nReverse sorted list:", reverse_list)
    result = bubble_sort(reverse_list.copy())
    print("Result:", result)