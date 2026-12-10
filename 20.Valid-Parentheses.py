"""
20. Valid Parentheses
Easy
Topics
premium lock icon
Companies
Hint
Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

An input string is valid if:

Open brackets must be closed by the same type of brackets.
Open brackets must be closed in the correct order.
Every close bracket has a corresponding open bracket of the same type.
 

Example 1:

Input: s = "()"

Output: true

Example 2:

Input: s = "()[]{}"

Output: true

Example 3:

Input: s = "(]"

Output: false

Example 4:

Input: s = "([])"

Output: true

Example 5:

Input: s = "([)]"

Output: false

 

Constraints:

1 <= s.length <= 104
s consists of parentheses only '()[]{}'.

"""

class Solution:
    def isValid(self, s: str) -> bool:


        openings = "({["
        closings = ")}]"

        types = {
              "(":["parentheses","opening"],
              ")":["parentheses","closing"],
              "{":["braces","opening"],
              "}":["braces","closing"],
              "[":["brackets","opening"],
              "]":["brackets","closing"]
              }
        
        opening_indexes = {}
        closing_indexes = {}

        new = []

        for i in s:
            new.append(i)

        for i in s:
            if i in openings:
                opening_indexes[f"{i}"] = [s.find(i), types[i], "opened"]
            if i in closings:
                            closing_indexes[f"{i}"] = [s.find(i), types[i]]

   
        if len(opening_indexes) != len(closing_indexes):
            return False

        c = 0
        for a,b in zip(opening_indexes.items(), closing_indexes.items()):
            print(a)
            print(b)
            
    
i = Solution()
i.isValid("([)]")

            

            