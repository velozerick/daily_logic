"""
Problem Statement:
Given an array 'nums' of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times. 
You may assume that the majority element always exists in the array.

Example 1:
Input: nums = [3,2,3]
Output: 3

Example 2:
Input: nums = [2,2,1,1,1,2,2]
Output: 2

Constraints:
* n == nums.length
* 1 <= n <= 5 * 10^4
* -10^9 <= nums[i] <= 10^9
"""

def find_majority_element(nums):
    # Write your code here
    
    #Para contar cuantas veces aparece algo , lo mejor es usar diccionarios (Hash map)

    #crear diccionario para llevar la cuenta 
    counts = {}

    #Guardamos cuanto es el minimo de veces que debe aparecer
    minimum = len(nums) // 2
    
    #Recorremos la lista y lo va escribiendo en el diccionario
    for num in nums:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1
        if counts[num] > minimum:
            return num

#DATOS DE ENTRADA

if __name__ == "__main__":

    number_list = [3, 2, 3 ]

    result = find_majority_element(number_list)

    print(f"Numero que más se repite: {result}")