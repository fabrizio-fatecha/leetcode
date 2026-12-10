"""
67. Add Binary
Easy
Topics
premium lock icon
Companies
Given two binary strings a and b, return their sum as a binary string.

 

Example 1:

Input: a = "11", b = "1"
Output: "100"
Example 2:

Input: a = "1010", b = "1011"
Output: "10101"
 

Constraints:

1 <= a.length, b.length <= 104
a and b consist only of '0' or '1' characters.
Each string does not contain leading zeros except for the zero itself.
 

what does a sum have

it adds two components to three components to return certain value
by using one operation.

for the next operation we must pass the reminder value

remainder
sum = a + b + remainder

"""

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        return
    
    def sum(a:int , b:int):
        """
        0 + 0 = 0
        0 + 1 = 1
        1 + 0 = 1
        1 + 1 = 10
        """
        if a == 0 and b == 0:
            return 0
        if a == 0 and b == 1:
            return 1
        if a == 1 and b == 0:
            return 1
        if a == 1 and b == 1:
            return 10

i = Solution()
i.addBinary("1011","0110")