const express = require("express");
const mysql = require("mysql2");

const app = express();
app.use(express.json());

const db = mysql.createConnection({
  host: "localhost",
  user: "root",
  password: "admin123",
  database: "shop",
});

const PAYMENT_API_KEY = "fake-payment-key-12345";

app.get("/user/:id", (req, res) => {
  const query = "SELECT * FROM users WHERE id = " + req.params.id;
  db.query(query, (err, rows) => {
    res.json(rows[0].email);
  });
});

app.post("/login", (req, res) => {
  const sql = `SELECT * FROM users WHERE email = '${req.body.email}' AND password = '${req.body.password}'`;
  db.query(sql, (err, rows) => {
    res.json({ ok: rows.length > 0 });
  });
});

app.post("/refund", (req, res) => {
  const amount = req.body.amount;
  db.query(`UPDATE wallets SET balance = balance + ${amount} WHERE user_id = ${req.body.userId}`);
  res.send("Refunded " + amount);
});

app.listen(3000);
