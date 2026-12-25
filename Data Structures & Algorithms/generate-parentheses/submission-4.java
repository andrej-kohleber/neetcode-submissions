class Solution {
    public List<String> generateParenthesis(int n) {
        List<String> res = new ArrayList<>();        
        dfs(0, 0, n, res, new StringBuilder(n * 2));
        return res;
    }

    public void dfs(int openCount, int closeCount, int n, List<String> res, StringBuilder cur) {
        if (cur.length() == (2 * n)) {            
            res.add(cur.toString());
            return;
        }

        if (openCount < n) {
            cur.append('(');
            dfs(openCount + 1, closeCount, n, res, cur);
            cur.deleteCharAt(cur.length() - 1);
        }

        if (closeCount < openCount) {
            cur.append(')');
            dfs(openCount, closeCount + 1, n, res, cur);
            cur.deleteCharAt(cur.length() - 1);
        }
    }
}
