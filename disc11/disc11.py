class Link:
    """A Scheme list is a Link in which rest is a Link or nil."""
    empty = ()
    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest
    ... # There are also __str__, __repr__, and map methods, omitted here.

nil = Link.empty

'''Q1: Representing Expressions
Write the Scheme expression in Scheme syntax represented by each Link below. 
Try drawing the linked list diagram too.'''
>>> Link('+', Link(1, Link(Link('*', Link(2, Link(3, nil))), nil)))
(+ 1 (* 2 3))

>>> Link('and', Link(Link('<', Link(1, Link(0, nil))),
                     Link(Link('/', Link(1, Link(0, nil))),
                          nil)))
(and (< 1 0) (/ 1 0))

"""Evaluation
To evaluate the expression (+ (* 3 4) 5) using the Project 4 interpreter, 
scheme_eval is called on the following expressions (in this order):
1. (+ (* 3 4) 5)
2. +
3. (* 3 4)
4. *
5. 3
6. 4
7. 5

Discussion time: Describe to each other why * is evaluated and what it evaluates to."""

"""
The * is evaluated because it is the operator sub-expression of (* 3 4), 
which is an operand sub-expression of (+ (* 3 4) 5).
By default, * evaluates to a procedure that multiplies its arguments together. 
But * could be redefined at any time, and so the symbol * must be evaluated each time 
it is used in order to look up its current value.

scm> (* 2 3) ; Now it multiplies
6
scm> (define * +)
*
scm> (* 2 3) ; Now it adds
5

An if expression is also a Scheme list represented using a Link instance.

For example, (if (< x 0) (- x) x) is represented as:

Link('if', 
     Link(Link('<', Link('x', Link(0, nil))), 
          Link(Link('-', Link('x', nil)), 
               Link('x',nil))))
To evaluate this expression in an environment in which x is bound to 2
 (and < and- have their default values),
scheme_eval is called on the following expressions (in this order): 
1. (if (< x 0) (- x) x)
1. (< x 0) 
1. < 
1. x
1. 0 
1. x
Discussion time: Come up with a short explanation of why neither if nor - are evaluated 
even though they both appear in (if (< x 0) (- x) x).
"""

'''Q2: Evaluation
Which of the following are evaluated when scheme_eval is called on 
(if (< x 0) (- x) (if (= x-2) 100 y)) in an environment in which x is bound to -2? 
(Assume <,-, and = have their default values.)

• if 
• <
• =
• x
• y
• 0
•-2
• 100
• - 
• (
• )'''
Acutally -> (< x 0) (- x)


def print_evals(expr):
    """Print the expressions that are evaluated while evaluating expr.
    expr: a Scheme expression containing only (, ), +, *, and numbers.
    >>> nested_expr = Link('+', Link(Link('*', Link(3, Link(4, nil))), Link(5, nil)))
    >>> print_evals(nested_expr)
    (+ (* 3 4) 5)
    +
    (* 3 4)
    *
    3
    4
    5
    >>> print_evals(Link('*', Link(6, Link(7, Link(nested_expr, Link(8, nil))))))
    (* 6 7 (+ (* 3 4) 5) 8)
    *
    6
    7
    (+ (* 3 4) 5)
    +
    (* 3 4)
    *
    3
    4
    5
    8
    """
    if not isinstance(expr, Link):
        if expr is not nil:
            print(expr)
    else:
        if expr.first in ['+', '*']:
            print(expr)
        print_evals(expr.first)
        print_evals(expr.rest)
        # print(expr)
        # expr.map(lambda x: print_evals(x))
