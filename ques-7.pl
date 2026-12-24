
% State-Space Tree / Graph Representation

edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(c, g).
edge(d, h).
edge(e, i).
edge(f, j).
edge(g, k).

% Directed connection 
connected(X, Y) :- edge(X, Y).

% 1. DFS Path Search 

dfs(Start, Goal, Path) :-
    dfs_helper(Start, Goal, [Start], RevPath),
    reverse(RevPath, Path).

% Base case: 
dfs_helper(Goal, Goal, Visited, Visited).

% Recursive case: 
dfs_helper(Current, Goal, Visited, Path) :-
    connected(Current, Next),
    \+ member(Next, Visited),
    dfs_helper(Next, Goal, [Next | Visited], Path).

% 2. Explore All Paths 

all_paths(Start, Goal, Paths) :-
    findall(Path, dfs(Start, Goal, Path), Paths).

% 3. Depth-Limited DFS

dls(Start, Goal, Limit, Path) :-
    dls_helper(Start, Goal, Limit, [Start], RevPath),
    reverse(RevPath, Path).

dls_helper(Goal, Goal, _, Visited, Visited).
dls_helper(Current, Goal, Limit, Visited, Path) :-
    Limit > 0,
    connected(Current, Next),
    \+ member(Next, Visited),
    NewLimit is Limit - 1,
    dls_helper(Next, Goal, NewLimit, [Next | Visited], Path).