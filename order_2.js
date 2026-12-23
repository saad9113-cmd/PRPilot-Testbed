app.get('/user/:id', async (req, res) => {
  const query = "SELECT * FROM users WHERE id = " + req.params.id;
  const result = await db.query(query);
  res.json(result);
});
