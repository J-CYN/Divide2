# Processing functions

def solve(train_path, left, right):
    # Run as long as left doesn't equal right
    if left < right:
        mid = (left + right) // 2
        # Follows the mergesort style and combines the different inversions
        leftList, inv_left = solve(train_path, left, mid)
        rightList, inv_right = solve(train_path, mid + 1, right)
        mergedList, inv_join = merge(leftList, rightList)
        #Output is collects all the counts of inversions from the left side, right side, and those that occur in the merge step and adds them together 
        return mergedList, (inv_left+inv_right+inv_join)
    # This is the base case where it returns zero inversions and gives the automatically "sorted" value, but in the form of a list.
    return [train_path[left]], 0

def merge(leftList, rightList):
    # I consulted https://www.geeksforgeeks.org/dsa/merge-sort/ for the original structure of a merge sort and to see the structure of its implementations which I then modified
    # This version is modified to handle merging lists instead of using the original list and indexes.
    # This version also counts the inversions which is obviously not typical of an original merge sort implementation.
    # I have written the below, not ctrl+c and ctrl+v, and used the website as a reference for the structure to achieve an O(n*log(n)) time complexity

    #Start with inversions at zero and make a new list that we use to contain the sorted order.
    inversions = 0
    newMergeList = []

    #Grab list lengths
    leftLength = len(leftList)
    rightLength = len(rightList)

    #Define Indexes
    leftIndex = 0
    rightIndex = 0

    # Checks both lists at the start of them and adds the value of the lower one.
    while leftIndex < leftLength and rightIndex < rightLength:
        if leftList[leftIndex] <= rightList[rightIndex]:
            #Typical case of adding the value and increasing the index of the left element
            newMergeList.append(leftList[leftIndex])
            leftIndex += 1
        else:
            #This does the same but for the right, with one notable exception
            #Inversions is added, but not by just one. Instead, we add the number of remaining values in the left list that "should've" been smaller than it, if there was not inversion.
            newMergeList.append(rightList[rightIndex])
            inversions += leftLength - leftIndex
            rightIndex += 1
    
    #Add all remaining left list elements if the right list is done
    while leftIndex < leftLength:
        newMergeList.append(leftList[leftIndex])
        leftIndex += 1
        #Maybe put inversions here

    #Add all remaining right list elements if the left list is done
    while rightIndex < rightLength:
        newMergeList.append(rightList[rightIndex])
        rightIndex += 1
    
    return newMergeList, inversions

# Input Reading
test_cases = int(input())

for t in range(test_cases):
    # read in the queries, all on one line
    tmp = input().split(" ")
    train_path = []
    #Grab Length
    totalNum = int(tmp.pop(0))
    # Handle an empty train test case that previously caused the code to crash
    if totalNum == 0:
        print(0)
        continue
    # Read all the values in the input line and add to list
    while len(tmp) > 0:
        train_path.append(int(tmp.pop(0)))
    # Call recursive solve
    sortedList, inversions = solve(train_path, 0, totalNum-1)
    # Print the inversion count for the test case
    print(inversions)
