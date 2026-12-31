class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        // two ways to solve it: sort it and you will know if each word belongs to the same group O(n log n) OR create map for each and if the resulting map is same as any of the existing map it belongs to same group. 
        map<string,int> sorted_map;
        vector <vector<string>> result;

        for (string& s: strs) {
            string sorted_str = s;
            sort(sorted_str.begin(), sorted_str.end());

            auto it = sorted_map.find(sorted_str);
            if (it != sorted_map.end()){
                int idx = it -> second;
                result[idx].push_back(move(s));
            }
            else {
                sorted_map[sorted_str] = result.size();
                result.push_back({move(s)});
                
            }

        }
        return result;
    }
};