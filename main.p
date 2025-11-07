% Requires giving `tileND` a smaller cost than the corresponding maps.
% We fix tilesize to 32.

% weighttab :: String -> Integer
% weighttab "tileND" = 2
% weighttab "concat" = 1
% weighttab _ = 10

cnf(a,axiom, o(F, o(G, H)) = o(o(F, G), H)).
cnf(a,axiom, map(N, o(F, G)) = o(map(N, F), map(N, G))).
cnf(a,axiom, map(N1, map(N2, F)) = o(t, o(map(N2, map(N1, F)), t))).
cnf(a,axiom, map(mul(N1, N2), F) = o(j, o(map(N1, map(N2, F)), s(N2)))).

cnf(a,axiom, mul(X, Y) = mul(Y, X)).

cnf(a,axiom, tileND(concat(N, R), F) = map(mul(n32, N), tileND(R, F))). % TODO define correctly.
cnf(a,axiom, tileND(concat(NV1, nil), F) = o(j, o(map(NV1, map(n32, F)), s(n32)))).
cnf(a,axiom, concat(concat(A, B), C) = concat(A, concat(B, C))).
cnf(a,axiom, concat(nil, X) = X). % note: not the other way around! This concat behaves a bit like a cons.

cnf(a,axiom, tileND(L, tileND(R, F)) = tileND(concat(L, R), F)).

% cnf(a,axiom, lhs1 = map(mul(n32, n17), f)).
% cnf(a,axiom, lhs2 = map(mul(n32, n192), map(mul(n32, n17), f))).
% cnf(a,axiom, lhs3 = map(mul(n32, n220), map(mul(n32, n192), map(mul(n32, n17), f)))).
% cnf(a,axiom, lhs6 = map(mul(n32, n118), map(mul(n32, n117), map(mul(n32, n110), map(mul(n32, n220), map(mul(n32, n192), map(mul(n32, n17), f))))))).
cnf(a,axiom, output = map(mul(n32, n192), map(mul(n32, n17), f))).

cnf(a,axiom, fff = 

o(o(o(o(o(o(
j,
map(n192, map(n32, j))),
map(n192, t)),
map(n192, map(n17, map(n32, map(n32, f))))),
map(n192, t)),
map(n192, map(n32, s(n32)))),
s(n32))

).

cnf(a,axiom, aa != bb).
