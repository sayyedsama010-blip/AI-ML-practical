
% Blocks World Knowledge Base (Facts)


block(a).
block(b).
block(c).
block(d).

on(c, b).
on(b, a).
on(a, table).
on(d, table).

clear(X) :-
    block(X),
    \+ on(_, X).


above(X, Y) :-
    on(X, Y).
above(X, Y) :-
    on(X, Z),
    above(Z, Y).


can_stack(X, table) :-
    block(X),
    clear(X).

can_stack(X, Y) :-
    block(X),
    block(Y),
    X \= Y,
    clear(X),
    clear(Y),
    \+ above(Y, X).

valid_block_position(X) :-
    block(X),
    \+ above(X, X).

valid_configuration :-
    forall(block(X), valid_block_position(X)).