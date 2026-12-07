
app.get('/order/:id', async (req, res) => {

    const query =
        "SELECT * FROM orders WHERE id = " + req.params.id;

    const result = await db.query(query);

    res.json(result);

});
