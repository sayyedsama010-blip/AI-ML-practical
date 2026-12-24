
% Water Jug Problem 

move(state(X, Y), state(4, Y), 'Fill 4L jug') :-
    X < 4.

move(state(X, Y), state(X, 3), 'Fill 3L jug') :-
    Y < 3.

move(state(X, Y), state(0, Y), 'Empty 4L jug') :-
    X > 0.

move(state(X, Y), state(X, 0), 'Empty 3L jug') :-
    Y > 0.

% Pour from 3L jug into 4L jug
move(state(X, Y), state(X2, Y2), 'Pour 3L -> 4L') :-
    Y > 0,
    X < 4,
    Transfer is min(Y, 4 - X),
    X2 is X + Transfer,
    Y2 is Y - Transfer.

% Pour from 4L jug into 3L jug
move(state(X, Y), state(X2, Y2), 'Pour 4L -> 3L') :-
    X > 0,
    Y < 3,
    Transfer is min(X, 3 - Y),
    X2 is X - Transfer,
    Y2 is Y + Transfer.


% State-Space Search ( Shortest Solution)


solve_water_jug(GoalX, Solution) :-
    bfs_jug([[step(state(0, 0), 'Start')]], GoalX, RevSolution),
    reverse(RevSolution, Solution).


bfs_jug([[step(state(GoalX, Y), Action) | Rest] | _], GoalX, [step(state(GoalX, Y), Action) | Rest]).


bfs_jug([CurrentPath | OtherPaths], GoalX, Solution) :-
    CurrentPath = [step(CurrentState, _) | _],
    findall(
        [step(NextState, Action) | CurrentPath],
        (
            move(CurrentState, NextState, Action),
            \+ member(step(NextState, _), CurrentPath)
        ),
        NewPaths
    ),
    append(OtherPaths, NewPaths, UpdatedQueue),
    bfs_jug(UpdatedQueue, GoalX, Solution).


print_solution([]).
print_solution([step(state(X, Y), Action) | Rest]) :-
    format('~w -> (4L: ~w, 3L: ~w)~n', [Action, X, Y]),
    print_solution(Rest).

run_water_jug :-
    solve_water_jug(2, Solution),
    print_solution(Solution).