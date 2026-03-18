class Link:
    """A linked list is either a Link object or Link.empty
    >>> s = Link(3, Link(4, Link(5)))
    >>> s.rest
    Link(4, Link(5))
    >>> s.rest.rest.rest is Link.empty
    True
    >>> s.rest.first * 2
    8
    >>> print(s)
    (3 4 5)
    """
    empty = ()

    def __init__(self, first, rest=empty):
        assert rest is Link.empty or isinstance(rest, Link)
        self.first = first
        self.rest = rest

    def __repr__(self):
        if self.rest:
            rest_repr = ', ' + repr(self.rest)
        else:
            rest_repr = ''
        return 'Link(' + repr(self.first) + rest_repr + ')'

    def __str__(self):
        string = '('
        while self.rest is not Link.empty:
            string += str(self.first) + ' '
            self = self.rest
        return string + str(self.first) + ')'

def strange_loop():
    """Return a Link s for which s.rest.first.rest is s.
    >>> s = strange_loop()
    >>> s.rest.first.rest is s
    True
    """
    s = Link(first='first', rest=Link(first=None,rest=Link.empty))
    t = s.rest
    t.first = Link(first='second', rest=s)
    return s


def sum_rec(s, k):
    """Return the sum of the first k elements in s.
    >>> a = Link(1, Link(6, Link(8)))
    >>> sum_rec(a, 2)
    7
    >>> sum_rec(a, 5)
    15
    >>> sum_rec(Link.empty, 1)
    0
    """
    # Use a recursive call to sum_rec; don't call sum_iter
    if s == Link.empty or not k:
        return 0
    else:
        return s.first + sum_rec(s.rest, k - 1)


def sum_iter(s, k):
    """Return the sum of the first k elements in s.
    >>> a = Link(1, Link(6, Link(8)))
    >>> sum_iter(a, 2)
    7
    >>> sum_iter(a, 5)
    15
    >>> sum_iter(Link.empty, 1)
    0
    """
    # Don't call sum_rec or sum_iter
    result_sum = 0
    while k:
        if s == Link.empty:
            break
        result_sum += s.first
        s = s.rest
        k -= 1
    return result_sum


def overlap(s, t):
    """For increasing s and t, count the numbers that appear in both.
    >>> a = Link(3, Link(4, Link(6, Link(7, Link(9, Link(10))))))
    >>> b = Link(1, Link(3, Link(5, Link(7, Link(8)))))
    >>> overlap(a, b) # 3 and 7
    2
    >>> overlap(a.rest, b) # just 7
    1
    >>> overlap(Link(0, a), Link(0, b))
    3
    """
    '''k = 0
    while s is not Link.empty and t is not Link.empty:
        if s.first == t.first:
            s, t = s.rest, t.rest
        elif s.first < t.first:
            s = s.rest
        elif s.first > t.first:
            t = t.rest
    return k'''
    if s is Link.empty or t is Link.empty:
        return 0
    if s.first == t.first:
        return overlap(s.rest, t.rest) + 1
    elif s.first < t.first:
        return overlap(s.rest, t)
    elif s.first > t.first:
        return overlap(s, t.rest)


def iterate_in_order(s, t):
    """For increasing s and t, yields the elements in s and t, in non-decreasing order.
    >>> a = Link(3, Link(4, Link(6, Link(7, Link(9, Link(10))))))
    >>> b = Link(1, Link(3, Link(5, Link(7, Link(8)))))
    >>> t = iterate_in_order(a, b)
    >>> for item in t:
    ...     print(item)
    1
    3
    3
    4
    5
    6
    7
    7
    8
    9
    10
    >>> t = iterate_in_order(Link.empty, b)
    >>> for item in t:
    ...     print(item)
    1
    3
    5
    7
    8
    """
    if s == Link.empty and t == Link.empty:
        return
    elif s == Link.empty and t != Link.empty:
        yield t.first
        yield from iterate_in_order(s, t.rest)
    elif s != Link.empty and t == Link.empty:
        yield s.first
        yield from iterate_in_order(s.rest, t)
    else:
        if s.first > t.first:
            yield t.first
            yield from iterate_in_order(s, t.rest)
        elif s.first < t.first:
            yield s.first
            yield from iterate_in_order(s.rest, t)
        else:
            yield from [s.first, t.first]
            yield from iterate_in_order(s.rest, t.rest)



def display(s, k=10):
    """Print the first k digits of infinite linked list s as a decimal.
    >>> s = Link(0, Link(8, Link(3)))
    >>> s.rest.rest.rest = s.rest.rest
    >>> display(s)
    0.8333333333...
    """
    assert s.first == 0, f'{s.first} is not 0'
    digits = f'{s.first}.'
    s = s.rest
    for _ in range(k):
        assert 0 <= s.first < 10, f'{s.first} is not a digit'
        digits += str(s.first)
        s = s.rest
    print(digits + '...')


def divide(n, d):
    """Return a linked list with a cycle containing the digits of n/d.
    >>> display(divide(5, 6))
    0.8333333333...
    >>> display(divide(2, 7))
    0.2857142857...
    >>> display(divide(1, 2500))
    0.0004000000...
    >>> display(divide(3, 11))
    0.2727272727...
    >>> display(divide(3, 99))
    0.0303030303...
    >>> display(divide(2, 31), 50)
    0.06451612903225806451612903225806451612903225806451...
    """
    assert 0 < n < d
    result = Link(0) # The zero before the decimal point

    cache = dict()
    t, count = result, 0
    while not cache.get(n):
        cache[n] = count
        n = 10 * n
        t.rest = Link(n // d)
        n, t = n - n // d * d,  t.rest
        count += 1
    begin = cache.get(n)
    end_location = begin_location = result.rest
    while begin:
        begin_location = begin_location.rest
        begin -= 1
    count -= 1
    while count:
        end_location = end_location.rest
        count -= 1
    end_location.rest = begin_location
    return result

