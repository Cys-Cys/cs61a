;Q1: Mystery Macro
;Figure out what this mystery-macro does.
;Try to describe what it does by reading the code and discussing examples as a group.

(define-macro (mystery-macro expr old new)  ; exchange the location of old in expr as new
    (mystery-helper expr old new))

(define (mystery-helper e o n)
    (if (and (list? e) (not (null? e)))
        (cons (mystery-helper (car e) o n) (mystery-helper (cdr e) o n))
        (if (eq? e o) n e)))

;Pro Tip: Please don’t just look at the hints right away. Hints are for when you get stuck.
;Here are some example uses of mystery-macro that could help you understand what it does and how it might be used.

;scm> (define five 5)
;five
;scm> (mystery-macro (* x x) x five)
;25
;scm> (mystery-macro (* x x) x (+ five 1))
;36
;scm> (mystery-macro '(* x x) x y)
;(* y y)
;scm> (mystery-macro (> (x) (> (y) (+ x y))) > lambda)
;(lambda (x) (lambda (y) (+ x y)))
;scm> (mystery-macro (begin e e e) e (print five))
;5
;5
;5

;Q2:Multiple Assignment
;Call eval on expr2 so that its value is included in the define expression created by assign: ,(eval expr2). 
;That way, the define for expr1 won’t affect the value of expr2, because expr2 will already have been evaluated.
;The macro like (eval (quote expression)), that's fun.
(define-macro (assign sym1 sym2 expr1 expr2)
    `(begin
        (define ,sym1 ,expr1)
        (define ,sym2 ',(eval expr2)))) ; that's strange. You also can watch the same active on YouTuBe about Macro by John DeNero. 
;Presentation Time: Come up with a one-sentence explanation of why the second define line has to be different
;from the first define line in this implementation.

(assign x y (+ 1 1) 3)
(assign x y y x)
(expect x 3)
(expect y 2)
(define z 'x) ; z is bound to the symbol x
(assign v w 2 z) ; now v is bound to 2 and w is bound to the symbol x
(assign v w w v) ; swap the values of v and w
(expect v x)
(expect w 2)

;Q3 Switch
;easy problem, but it has the same function in homework
(define-macro (switch expr cases)
    `(begin
        (define val ,expr)
        ,(cons
        'cond 
        (map (lambda (case) (cons
                `(equal? val ,(car case))
                (cdr case)))
            cases))))