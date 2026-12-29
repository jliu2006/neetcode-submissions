#include <unordered_set>
class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        unordered_set<int> unique;
        for (int num : nums) {
            unique.insert(num);
        }

        int longest = 0;
        for (int num : unique) {
            if (!unique.contains(num - 1)) {
                // start of the sequence
                int length = 1;
                while (unique.contains(num + length)) {
                    length += 1;
                }
                longest = max(longest, length);
            }
        }
        return longest;
    }
};
