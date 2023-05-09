"""Two-pointer technique exercises."""
from typing import List, Optional, Tuple


def two_sum_sorted(arr: List[int], target: int) -> Optional[Tuple[int, int]]:
    """Find two indices in sorted array that sum to target."""
    left, right = 0, len(arr) - 1
    while left < right:
        s = arr[left] + arr[right]
        if s == target:
            return (left, right)
        elif s < target:
            left += 1
        else:
            right -= 1
    return None


def remove_duplicates_sorted(arr: List[int]) -> int:
    """Remove duplicates in-place from sorted array. Returns new length."""
    if not arr:
        return 0
    write_idx = 1
    for i in range(1, len(arr)):
        if arr[i] != arr[i - 1]:
            arr[write_idx] = arr[i]
            write_idx += 1
    return write_idx


def container_most_water(heights: List[int]) -> int:
    """Find container with most water (Leetcode 11)."""
    left, right = 0, len(heights) - 1
    max_area = 0
    while left < right:
        w = right - left
        h = min(heights[left], heights[right])
        max_area = max(max_area, w * h)
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return max_area


def three_sum(nums: List[int]) -> List[List[int]]:
    """Find all unique triplets that sum to zero."""
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i-1]:
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            s = nums[i] + nums[left] + nums[right]
            if s == 0:
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left+1]:
                    left += 1
                while left < right and nums[right] == nums[right-1]:
                    right -= 1
                left += 1
                right -= 1
            elif s < 0:
                left += 1
            else:
                right -= 1
    return result
