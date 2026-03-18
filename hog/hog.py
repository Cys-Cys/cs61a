"""The Game of Hog."""

from dice import six_sided, make_test_dice
from ucb import main, trace, interact

GOAL = 100  # The goal of Hog is to score 100 points.

######################
# Phase 1: Simulator #
######################


def roll_dice(num_rolls, dice=six_sided):
    """Simulate rolling the DICE exactly NUM_ROLLS > 0 times. Return the sum of
    the outcomes unless any of the outcomes is 1. In that case, return 1.

    num_rolls:  The number of dice rolls that will be made.
    dice:       A function that simulates a single dice roll outcome. Defaults to the six sided dice.
    """
    # These assert statements ensure that num_rolls is a positive integer.
    assert type(num_rolls) == int, "num_rolls must be an integer."
    assert num_rolls > 0, "Must roll at least once."
    # BEGIN PROBLEM 1
    result, i = 0, 0
    sow_sad = 0
    while i < num_rolls:
        present_result = dice()
        if present_result == 1:
            sow_sad = 1
        result += present_result
        i += 1

    if sow_sad == 1:
        return 1
    return result

    # END PROBLEM 1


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
    # END PROBLEM 2


def take_turn(num_rolls, player_score, opponent_score, dice=six_sided):
    """Return the points scored on a turn rolling NUM_ROLLS dice when the
    current player has PLAYER_SCORE points and the opponent has OPPONENT_SCORE points.

    num_rolls:       The number of dice rolls that will be made.
    player_score:    The total score of the current player.
    opponent_score:  The total score of the other player.
    dice:            A function that simulates a single dice roll outcome.
    """
    # Leave these assert statements here; they help check for errors.
    assert type(num_rolls) == int, "num_rolls must be an integer."
    assert num_rolls >= 0, "Cannot roll a negative number of dice in take_turn."
    assert num_rolls <= 10, "Cannot roll more than 10 dice."
    # BEGIN PROBLEM 3
    if num_rolls:
        return roll_dice(num_rolls=num_rolls, dice=dice)
    else:
        return boar_brawl(player_score=player_score, opponent_score=opponent_score)
    # END PROBLEM 3


def simple_update(num_rolls, player_score, opponent_score, dice=six_sided):
    """Return the total score of a player who starts their turn with
    PLAYER_SCORE and then rolls NUM_ROLLS DICE, ignoring Sus Fuss.
    """
    score = player_score + take_turn(num_rolls, player_score, opponent_score, dice)
    return score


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
    # END PROBLEM 4


def sus_update(num_rolls, player_score, opponent_score, dice=six_sided):
    """Return the total score of a player who starts their turn with
    PLAYER_SCORE and then rolls NUM_ROLLS DICE, *including* Sus Fuss.
    """
    # BEGIN PROBLEM 4
    score_new = player_score + take_turn(
        num_rolls=num_rolls, player_score=player_score, opponent_score=opponent_score, dice=dice)
    
    score_new = sus_points(score_new)
    return score_new
    # END PROBLEM 4


def always_roll_5(score, opponent_score):
    """A strategy of always rolling 5 dice, regardless of the player's score or
    the opponent's score.
    """
    return 5


def play(strategy0, strategy1, update, score0=0, score1=0, dice=six_sided, goal=GOAL):
    """Simulate a game and return the final scores of both players, with
    Player 0's score first and Player 1's score second.

    E.g., play(always_roll_5, always_roll_5, sus_update) simulates a game in
    which both players always choose to roll 5 dice on every turn and the Sus
    Fuss rule is in effect.

    A strategy function, such as always_roll_5, takes the current player's
    score and their opponent's score and returns the number of dice the current
    player chooses to roll.

    An update function, such as sus_update or simple_update, takes the number
    of dice to roll, the current player's score, the opponent's score, and the
    dice function used to simulate rolling dice. It returns the updated score
    of the current player after they take their turn.

    strategy0: The strategy for player0.
    strategy1: The strategy for player1.
    update:    The update function (used for both players).
    score0:    Starting score for Player 0
    score1:    Starting score for Player 1
    dice:      A function of zero arguments that simulates a dice roll.
    goal:      The game ends and someone wins when this score is reached.
    """
    who = 0  # Who is about to take a turn, 0 (first) or 1 (second)
    # BEGIN PROBLEM 5
    while score0 < goal and score1 < goal:
        if not who:
            who = (who + 1) % 2
            dice_num = strategy0(score0, score1)
            score0 = update(dice_num, score0, score1, dice=dice)
        else:
            who = (who + 1) % 2
            dice_num = strategy1(score1, score0)
            score1 = update(dice_num, score1, score0, dice=dice)
    # END PROBLEM 5
    return score0, score1


#######################
# Phase 2: Strategies #
#######################


def always_roll(n):
    """Return a player strategy that always rolls N dice.

    A player strategy is a function that takes two total scores as arguments
    (the current player's score, and the opponent's score), and returns a
    number of dice that the current player will roll this turn.

    >>> strategy = always_roll(3)
    >>> strategy(0, 0)
    3
    >>> strategy(99, 99)
    3
    """
    assert n >= 0 and n <= 10

    # BEGIN PROBLEM 6
    def f(score, opponent_score):
        return n
    return f
    # END PROBLEM 6


def catch_up(score, opponent_score):
    """A player strategy that always rolls 5 dice unless the opponent
    has a higher score, in which case 6 dice are rolled.

    >>> catch_up(9, 4)
    5
    >>> strategy(17, 18)
    6
    """
    if score < opponent_score:
        return 6  # Roll one more to catch up
    else:
        return 5


def is_always_roll(strategy, goal=GOAL):
    """Return whether STRATEGY always chooses the same number of dice to roll
    for every possible combination of score and opponent_score
    given a game that goes to GOAL points.

    >>> is_always_roll(always_roll_5)
    True
    >>> is_always_roll(always_roll(3))
    True
    >>> is_always_roll(catch_up)
    False
    """
    # BEGIN PROBLEM 7
    score, opponent_score = 0, 0
    dice = strategy(score, opponent_score)

    while score < goal:
        while opponent_score < goal:
            if strategy(score, opponent_score) != dice:
                return False
            opponent_score += 1
        opponent_score = 0
        score += 1
    return True
    # END PROBLEM 7


def make_averaged(original_function, times_called=1000):
    """Return a function that returns the average value of ORIGINAL_FUNCTION
    called TIMES_CALLED times.

    To implement this function, you will have to use *args syntax.

    >>> dice = make_test_dice(4, 2, 5, 1)
    >>> averaged_dice = make_averaged(roll_dice, 40)
    >>> averaged_dice(1, dice)  # The avg of 10 4's, 10 2's, 10 5's, and 10 1's
    3.0
    """
    # BEGIN PROBLEM 8
    def wrapped(*args):
        result, i = 0, 0
        while i < times_called:
            result += original_function(*args)
            i += 1
        return result / times_called
    return wrapped
    # END PROBLEM 8


def max_scoring_num_rolls(dice=six_sided, times_called=1000):
    """Return the number of dice (1 to 10) that gives the maximum average score for a turn.
    Assume that the dice always return positive outcomes.

    >>> dice = make_test_dice(1, 6)
    >>> max_scoring_num_rolls(dice)
    1
    """
    # BEGIN PROBLEM 9
    dice_num, dice_max = 1, 10
    final_result = list()
    average_num = make_averaged(roll_dice, times_called)

    while dice_num <= dice_max:
        result = average_num(dice_num, dice)
        final_result.append(result)
        dice_num += 1

    index, max_value, max_index = 1, final_result[0], 0
    while index < dice_max:
        if final_result[index] > max_value:
            max_value = final_result[index]
            max_index = index
        index += 1

    return max_index + 1
    # END PROBLEM 9


def winner(strategy0, strategy1):
    """Return 0 if strategy0 wins against strategy1, and 1 otherwise."""
    score0, score1 = play(strategy0, strategy1, sus_update)
    if score0 > score1:
        return 0
    else:
        return 1


def average_win_rate(strategy, baseline=always_roll(6)):
    """Return the average win rate of STRATEGY against BASELINE. Averages the
    winrate when starting the game as player 0 and as player 1.
    """
    win_rate_as_player_0 = 1 - make_averaged(winner)(strategy, baseline)
    win_rate_as_player_1 = make_averaged(winner)(baseline, strategy)

    return (win_rate_as_player_0 + win_rate_as_player_1) / 2


def run_experiments():
    """Run a series of strategy experiments and report results."""
    six_sided_max = max_scoring_num_rolls(six_sided)
    print("Max scoring num rolls for six-sided dice:", six_sided_max)

    print("always_roll(6) win rate:", average_win_rate(always_roll(6)))  # near 0.5
    print("catch_up win rate:", average_win_rate(catch_up))
    print("always_roll(3) win rate:", average_win_rate(always_roll(3)))
    print("always_roll(8) win rate:", average_win_rate(always_roll(8)))

    print("boar_strategy win rate:", average_win_rate(boar_strategy))
    print("sus_strategy win rate:", average_win_rate(sus_strategy))
    print("final_strategy win rate:", average_win_rate(final_strategy))
    "*** You may add additional experiments as you wish ***"




def boar_strategy(score, opponent_score, threshold=11, num_rolls=6):
    """This strategy returns 0 dice if Boar Brawl gives at least THRESHOLD
    points, and returns NUM_ROLLS otherwise. Ignore the Sus Fuss rule.
    """
    # BEGIN PROBLEM 10
    result = boar_brawl(player_score=score, opponent_score=opponent_score)
    if result < threshold:
        return num_rolls
    return 0
    # END PROBLEM 10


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
    # END PROBLEM 11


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
    # END PROBLEM 12


##########################
# Command Line Interface #
##########################

# NOTE: The function in this section does not need to be changed. It uses
# features of Python not yet covered in the course.


@main
def run(*args):
    """Read in the command-line argument and calls corresponding functions."""
    import argparse

    parser = argparse.ArgumentParser(description="Play Hog")
    parser.add_argument(
        "--run_experiments", "-r", action="store_true", help="Runs strategy experiments"
    )

    args = parser.parse_args()

    if args.run_experiments:
        run_experiments()