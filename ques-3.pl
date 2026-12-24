% 1. Append Two Lists

my_append([], L, L).

% Recursive case: 
my_append([H | T], L, [H | Result]) :-
    my_append(T, L, Result).

% 2. Reverse a List

my_reverse(List, Reversed) :-
    reverse_helper(List, [], Reversed).

reverse_helper([], Acc, Acc).
reverse_helper([H | T], Acc, Reversed) :-
    reverse_helper(T, [H | Acc], Reversed).

% 3. Member Search (Searching for an element)

% Base case:
my_member(X, [X | _]).

% Recursive case:
my_member(X, [_ | T]) :-
    my_member(X, T).

% 4. List Length

% Base case: 
my_length([], 0).

% Recursive case: 
my_length([_ | T], Length) :-
    my_length(T, TailLength),
    Length is TailLength + 1.