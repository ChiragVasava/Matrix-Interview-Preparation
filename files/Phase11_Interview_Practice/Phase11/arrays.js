const runs = [{ id: 1, score: 60 }, { id: 2, score: 90 }];
const ids = runs.filter(r => r.score >= 80).map(({ id }) => id);
const sum = runs.reduce((s, r) => s + r.score, 0);
console.log(ids, sum / runs.length);
