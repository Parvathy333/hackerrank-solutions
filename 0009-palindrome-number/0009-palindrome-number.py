class Solution(object):
    def isPalindrome(self, x):
        s=str(x)
        r=s[::-1]
        if r==s:
            return True
        else:
            return False
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna