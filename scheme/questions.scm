(define (caar x) (car (car x)))
(define (cadr x) (car (cdr x)))
(define (cadar x) (car (cdr (car x))))
(define (cdar x) (cdr (car x)))
(define (cddr x) (cdr (cdr x)))

;; Problem 13
;; Returns a list of two-element lists
(define (enumerate s)
  ; BEGIN PROBLEM 13
  (define (helper index t)
    (if (null? t) nil
      (cons (cons index (cons (car t) nil))
            (helper (+ index 1) (cdr t)))))
  (helper 0 s)
  ; END PROBLEM 13
  )


;; Problem 14

;; Return the value for a key in a dictionary list
(define (get dict key)
  ; BEGIN PROBLEM 14
  (if (null? dict)
      #f
      (if (eq? key (caar dict))
          (cadar dict)
          (get (cdr dict) key)))
  ; END PROBLEM 14
  )

;; Return a dictionary list with a (key value) pair
(define (set dict key val)
  ; BEGIN PROBLEM 14
  (if (null? dict)
      (list (list key val))
      (if (eq? key (caar dict))
          (cons (list key val) (cdr dict))
          (cons (car dict) (set (cdr dict) key val))))
  ; END PROBLEM 14
  )

;; Problem 15

;; implement solution-code
(define (solution-code problem solution)
  ; BEGIN PROBLEM 15
  (if (null? problem)
    nil
    (begin
      (define remains (solution-code (cdr problem) solution))
      (define first (car problem))
      (if (list? first)
        (cons (solution-code first solution) remains)
        (if (eq? '_____ first)
          (cons solution remains)
          (cons first remains))))
    )
  ; END PROBLEM 15
  )
