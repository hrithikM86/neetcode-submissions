class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        vals = []
        opreators = set(["+", "-", "*", "/"])

        for token in tokens:
            if token not in opreators:
                vals.append(token)

            else:
                token1 = int(vals.pop())
                token2 = int(vals.pop())
                if token == '+':
                    res = token1 + token2
                elif token == '-':
                    res = token2 - token1 
                elif token == '*':
                    res = token1 * token2
                else:
                    res = token2 / token1

                vals.append(res)

        return int(vals[-1])