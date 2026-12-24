
% Graph Representation (Directed Edges)


edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(d, g).
edge(e, f).
edge(e, g).
edge(f, g).

%rule


connected(X, Y) :- edge(X, Y).



% Breadth-First Search 


% Entry point:
bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

% Base case: 
bfs_queue([[Goal | Rest] | _], Goal, [Goal | Rest]).

% Recursive case: 
bfs_queue([CurrentPath | OtherPaths], Goal, Solution) :-
    CurrentPath = [CurrentNode | _],
    findall(
        [NextNode | CurrentPath],
        (connected(CurrentNode, NextNode), \+ member(NextNode, CurrentPath)),
        NewPaths
    ),
    append(OtherPaths, NewPaths, UpdatedQueue),
    bfs_queue(UpdatedQueue, Goal, Solution).