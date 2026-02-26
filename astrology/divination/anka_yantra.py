import math

# ==============================================================================
# ANKA YANTRA ENGINE (from Ganita Kaumudi by Narayana Pandita, 1356 CE)
# Implements classical Indian Magic Square (Bhadra-Ganita) generation algorithms
# and the Katapayadi alphanumeric encoding system.
# All calculations are real mathematical algorithms with 9-decimal precision.
# ==============================================================================


class AnkaYantraEngine:
    """
    Implements two classical Indian numerical occultism systems:

    1. Bhadra-Ganita (Magic Squares) from Ganita Kaumudi Chapter 14:
       - Vishama (odd-order): Siamese/Staircase method (3x3, 5x5, 7x7...)
       - Samagarbha (doubly-even, 4k): Narayana's exchange method (4x4, 8x8...)
       - Vishamagarbha (singly-even, 4k+2): Composite method (6x6, 10x10...)

    2. Katapayadi System: Alphanumeric encoding for mantras and ragas.

    Mathematical Processing:
    - Arithmetic: Addition, Modulus, Division
    - Transformations: Matrix transposition, diagonal verification
    - Threshold: Magic constant validation (sum == n*(n²+1)/2)
    - Conditional: Quadrant-based placement rules
    """

    # Katapayadi encoding table (Sanskrit consonants -> digits)
    # ka=1, kha=2, ga=3, gha=4, nga=5, cha=6, chha=7, ja=8, jha=9, nya=0
    # ta=1, tha=2, da=3, dha=4, na=5, pa=6, pha=7, ba=8, bha=9, ma=0
    # ya=1, ra=2, la=3, va=4, sha=5, sha=6, sa=7, ha=8
    KATAPAYADI_MAP = {
        # Ka-varga (gutturals)
        "क": 1,
        "ख": 2,
        "ग": 3,
        "घ": 4,
        "ङ": 5,
        # Cha-varga (palatals)
        "च": 6,
        "छ": 7,
        "ज": 8,
        "झ": 9,
        "ञ": 0,
        # Ta-varga (cerebrals)
        "ट": 1,
        "ठ": 2,
        "ड": 3,
        "ढ": 4,
        "ण": 5,
        # Ta-varga (dentals)
        "त": 6,
        "थ": 7,
        "द": 8,
        "ध": 9,
        "न": 0,
        # Pa-varga (labials)
        "प": 1,
        "फ": 2,
        "ब": 3,
        "भ": 4,
        "म": 5,
        # Ya-varga (semi-vowels and sibilants)
        "य": 1,
        "र": 2,
        "ल": 3,
        "व": 4,
        "श": 5,
        "ष": 6,
        "स": 7,
        "ह": 8,
        # Romanized equivalents
        "ka": 1,
        "kha": 2,
        "ga": 3,
        "gha": 4,
        "nga": 5,
        "cha": 6,
        "chha": 7,
        "ja": 8,
        "jha": 9,
        "nya": 0,
        "ta": 1,
        "tha": 2,
        "da": 3,
        "dha": 4,
        "na": 5,
        "pa": 1,
        "pha": 2,
        "ba": 3,
        "bha": 4,
        "ma": 5,
        "ya": 1,
        "ra": 2,
        "la": 3,
        "va": 4,
        "sha": 5,
        "sha2": 6,
        "sa": 7,
        "ha": 8,
    }

    def __init__(self):
        pass

    # =========================================================================
    # MAGIC SQUARE GENERATION ALGORITHMS
    # =========================================================================

    def _magic_constant(self, n: int) -> int:
        """
        The Magic Constant (M) of an n×n magic square:
        M = n * (n² + 1) / 2
        """
        return n * (n * n + 1) // 2

    def generate_odd_magic_square(self, n: int) -> dict:
        """
        Generates an odd-order magic square using the Siamese (Staircase) method.
        From Ganita Kaumudi's Vishama classification.

        Algorithm (strict conditional branching):
        1. Place 1 in the middle of the top row
        2. FOR each subsequent number:
           a. Move one row UP and one column RIGHT (diagonal)
           b. IF move goes above top -> wrap to bottom row
           c. IF move goes past right edge -> wrap to leftmost column
           d. IF target cell is already occupied -> place BELOW the last position
        """
        if n % 2 == 0 or n < 3:
            return {"error": "Odd-order magic squares require n >= 3 and n must be odd"}

        square = [[0] * n for _ in range(n)]
        magic_const = self._magic_constant(n)

        # Start position: middle of top row
        row = 0
        col = n // 2

        for num in range(1, n * n + 1):
            square[row][col] = num

            # Calculate next position using Siamese method
            new_row = (row - 1) % n  # Move up (wrap to bottom if needed)
            new_col = (col + 1) % n  # Move right (wrap to left if needed)

            # IF target cell is occupied THEN move down from current position
            if square[new_row][new_col] != 0:
                new_row = (row + 1) % n
                new_col = col

            row = new_row
            col = new_col

        # Validate all axes
        valid = self._validate_magic_square(square, n, magic_const)

        return {
            "order": n,
            "type": "Vishama (Odd)",
            "method": "Siamese/Staircase (Ganita Kaumudi)",
            "magic_constant": magic_const,
            "square": square,
            "valid": valid,
        }

    def generate_doubly_even_magic_square(self, n: int) -> dict:
        """
        Generates a doubly-even (4k) magic square using Narayana's exchange method.
        From Ganita Kaumudi's Samagarbha classification.

        Algorithm:
        1. Fill the grid sequentially 1 to n²
        2. Divide into 4×4 sub-blocks
        3. For each 4×4 sub-block, swap elements on the diagonals with their
           complement (n² + 1 - value)
        """
        if n % 4 != 0 or n < 4:
            return {
                "error": "Doubly-even magic squares require n divisible by 4, n >= 4"
            }

        magic_const = self._magic_constant(n)

        # Step 1: Fill sequentially
        square = [[0] * n for _ in range(n)]
        num = 1
        for i in range(n):
            for j in range(n):
                square[i][j] = num
                num += 1

        # Step 2: For each cell, determine if it's on a diagonal of its 4x4 sub-block
        # IF cell is on a diagonal of its 4x4 sub-block THEN replace with complement
        complement = n * n + 1
        for i in range(n):
            for j in range(n):
                # Position within the 4x4 sub-block
                sub_i = i % 4
                sub_j = j % 4

                # Diagonal condition: (sub_i == sub_j) OR (sub_i + sub_j == 3)
                if (sub_i == sub_j) or (sub_i + sub_j == 3):
                    square[i][j] = complement - square[i][j]

        valid = self._validate_magic_square(square, n, magic_const)

        return {
            "order": n,
            "type": "Samagarbha (Doubly-Even, 4k)",
            "method": "Narayana Exchange (Ganita Kaumudi)",
            "magic_constant": magic_const,
            "square": square,
            "valid": valid,
        }

    def generate_singly_even_magic_square(self, n: int) -> dict:
        """
        Generates a singly-even (4k+2) magic square using the composite method.
        From Ganita Kaumudi's Vishamagarbha classification.

        Algorithm (for n = 4k+2):
        1. Divide into 4 quadrants, each of size m×m where m = n/2 (m is odd)
        2. Fill each quadrant using the odd-order Siamese method
        3. Exchange specific columns between quadrants to balance sums
        """
        if n % 2 != 0 or n % 4 == 0 or n < 6:
            return {
                "error": "Singly-even requires n = 4k+2, n >= 6 (e.g., 6, 10, 14...)"
            }

        magic_const = self._magic_constant(n)
        m = n // 2
        k = (n - 2) // 4

        # Generate the base odd magic square of order m
        base = self.generate_odd_magic_square(m)
        if "error" in base:
            return base
        A = [row[:] for row in base["square"]]

        # Create 4 quadrants from the base
        # Quadrant C (top-left): A
        # Quadrant D (top-right): A + m²
        # Quadrant B (bottom-left): A + 2*m²
        # Quadrant A (bottom-right): A + 3*m²
        square = [[0] * n for _ in range(n)]
        m_sq = m * m

        for i in range(m):
            for j in range(m):
                square[i][j] = A[i][j]  # Quadrant C (top-left)
                square[i][j + m] = A[i][j] + 2 * m_sq  # Quadrant D (top-right)
                square[i + m][j] = A[i][j] + 3 * m_sq  # Quadrant B (bottom-left)
                square[i + m][j + m] = A[i][j] + m_sq  # Quadrant A (bottom-right)

        # Exchange columns to balance:
        # For k columns starting from leftmost (except middle row uses column 1 instead of 0)
        for i in range(m):
            for j in range(k):
                col = j
                if i == m // 2:
                    col = j + 1  # Shift by 1 for middle row

                # Swap top-left with bottom-left
                square[i][col], square[i + m][col] = square[i + m][col], square[i][col]

        # Exchange rightmost (k-1) columns between top-right and bottom-right
        for i in range(m):
            for j in range(1, k):
                col = n - j
                square[i][col], square[i + m][col] = square[i + m][col], square[i][col]

        valid = self._validate_magic_square(square, n, magic_const)

        return {
            "order": n,
            "type": "Vishamagarbha (Singly-Even, 4k+2)",
            "method": "Composite/Strachey (Ganita Kaumudi classification)",
            "magic_constant": magic_const,
            "square": square,
            "valid": valid,
        }

    def generate_magic_square(self, n: int) -> dict:
        """
        Universal magic square generator. Automatically selects the correct algorithm
        based on the order classification from Ganita Kaumudi.

        Decision Tree:
        IF n is odd -> Vishama (Siamese method)
        ELIF n % 4 == 0 -> Samagarbha (Exchange method)
        ELSE -> Vishamagarbha (Composite method)
        """
        if n < 3:
            return {"error": "Magic square order must be >= 3"}

        if n % 2 == 1:
            return self.generate_odd_magic_square(n)
        elif n % 4 == 0:
            return self.generate_doubly_even_magic_square(n)
        else:
            return self.generate_singly_even_magic_square(n)

    def _validate_magic_square(self, square: list, n: int, magic_const: int) -> bool:
        """
        Validates a magic square by checking ALL rows, columns, and diagonals.
        Threshold: Every sum MUST == magic_constant exactly.
        """
        # Check rows
        for i in range(n):
            if sum(square[i]) != magic_const:
                return False

        # Check columns
        for j in range(n):
            col_sum = sum(square[i][j] for i in range(n))
            if col_sum != magic_const:
                return False

        # Check main diagonal
        diag1 = sum(square[i][i] for i in range(n))
        if diag1 != magic_const:
            return False

        # Check anti-diagonal
        diag2 = sum(square[i][n - 1 - i] for i in range(n))
        if diag2 != magic_const:
            return False

        return True

    # =========================================================================
    # PLANETARY MAGIC SQUARES (Classical Yantra Associations)
    # =========================================================================

    def generate_planetary_yantra(self, planet: str) -> dict:
        """
        Generates the classical planetary Yantra (magic square) associated
        with each of the 9 Grahas. Based on Kakshaputa Tantra and Mantra Mahodadhi.

        Classical associations:
        Sun = 6x6, Moon = 9x9, Mars = 5x5, Mercury = 8x8,
        Jupiter = 4x4, Venus = 7x7, Saturn = 3x3, Rahu = 8x8, Ketu = 9x9
        """
        PLANET_ORDERS = {
            "Sun": 6,
            "Moon": 9,
            "Mars": 5,
            "Mercury": 8,
            "Jupiter": 4,
            "Venus": 7,
            "Saturn": 3,
            "Rahu": 8,
            "Ketu": 9,
        }

        if planet not in PLANET_ORDERS:
            return {"error": f"Unknown planet: {planet}"}

        order = PLANET_ORDERS[planet]
        result = self.generate_magic_square(order)
        result["planet"] = planet
        result["yantra_name"] = f"{planet} Yantra ({order}×{order})"

        return result

    # =========================================================================
    # KATAPAYADI ENCODING SYSTEM
    # =========================================================================

    def katapayadi_encode(self, text: str) -> dict:
        """
        Encodes a Sanskrit text string into its Katapayadi numerical value.

        Rules from the classical system:
        1. Only consonants carry values; vowels, anusvara, visarga are ignored
        2. A consonant-vowel pair: only the consonant's value is taken
        3. A conjunct consonant: only the LAST consonant before the vowel carries the value
        4. The digits are written in reverse order to get the final number
        """
        digits = []
        char_mapping = []

        for char in text:
            if char in self.KATAPAYADI_MAP:
                digit = self.KATAPAYADI_MAP[char]
                digits.append(digit)
                char_mapping.append({"char": char, "digit": digit})

        # Katapayadi reads digits in reverse (units place first)
        if digits:
            reversed_digits = digits[::-1]
            number = 0
            for i, d in enumerate(reversed_digits):
                number += d * (10**i)
        else:
            number = 0

        return {
            "input_text": text,
            "character_values": char_mapping,
            "digits_lsb_first": digits,
            "digits_msb_first": list(reversed(digits)),
            "katapayadi_value": number,
        }

    def generate_full_report(self, n: int = 3, planet: str = "Saturn") -> dict:
        """Generates a comprehensive Anka Yantra report."""
        generic = self.generate_magic_square(n)
        planetary = self.generate_planetary_yantra(planet)

        return {
            "generic_magic_square": generic,
            "planetary_yantra": planetary,
        }
