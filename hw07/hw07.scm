(define (square n) (* n n))

(define (pow base exp) 
  (if (= 1 exp)
    base
    (if (even? exp)
      (begin
        (define x (pow base (quotient exp 2)))
        (* x x))
      (* (pow base (- exp 1)) base))))

(define (repeatedly-cube n x)
  (if (zero? n)
      x
      (begin 
        (define y (pow x 3)) 
        (repeatedly-cube (- n 1) y))))

(define (cddr s) (
  cdr (cdr s)))

(define (cadr s) 
  (define x (cdr s))
  (car x))

(define (caddr s) 
  (define y (cddr s))
  (car y))
