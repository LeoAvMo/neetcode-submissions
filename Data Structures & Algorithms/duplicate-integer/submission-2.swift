class Solution {
    func hasDuplicate(_ nums: [Int]) -> Bool {
        var integers = Set<Int>()
        for num in nums {
            if integers.contains(num) {
                return true
            }
            integers.insert(num)
        }
        return false
    }
}
