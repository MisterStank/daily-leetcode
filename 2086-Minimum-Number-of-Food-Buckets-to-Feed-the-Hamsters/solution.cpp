class Solution {
public:
    int minimumBuckets(string hamsters) {
        int n = hamsters.length();
        vector<bool> food(n, false);
        int count = 0;
        for(int i=0;i<n;i++){
            if(hamsters[i] == 'H'){
                if((i+1 < n && food[i+1]) || (i > 0 && food[i-1])) continue;
                if(i+1 < n && hamsters[i+1] == '.'){
                    food[i+1] = true;
                    count += 1;
                }
                else if(i > 0 && hamsters[i-1] == '.'){
                    food[i-1] = true;
                    count += 1;
                }
                else return -1;
            }
        }
        return count;
    }
};