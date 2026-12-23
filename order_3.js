app.get('/product/:id', async (req, res) => {
  const query = "SELECT * FROM products WHERE id = " + req.params.id;
  const result = await db.query(query);
  res.json(result);
});
