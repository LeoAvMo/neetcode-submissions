class Solution {
    func isAnagram(_ s: String, _ t: String) -> Bool {

    func createDict(_ string: String) -> Dictionary<Character, Int> {
        var dict = Dictionary<Character, Int>()
        for char in string {
            if dict.contains(where: { $0.key == char }) {
                dict[char]! += 1
            } else {
                dict[char] = 1
            }
        }
        return dict
    }
    
    var sDict = createDict(s)
    var tDict = createDict(t)
    
    
    return sDict == tDict
    }
}
