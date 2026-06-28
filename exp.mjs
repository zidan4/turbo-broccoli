import express from 'express'

const app = express();

app.get( '/', (req, res) => {
  return res.status(201).send("its been a while")
})

const port = process.env.PORT || 3000;
app.listen( port => {
  console.log( `Running on ${port}` )
})