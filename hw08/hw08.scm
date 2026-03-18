(define (ascending? s)
    (if (null? s)
        #t
        (if (null? (cdr s))
        #t
        (begin
            (define first (car s))
            (define second (car (cdr s)))
            (if (> first second)
                #f
                (ascending? (cdr s)))))))

(define (my-filter pred s) 
    (if (null? s)
        nil
        (if (pred (car s))
        (append 
            (list (car s))
            (my-filter pred (cdr s)))
        (append (my-filter pred (cdr s))))))

(define (interleave lst1 lst2) 
    (define (helper l1 l2 tag)
        (cond 
            ((null? l1) l2)
            ((null? l2) l1)
            (else (if (zero? tag)
                    (append 
                        (list (car l1))
                        (helper (cdr l1) l2 1))
                    (append
                        (list (car l2))
                        (helper l1 (cdr l2) 0))))))
    (helper lst1 lst2 0))

(define (no-repeats s)
    (if (null? s) 
        nil
        (begin
            (define s (cons (car s) (filter (lambda (x) (not (= x (car s)))) (cdr s))))
            (append (list (car s)) (no-repeats (cdr s))))))
