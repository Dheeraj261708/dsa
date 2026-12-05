class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []

        for ch in s:
            if stack:
                top = stack[-1]
                diff = abs(ord(top) - ord(ch))
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(ch)

        return "".join(stack)