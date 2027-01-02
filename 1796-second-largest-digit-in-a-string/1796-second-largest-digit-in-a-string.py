class Solution(object):
    def secondHighest(self, s):
        l=[]
        for i in s:
            if i.isdigit():
                l.append(int(i))
        a=sorted(set(l))
        if len(a)<2:
            return -1
        else:
            return a[-2]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna