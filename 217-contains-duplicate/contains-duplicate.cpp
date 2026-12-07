class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
        set<int> s1;
        for (int i = 0; i < nums.size(); i++){
            if (s1.contains(nums[i])) {
                return true;
            }
            s1.insert(nums[i]);
        }
        return false;
    }   
};