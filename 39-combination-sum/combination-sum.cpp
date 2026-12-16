class Solution {
public:
int n;
vector<vector<int>> res;
void solve(vector<int>& candidates, int target,int ind, vector<int> tem){
    if(target == 0){
        res.push_back(tem);
        return;
    }
    if(ind == n || target < 0) return;
    tem.push_back(candidates[ind]);
    solve(candidates,target - candidates[ind], ind, tem);
    tem.pop_back();
    solve(candidates,target,ind+1,tem);
    return;
}
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        n = candidates.size();
        vector<int> tem;
        solve(candidates,target,0,tem);
        return res;
    }
};