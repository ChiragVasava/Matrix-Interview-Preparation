const express = require("express");
const request = require("supertest");
const app = express();
app.use(express.json());

app.post("/runs", (req, res) => {
  const score = req.body?.coverage;
  if (!Number.isInteger(score) || score < 0 || score > 100) {
    return res.status(400).json({ error: "Invalid coverage" });
  }
  return res.status(200).json({ meetsTarget: score >= 80 });
});

test.each([[79, false], [80, true]])("coverage %i", async (score, ok) => {
  await request(app).post("/runs").send({ coverage: score })
    .expect(200, { meetsTarget: ok });
});

test("rejects invalid coverage", async () => {
  await request(app).post("/runs").send({ coverage: 101 })
    .expect(400, { error: "Invalid coverage" });
});
