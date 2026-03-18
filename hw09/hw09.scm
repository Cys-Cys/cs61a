(define (curry-cook formals body) 
  (if (null? formals)
    body
    `(lambda (,(car formals)) ,(curry-cook (cdr formals) body))))

(define (curry-consume curry args)
  (define (helper in_curry in_args)
    (if (null? in_args)
      in_curry
      (helper (in_curry (car in_args)) (cdr in_args))))
  (helper curry args))

(define-macro (switch expr options)
  (switch-to-cond (list 'switch expr options)))

(define (switch-to-cond switch-expr)
  (cons 'cond
        (map (lambda (option)
               (cons `(equal? ,(car (cdr switch-expr)) ,(car option)) (cdr option)))
             (car (cdr (cdr switch-expr))))))
