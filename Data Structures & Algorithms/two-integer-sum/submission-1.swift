class Solution {
    func twoSum(_ nums: [Int], _ target: Int) -> [Int] {
        var dict = Dictionary<Int, [Int]>()
        for (i, num) in nums.enumerated() {
            if dict[num] == nil {
                dict[num] = []
                dict[num]!.append(i)
            }
            else {
                dict[num]!.append(i)
            }
        }
        
        for (i, num) in nums.enumerated() {
            var toSearch = target - num
            
            if dict[toSearch] == nil {
                continue
            } else {
                // Check if duplicates
                if toSearch == num {
                    if dict[toSearch]!.count > 1 {
                        return[dict[toSearch]![0], dict[toSearch]![1]] // Duplicates exist
                    } else{
                        continue    // Duplicates don't exist
                    }
                } else {    // There's no duplicate
                    return [i, dict[toSearch]![0]]
                }
            }
        }
        return []
    }
}
