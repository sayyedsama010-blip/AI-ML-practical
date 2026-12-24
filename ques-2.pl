% 1. Basic Arithmetic Operations


add(X, Y, Result) :-
    Result is X + Y.

subtract(X, Y, Result) :-
    Result is X - Y.

multiply(X, Y, Result) :-
    Result is X * Y.

divide(X, Y, Result) :-
    Y =\= 0,
    Result is X / Y.

mod_op(X, Y, Result) :-
    Y =\= 0,
    Result is X mod Y.

% Predicate 
arithmetic_demo(X, Y) :-
    add(X, Y, Sum),
    subtract(X, Y, Diff),
    multiply(X, Y, Prod),
    format('Numbers: ~w and ~w~n', [X, Y]),
    format('Addition: ~w~n', [Sum]),
    format('Subtraction: ~w~n', [Diff]),
    format('Multiplication: ~w~n', [Prod]),
    ( Y =\= 0 ->
        divide(X, Y, Quot),
        mod_op(X, Y, Rem),
        format('Division: ~w~n', [Quot]),
        format('Modulus: ~w~n', [Rem])
    ;
        writeln('Division/Modulus: Cannot divide by zero')
    ).


% 2. Factorial (using recursion)

factorial(0, 1).
factorial(N, Result) :-
    N > 0,
    N1 is N - 1,
    factorial(N1, SubResult),
    Result is N * SubResult.


% 3. Fibonacci Series (using recursion)

fibonacci(0, 0).
fibonacci(1, 1).          
fibonacci(N, Result) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fibonacci(N1, F1),
    fibonacci(N2, F2),
    Result is F1 + F2.

% Generates the first N terms 
fib_series(N, Series) :-
    N >= 0,
    fib_series_helper(0, N, Series).

fib_series_helper(N, N, []).
fib_series_helper(I, N, [Term | Rest]) :-
    I < N,
    fibonacci(I, Term),
    I1 is I + 1,
    fib_series_helper(I1, N, Rest).