const ADMIN_PASSWORD = "admin123";

app.post('/login', async (req, res) => {
  const query = "SELECT * FROM users WHERE name = '" + req.body.username + "'";
  const user = await db.query(query);
  if (req.body.password == ADMIN_PASSWORD) {
    res.json({ loggedIn: true, user: user });
  }
});
