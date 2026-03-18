"""
    This file contains your final_strategy that will be submitted to the contest.

    You can only depend on "general-purpose" libraries - do not import or open any
    contest-specific files, like other Python or text files. All contest logic must
    be in this file.

    Remember to supply a unique PLAYER_NAME or your submission will not succeed.

    You can delete these instructions to reduce the size of your file.
"""

PLAYER_NAME = 'chf'  # Change this line!

def is_prime(n):
    """Return whether N is prime."""
    if n == 1:
        return False
    k = 2
    while k < n:
        if n % k == 0:
            return False
        k += 1
    return True


def num_factors(n):
    """Return the number of factors of N, including 1 and N itself."""
    # BEGIN PROBLEM 4
    i = 1
    count_factors = 0
    while i <= n:
        if n % i == 0:
            count_factors += 1
        i += 1
    return count_factors
    # END PROBLEM 4


def sus_points(score):
    """Return the new score of a player taking into account the Sus Fuss rule."""
    # BEGIN PROBLEM 4
    counts = num_factors(score)
    final_score = score
    # if counters in [3, 4]:
    if counts == 3 or counts == 4:
        """Switch into odd(it could be quicker for a few time.).
        A prime can not be a even, so I can adds two at once.
        """
        if final_score % 2 == 0:
            final_score += 1
        else:
            final_score += 2
        while not is_prime(final_score):
            final_score += 2

    return final_score

def boar_brawl(player_score, opponent_score):
    """Return the points scored when the current player rolls 0 dice according to Boar Brawl.

    player_score:     The total score of the current player.
    opponent_score:   The total score of the other player.

    """
    # BEGIN PROBLEM 2
    player_score_ones = player_score % 10
    opponent_score_tens = opponent_score // 10 % 10
    diff_score = abs(player_score_ones - opponent_score_tens) * 3
    return max(1, diff_score)

def sus_strategy(score, opponent_score, threshold=11, num_rolls=6):
    """This strategy returns 0 dice when rolling 0 increases the score by at least
    THRESHOLD points, and returns NUM_ROLLS otherwise. Consider both the Boar Brawl and
    Suss Fuss rules."""
    # BEGIN PROBLEM 11
    brawl_result = boar_brawl(player_score=score, opponent_score=opponent_score)
    choose_zero_result = sus_points(score + brawl_result)
    score_diff = choose_zero_result - score
    if score_diff < threshold:
        return num_rolls
    return 0

def final_strategy(score, opponent_score):
    """Write a brief description of your final strategy.

    1.at the begin of game, which means the score is less than 20:
        I'd like to choose roll(6) to max the benefit.
    2.When the score greater than 20 less than 50:
        if my score is less than opponent_score, I'd like to set the threshold to 2 / 3 * (opponent_score - score) and
        roll(6); if my score is more than opponent_score, I'd like to set the threshold to
        1 / 2 * (score - opponent_score) or roll dice 4 times to decrease the risks.
    3.When the score greater than 50 less than 85:
        if my score is less than opponent_score, I'd like to set the threshold to 3 / 5 * (opponent_score - score) and
        roll(7) for high benefit and risk; if my score is more than opponent_score, I'd like to set the threshold to
        1 / 2 * (score - opponent_score) or roll dice 4 times to decrease the risks.
    4.When 85 < score <= 93, I'd like to choose GOAL - score for threshold and roll(3)
    5.When 93 < score, roll(2) and threshold choose GOAL - score
    """
    # BEGIN PROBLEM 12
    GOAL = 100
    if score <= 20:
        return 6
    if 20 < score <= 50:
        if score < opponent_score:
            return sus_strategy(
                score, opponent_score, threshold=2 / 3 * (opponent_score - score), num_rolls=6)
        else:
            return sus_strategy(
                score, opponent_score, threshold=1 / 2 * (opponent_score - score), num_rolls=4)
    if 50 < score <= 85:
        if score < opponent_score:
            return sus_strategy(
                score, opponent_score, threshold=4 / 5 * (opponent_score - score), num_rolls=7)
        else:
            return sus_strategy(
                score, opponent_score, threshold=1 / 2 * (opponent_score - score), num_rolls=3)
    if 85 < score <= 93:
        return sus_strategy(
            score, opponent_score, threshold=GOAL - score, num_rolls=3)
    if 93 < score:
        return sus_strategy(
            score, opponent_score, threshold=GOAL - score, num_rolls=2)