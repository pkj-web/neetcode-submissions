
class Solution:
    def reverseBits(self, n: int) -> int:

        result = 0

        # Loop 32 times because the problem uses 32-bit integers
        for _ in range(32):

            bit = n & 1       # Extract the rightmost bit (0 or 1)
            n >>= 1           # Shift right to expose the next bit

            result <<= 1      # Create a placeholder (0) on the rightmost side
            result = result | bit  # Confirm/fill the placeholder:
                                   # If bit = 0, it stays 0
                                   # If bit = 1, it becomes 1

        return result
