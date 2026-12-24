
% College Timetable Knowledge Base (Facts)

class(monday,    '09:00-10:00', ai,          dr_sharma,   room_101).
class(monday,    '10:00-11:00', dbms,        prof_verma,  room_102).
class(monday,    '11:00-12:00', os,          dr_patel,    lab_1).

class(tuesday,   '09:00-10:00', cn,          prof_nair,   room_101).
class(tuesday,   '10:00-11:00', ai,          dr_sharma,   lab_2).
class(tuesday,   '11:00-12:00', algorithms,  dr_mehta,    room_103).

class(wednesday, '09:00-10:00', dbms,        prof_verma,  lab_1).
class(wednesday, '10:00-11:00', os,          dr_patel,    room_102).
class(wednesday, '11:00-12:00', cn,          prof_nair,   room_101).

class(thursday,  '09:00-10:00', algorithms,  dr_mehta,    room_103).
class(thursday,  '10:00-11:00', ai,          dr_sharma,   room_101).

class(friday,    '09:00-10:00', os,          dr_patel,    lab_2).
class(friday,    '10:00-11:00', dbms,        prof_verma,  room_102).



% Rules


% 1. Which faculty teaches a given subject?
teaches(Faculty, Subject) :-
    class(_, _, Subject, Faculty, _).

% 2. Schedule for a specific faculty member
faculty_schedule(Faculty, Day, Time, Subject, Room) :-
    class(Day, Time, Subject, Faculty, Room).

% 3. Schedule for a specific subject
subject_schedule(Subject, Day, Time, Faculty, Room) :-
    class(Day, Time, Subject, Faculty, Room).

% 4. Which classes are held in a specific classroom?
room_schedule(Room, Day, Time, Subject, Faculty) :-
    class(Day, Time, Subject, Faculty, Room).

% 5. All classes on a given day
day_schedule(Day, Time, Subject, Faculty, Room) :-
    class(Day, Time, Subject, Faculty, Room).

% 6. Check if a room is occupied at a specific day and time
is_room_occupied(Room, Day, Time) :-
    class(Day, Time, _, _, Room).

% 7. Check if a faculty member has a free slot at a given day and time
is_faculty_free(Faculty, Day, Time) :-
    \+ class(Day, Time, _, Faculty, _).

% 8. Detect room conflict (two different subjects in the same room at the same time)
room_conflict(Room, Day, Time, Sub1, Sub2) :-
    class(Day, Time, Sub1, _, Room),
    class(Day, Time, Sub2, _, Room),
    Sub1 \= Sub2.