"""This is a python file for cs61A discussion about recursive function."""


"""Implement swipe,
which prints the digits of argument n, one per line, first backward then forward.
The left-most digit is printed only once.
Do not use while or for or str. (Use recursion, of course!)"""


def swipe(n):
    """Print the digits of n, one per line, first backward then forward.

    >>> swipe(2837)
    7
    3
    8
    2
    8
    3
    7
    """
    if n < 10:
        print(n)
    else:
        print(n % 10)
        swipe(n // 10)
        print(n % 10)


"""Define the base case for the skip_factorial function, 
which returns the product of every other positive integer, 
starting with n."""


def skip_factorial(n):
    """Return the product of positive integers n * (n - 2) * (n - 4) * ...

    >>> skip_factorial(5) # 5 * 3 * 1
    15
    >>> skip_factorial(8) # 8 * 6 * 4 * 2
    384
    """
    if n == 1 or n == 0:
        return 1
    else:
        return n * skip_factorial(n - 2)


"""Implement is_prime that takes an integer n greater than 1. 
It returns True if n is a prime number and False otherwise.
Try following the approach below, but implement it recursively without using a while (or for) statement.

You will need to define another "helper" function (a function that exists just to help implement this one). 
Does it matter whether you define it within is_prime or as a separate function in the global frame? 
Try to define it to take as few arguments as possible."""


def is_prime(n):
    """Returns True if n is a prime number and False otherwise.
    >>> is_prime(2)
    True
    >>> is_prime(16)
    False
    >>> is_prime(521)
    True
    """
    def helper(k):
        """helper function.Will it work better in is_prime function?"""
        if k == n:
            return True
        else:
            return bool(n % k) and helper(k + 1)
    return helper(2)


"""Recall the hailstone function from Homework 2. 
First, pick a positive integer n as the start. 
If n is even, divide it by 2. If n is odd, multiply it by 3 and add 1. 
Repeat this process until n is 1. 
Complete this recursive version of hailstone that prints out the values of the sequence and 
returns the number of steps."""


def hailstone(n):
    """Print out the hailstone sequence starting at n,
    and return the number of elements in the sequence.
    >>> a = hailstone(10)
    10
    5
    16
    8
    4
    2
    1
    >>> a
    7
    >>> b = hailstone(1)
    1
    >>> b
    1
    """
    print(n)
    if n % 2 == 0:
        return even(n)
    else:
        return odd(n)


def even(n):
    return hailstone(n // 2) + 1


def odd(n):
    if n == 1:
        return 1
    return hailstone(3 * n + 1) + 1


"""The Game of Sevens: Players in a circle count up from 1 in the clockwise direction. 
(The starting player says 1, the player to their left says 2, etc.) 
If a number is divisible by 7 or contains a 7 (or both), switch directions. 
Numbers must be said on the beat at 60 beats per minute. 
If someone says a number when it's not their turn or someone misses the beat on their turn, the game ends.

For example, 5 people would count to 20 like this:

Player 1 says 1
Player 2 says 2
Player 3 says 3
Player 4 says 4
Player 5 says 5
Player 1 says 6  # All the way around the circle
Player 2 says 7  # Switch to counterclockwise
Player 1 says 8
Player 5 says 9  # Back around the circle counterclockwise
Player 4 says 10
Player 3 says 11
Player 2 says 12
Player 1 says 13
Player 5 says 14 # Switch back to clockwise
Player 1 says 15
Player 2 says 16
Player 3 says 17 # Switch back to counterclockwise
Player 2 says 18
Player 1 says 19
Player 5 says 20
Play a few games. Post the highest score your group reached on Discord.

Then, implement sevens which takes a positive integer n and a number of players k. 
It returns which of the k players says n. 
You may call has_seven.

An effective approach to this problem is to simulate the game, stopping on turn n. 
The implementation must keep track of the final number n, the current number i, 
the player who will say i, and the current direction that determines the next player (either increasing or decreasing). 
It works well to use integers to represent all of these, 
with direction switching between 1 (increase) and -1 (decreasing)."""


def sevens(n, k):
    """Return the (clockwise) position of who says n among k players.

    >>> sevens(2, 5)
    2
    >>> sevens(6, 5)
    1
    >>> sevens(7, 5)
    2
    >>> sevens(8, 5)
    1
    >>> sevens(9, 5)
    5
    >>> sevens(18, 5)
    2
    """
    def f(i, who, direction):
        if i == n:
            return who
        if direction == 1:
            """顺时针方向"""
            who = 1 if who + 1 > k else who + 1
        else:
            """逆时针"""
            who = k if who - 1 < 1 else who - 1
        i += 1
        if i % 7 == 0 or has_seven(i):
            direction = -direction
        return f(i, who, direction)
    return f(1, 1, 1)


def has_seven(n):
    if n == 0:
        return False
    elif n % 10 == 7:
        return True
    else:
        return has_seven(n // 10)


"""from karel.stanfordkarel import *"""
"""holy shit, who think this?"""
"""def main():
    turn_left()
    if front_is_clear():
        turn_left()
        if front_is_blocked():
            turn_left()
            turn_left()
            turn_left()
            move()
            turn_left()
            turn_left()
            turn_left()
            main()
        else:
            turn_left()
            if front_is_clear():
                move()
            if front_is_clear():
                move()
            turn_left()
            move()
            turn_left()
            turn_left()
            turn_left()
            if front_is_clear():
                turn_left()
                main()
            else:    
                turn_left()
    else:
        turn_left()
        if front_is_blocked():
            turn_left()
            if front_is_clear():
                move()
            if front_is_clear():
                move()
            turn_left()
            if front_is_clear():
                move()
            main()"""

