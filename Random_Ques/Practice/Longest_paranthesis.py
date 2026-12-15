
def longestValidParentheses(s: str) -> int:
    dp = [0] * len(s)
    max_length = 0

    for i in range(1, len(s)):
        if s[i] == ')':

            # Case 1: ...()
            if s[i - 1] == '(':
                dp[i] = 2 + (dp[i - 2] if i >= 2 else 0)

            # Case 2: ...))
            elif s[i - 1] == ')':
                prev = i - dp[i - 1] - 1

                if prev >= 0 and s[prev] == '(':
                    dp[i] = dp[i - 1] + 2
                    if prev > 0:
                        dp[i] += dp[prev - 1]

            max_length = max(max_length, dp[i])

    return max_length


s = input().strip()

print(longestValidParentheses(s))
