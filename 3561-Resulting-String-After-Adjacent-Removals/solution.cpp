class Solution {
public:
    string resultingString(string s) {
        stack<char> st;
        int n = s.length();
        for(int i=0;i<n;i++){
            if(st.empty()) st.push(s[i]);
            else if (abs(st.top() - s[i]) == 1 || abs(st.top() - s[i]) == 25) {
                st.pop();
            }
            else{
                st.push(s[i]);
            }
        }
        string result = "";
        while (!st.empty()){
            result += st.top();
            st.pop();
        }
        reverse(result.begin(), result.end());
        return result;
    }
};