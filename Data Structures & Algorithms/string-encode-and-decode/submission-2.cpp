class Solution {
public:

    string encode(vector<string>& strs) {
        string out = "";
        for (const string& it : strs) {
            out += to_string(it.size()) + "#" + it;
        }
        return out;
    }

    vector<string> decode(string s) {
        vector<string> out;
        string reads = "";
        int i = 0;

        while (i < s.size()) {
            if (s[i] == '#') {
                int length = stoi(reads);
                out.push_back(s.substr(i+1, length));
                i += length+1;
                reads = "";
            } else {
                reads += s[i];
                i += 1;
            }
        }
        return out;
    }
};
