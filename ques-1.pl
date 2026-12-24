DOMAINS
    student = symbol
    course  = symbol

PREDICATES
    nondeterm enrolled(student, course)
    nondeterm teaches(symbol, course)
    nondeterm takes_from(student, symbol)

CLAUSES
   
    enrolled(alice, ai).
    enrolled(alice, dbms).
    enrolled(bob, ai).
    enrolled(charlie, networks).
    enrolled(diana, dbms).

    
    teaches(dr_smith, ai).
    teaches(dr_jones, dbms).
    teaches(dr_lee, networks).


    takes_from(Student, Prof) :-
        enrolled(Student, Course),
        teaches(Prof, Course).

GOAL
 
    enrolled(Student, ai).