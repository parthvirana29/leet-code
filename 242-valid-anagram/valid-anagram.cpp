class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.length() != t.length()){
            return false;
        }
        unordered_map<char,int>freq;
        unordered_map<char,int>freq2;
        for (int i = 0; i < s.size(); i++){
            freq[s[i]]++;
            freq2[t[i]]++;
        }
        return freq == freq2;
    }
};