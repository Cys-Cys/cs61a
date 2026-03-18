(define (over-or-under num1 num2) 
  (cond ((> num1 num2) 1)
        ((= num1 num2) 0)
        (else -1)))

(define (make-adder num) 
  (define (adder x)
    (+ x num))
  adder)

(define (composed f g) 
  (define (procedure x)
    (f (g x)))
  procedure)

(define (repeat f n) 
  (if (> n 0)
    (composed f (repeat f (- n 1)))
    (lambda (x) x)))

(define (max a b)
  (if (> a b)
      a
      b))

(define (min a b)
  (if (> a b)
      b
      a))

(define (gcd a b) 
  (define bigger_value (max a b))
  (define smaller_value (min a b))
  (if (zero? (modulo bigger_value smaller_value))
    smaller_value
    (gcd smaller_value (modulo bigger_value smaller_value))))
