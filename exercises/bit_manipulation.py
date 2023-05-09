"""Bit manipulation exercises."""


def count_bits(n: int) -> int:
    """Count number of set bits (1s)."""
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count


def is_power_of_two(n: int) -> bool:
    """Check if n is a power of 2."""
    return n > 0 and (n & (n - 1)) == 0


def single_number(nums: list) -> int:
    """Find the number that appears once (others appear twice)."""
    result = 0
    for n in nums:
        result ^= n
    return result


def reverse_bits(n: int) -> int:
    """Reverse bits of a 32-bit integer."""
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


def swap_without_temp(a: int, b: int) -> tuple:
    """Swap two numbers using XOR."""
    a ^= b
    b ^= a
    a ^= b
    return a, b


def get_bit(n: int, pos: int) -> int:
    """Get bit at position."""
    return (n >> pos) & 1


def set_bit(n: int, pos: int) -> int:
    """Set bit at position."""
    return n | (1 << pos)


def clear_bit(n: int, pos: int) -> int:
    """Clear bit at position."""
    return n & ~(1 << pos)
