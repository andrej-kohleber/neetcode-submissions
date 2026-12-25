class Solution {
    public List<String> generateParenthesis(int n) {
        List<String> res = new ArrayList<>();
        List<String> cur = new ArrayList<>();
        dfs(0, 0, n, res, cur);
        return res;
    }

    public void dfs(int openCount, int closeCount, int n, List<String> res, List<String> cur) {
        if (cur.size() == (2 * n)) {
            String result = "";
            for (String r : cur) {
                result = result + r;
            }                
            res.add(result);
            return;
        }

        if (openCount < n) {
            cur.add("(");
            dfs(openCount + 1, closeCount, n, res, cur);
            cur.remove(cur.size() - 1);
        }

        if (closeCount < openCount) {
            cur.add(")");
            dfs(openCount, closeCount + 1, n, res, cur);
            cur.remove(cur.size() - 1);
        }
    }
}
