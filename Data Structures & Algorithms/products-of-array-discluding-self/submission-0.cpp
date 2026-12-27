class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        int product = 1;
        int zeros = 0;
        for (int i : nums) {
            if (i == 0) {
                zeros++;
            } else {
                product = product * i;
            }
        }

        vector<int> output;
        for (int num : nums) {
            if (zeros >= 2) {
                output.push_back(0);
            } else if (zeros == 1) {
                output.push_back(num == 0 ? product : 0);
            } else {
                output.push_back(product / num);
            }
        }
        return output;
    }
};
