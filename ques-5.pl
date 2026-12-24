
% Student Marks Knowledge Base (Facts)

student(ananya,  92).
student(rohan,   85).
student(priya,   68).
student(kabir,   54).
student(meera,   36).
student(arjun,   28).
student(neha,    75).
student(vikram,  40).

% Rule-Based 

classify(Name, topper) :-
    student(Name, Marks),
    Marks >= 80.

classify(Name, average) :-
    student(Name, Marks),
    Marks >= 40,
    Marks < 80.

classify(Name, fail) :-
    student(Name, Marks),
    Marks < 40.

% Rules 

is_topper(Name) :-
    classify(Name, topper).

is_average(Name) :-
    classify(Name, average).

is_fail(Name) :-
    classify(Name, fail).

% lists of students 
all_toppers(List) :-
    findall(Name, is_topper(Name), List).

all_average(List) :-
    findall(Name, is_average(Name), List).

all_failed(List) :-
    findall(Name, is_fail(Name), List).