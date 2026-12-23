#include <vector>
#include <unordered_map>
#include <algorithm>
class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> counts;
        // same algorithm
        for (int i : nums) {
            if (counts.contains(i)) {
                counts[i]++;
            } else {
                counts[i] = 1;
            }
        }

        vector<int> keys; // collect keys separately for sorting
        for (auto& [key, value] : counts) {
            keys.push_back(key);
        }

        // sort(start_iterator, end_iterator, comparator)
        sort(keys.begin(), keys.end(), [&counts](int a, int b) {
            // comparator: key a should come before key b if key a has more counts than key b
            return counts.at(a) > counts.at(b);
        });

        keys.resize(k);
        return keys;
    }
};
