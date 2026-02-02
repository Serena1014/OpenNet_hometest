import numpy as np
import random

class SlotGame:
    def __init__(self):
        # Symbol keys and their corresponding payout multipliers
        self.multipliers = {0: 0.25, 1: 0.55, 2: 1.0, 3: 3.0, 4: 5.0}

    def check_win(self, grid):
        """
        Evaluates the 3x3 grid for winning patterns.
        Prioritizes Pattern 4.5 (Full Screen). If triggered, other patterns are ignored
        per Rule 5 to ensure mathematical accuracy.
        """
        # Pattern 4.5
        first_val = grid[0, 0]
        if np.all(grid == first_val):
            return self.multipliers[first_val] * 5, True

        total_payout = 0
        is_win = False

        # Pattern 4.1 - 4.4
        blocks = [grid[0:2, 0:2], grid[0:2, 1:3], grid[1:3, 0:2], grid[1:3, 1:3]]

        for b in blocks:
            if len(np.unique(b)) == 1:
                total_payout += self.multipliers[b[0, 0]]
                is_win = True

        return total_payout, is_win

class SlotSimulator(SlotGame):
    def __init__(self, reels):
        super().__init__()
        self.reels = reels

    def get_random_grid(self):
        """
        Simulates the mechanical rotation by randomly selecting a starting
        position for each reel and extracting a 3x3 viewing window.
        """
        grid = np.zeros((3, 3), dtype=int)
        for col in range(3):
            reel = self.reels[col]
            # Randomly select a start position
            start_idx = random.randint(0, len(reel) - 1)
            for row in range(3):
                # Use modulo to simulate circular/looping reels
                grid[row, col] = reel[(start_idx + row) % len(reel)]
        return grid

    def run_simulation(self, iterations=100000):
        total_payout = 0
        wins = 0

        for _ in range(iterations):
            grid = self.get_random_grid()
            payout, is_win = self.check_win(grid)
            total_payout += payout
            if is_win:
                wins += 1

        rtp = total_payout / iterations
        win_rate = wins / iterations
        return rtp, win_rate


if __name__ == "__main__":
    # --- Numerical Configuration Strategy ---
    # 1. High-Density Clustering: Grouping identical symbols to increase 2x2 hit probability.
    # 2. Total Symmetry: Using identical reels to maximize correlation between columns.
    # 3. RTP Stabilization: Balancing S0/S1 (Win Rate drivers) with S2/S4 (RTP drivers).
    # 4. Short-Reel Optimization: Ensuring frequent triggering of winning combinations.
    optimized_pattern = [0, 0, 0, 1, 1, 1, 2, 2, 2, 0, 0, 1, 1, 2, 2, 4, 4, 4, 4, 4]

    reels = [
        optimized_pattern,  # Reel 1
        optimized_pattern,  # Reel 2
        optimized_pattern  # Reel 3
    ]

    # Initialize and run simulation with 1 million iterations
    sim = SlotSimulator(reels)
    rtp, win_rate = sim.run_simulation(1000000)

    print(f"--- Simulation Results ---")
    print(f"RTP (Return to Player): {rtp:.4f}")
    print(f"Win Rate: {win_rate:.2%}")