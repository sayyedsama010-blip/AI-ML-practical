% ============================================================
% 1. KNOWLEDGE BASE: City Connections (Facts)
%    Format: edge(CityA, CityB, TransportMode, DistanceKm).
% ============================================================

edge(indore, bhopal, train, 230).
edge(indore, bhopal, road, 190).
edge(indore, ujjain, road, 55).
edge(indore, mumbai, flight, 580).
edge(indore, delhi, flight, 800).

edge(bhopal, delhi, train, 700).
edge(bhopal, jabalpur, train, 330).
edge(bhopal, nagpur, road, 350).

edge(ujjain, ahmedabad, train, 400).
edge(ahmedabad, mumbai, flight, 520).
edge(mumbai, pune, road, 150).
edge(mumbai, goa, flight, 590).
edge(pune, bangalore, flight, 840).
edge(nagpur, hyderabad, train, 500).
edge(hyderabad, bangalore, flight, 570).

% Make connections bidirectional (travel is allowed both ways)
connected(X, Y, Mode, Dist) :- edge(X, Y, Mode, Dist).
connected(X, Y, Mode, Dist) :- edge(Y, X, Mode, Dist).


% ============================================================
% 2. INFERENCE RULES: Route Discovery
% ============================================================

% Find any direct connection between two cities
direct_route(Start, End, Mode, Dist) :-
    connected(Start, End, Mode, Dist).

% Find a complete route (Start -> ... -> End) avoiding cycles
find_route(Start, End, Path, Modes, TotalDist) :-
    travel(Start, End, [Start], RevPath, [], RevModes, 0, TotalDist),
    reverse(RevPath, Path),
    reverse(RevModes, Modes).

% Base case: Reached destination directly
travel(Current, End, Visited, [End | Visited], AccModes, [Mode | AccModes], AccDist, TotalDist) :-
    connected(Current, End, Mode, Dist),
    \+ member(End, Visited),
    TotalDist is AccDist + Dist.

% Recursive case: Move to an unvisited intermediate city
travel(Current, End, Visited, Path, AccModes, Modes, AccDist, TotalDist) :-
    connected(Current, Next, Mode, Dist),
    Next \= End,
    \+ member(Next, Visited),
    NewDist is AccDist + Dist,
    travel(Next, End, [Next | Visited], Path, [Mode | AccModes], Modes, NewDist, TotalDist).


% ============================================================
% 3. RECOMMENDATION RULES
% ============================================================

% Filter routes by a preferred mode of transport (e.g., flight, train, road)
route_by_mode(Start, End, PreferredMode, Path, TotalDist) :-
    travel_mode(Start, End, PreferredMode, [Start], RevPath, 0, TotalDist),
    reverse(RevPath, Path).

travel_mode(Current, End, Mode, Visited, [End | Visited], AccDist, TotalDist) :-
    connected(Current, End, Mode, Dist),
    \+ member(End, Visited),
    TotalDist is AccDist + Dist.

travel_mode(Current, End, Mode, Visited, Path, AccDist, TotalDist) :-
    connected(Current, Next, Mode, Dist),
    Next \= End,
    \+ member(Next, Visited),
    NewDist is AccDist + Dist,
    travel_mode(Next, End, Mode, [Next | Visited], Path, NewDist, TotalDist).

% Recommend the shortest route between two cities
shortest_route(Start, End, BestPath, BestModes, MinDist) :-
    findall([Dist, Path, Modes],
            find_route(Start, End, Path, Modes, Dist),
            AllRoutes),
    AllRoutes \= [],
    sort(AllRoutes, [[MinDist, BestPath, BestModes] | _]).

% Pretty-print a recommended route
recommend(Start, End) :-
    shortest_route(Start, End, Path, Modes, Dist),
    format('Recommended shortest route from ~w to ~w:~n', [Start, End]),
    format('  Path:     ~w~n', [Path]),
    format('  Modes:    ~w~n', [Modes]),
    format('  Distance: ~w km~n', [Dist]).