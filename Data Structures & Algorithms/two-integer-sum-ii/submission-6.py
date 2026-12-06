from typing import List


class Solution:

  def twoSum(self, numbers: List[int], target: int) -> List[int]:
    left = 0
    right = len(numbers) - 1

    while left < right:
      left_val = numbers[left]
      right_val = numbers[right]
      curr_sum = left_val + right_val

      if curr_sum == target:
        return [left + 1, right + 1]
      if curr_sum > target:
        right -= 1
      else:
        left += 1

    return []