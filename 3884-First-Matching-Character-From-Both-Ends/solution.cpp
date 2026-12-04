class Solution {
public:
    int firstMatchingIndex(string s) {
        int n = s.length();
        for(int i=0;i<n;i++){
            if(i > n - i - 1) return -1;
            if(s[i] == s[n - i - 1]){
                return i;
            }
        }
        return -1;
    }
};