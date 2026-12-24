
% 1. Objective Function (Numerical Problem)

objective(X, Value) :-
    Value is -(X * X) + (6 * X) + 10.

neighbors(X, Step, [X1, X2]) :-
    X1 is X + Step,
    X2 is X - Step.

% 3. Select the Best Neighbor

best_neighbor([X], X, Value) :-
    objective(X, Value).

best_neighbor([X | Rest], BestX, BestVal) :-
    objective(X, Val),
    best_neighbor(Rest, RestBestX, RestBestVal),
    ( Val >= RestBestVal ->
        BestX = X,
        BestVal = Val
    ;
        BestX = RestBestX,
        BestVal = RestBestVal
    ).

% 4. Hill Climbing Algorithm

hill_climb(CurrentX, Step, BestX, BestVal) :-
    objective(CurrentX, CurrentVal),
    neighbors(CurrentX, Step, NeighList),
    best_neighbor(NeighList, NextX, NextVal),
    ( NextVal > CurrentVal ->
       
        format('Moving from x = ~w (f = ~w) to x = ~w (f = ~w)~n',
               [CurrentX, CurrentVal, NextX, NextVal]),
        hill_climb(NextX, Step, BestX, BestVal)
    ;
       
        BestX = CurrentX,
        BestVal = CurrentVal,
        format('Optimum reached at x = ~w with f(x) = ~w~n',
               [BestX, BestVal])
    ).