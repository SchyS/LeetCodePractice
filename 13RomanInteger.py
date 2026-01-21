class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        #Create map containing roman numeral characters
        roman_map = {
            'I' : 1,
            'V' : 5,
            'X' : 10, 
            'L' : 50,
            'C' : 100,
            'D' : 500,
            'M' : 1000
        }

        result = 0
        #For each index in the len of s
        for i in range(len(s)):
            #If the index is less than the len(s) and the value is less than the next
            if i < len(s) - 1 and roman_map [s[i]] < roman_map[s[i+1]]:
                #Subtract roman numeral value from result
                result -= roman_map[s[i]]
            #Normal cases of roman numeral value being equal to or more than the value of the next index
            else:
                #Add roman numeral value to the result
                result += roman_map[s[i]]

        return result

#Constructor to call the solution class that creates a new object class
sol = Solution()
print(sol.romanToInt("III"))
print(sol.romanToInt("LVIII"))
print(sol.romanToInt("MCMXCIV"))